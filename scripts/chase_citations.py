#!/usr/bin/env python3
"""
chase_citations.py — find the next studies to ingest by following the reference lists of the
strongest studies the wiki already holds.

Strong studies mostly cite strong studies (maintainer, 2026-10-15: "quality articles are more
likely to point to other quality articles"). Topic search on ERIC and arXiv returned mostly weak
work; this reads backwards from the evidence that has already proved itself.

1. **Seeds** are the wiki's studies with a DOI that are a quantitative synthesis, or coded `q4`,
   or coded `q3` with a printed effect size (`evidence_rollup.Studies`).
2. Each seed's reference list comes from Crossref (`message.reference`; many publishers deposit
   it, some do not, and a seed without one adds nothing). Only references that carry a DOI count.
3. A referenced work is a **candidate** when two or more seeds cite it (`--min-seeds`). Co-citation
   by independent strong studies is the signal; one citation is not.
4. Each candidate's Crossref record is read. Works already in the wiki (a DOI on a claim page or in
   `sources/manifest.ndjson`) and anything that is not a journal article, a report or a proceedings
   paper are dropped. The rest are ranked: syntheses and trials first (by their registered title),
   then by how many seeds cite them.

5. With `--open-only`, each kept candidate is looked up on Unpaywall and queued only if a legal open
   copy exists (a repository copy, PMC, or the publisher's own open version); its fetch URL is that copy.
   The first 500-paper chase lost 369 papers at the fetch step to paywalls, so queueing what cannot be
   read only spends a batch run finding that out again. Papers already attempted (in the manifest or
   `fetch-failed.ndjson`) are skipped unless an open copy is now known.

Decisions go to `eval/citation-chase/candidates.ndjson` (committed: what was found and why), and the
top `--take` go to a batch queue in the `eval/runs/queues/` format for
`run_scrape_batch.py --queue`. Nothing touches a wiki page.

6. **OpenAlex** (2026-11-28, after the pilot in `eval/openalex-pilot/`): a seed's references are the
   union of Crossref's deposited list and OpenAlex's `referenced_works` (`--refs`), which held lists
   for 288 of 300 seeds against Crossref's 256 and found 709 co-cited works against 485. An open copy
   is looked up on OpenAlex first and Unpaywall second.
7. **`--forward`** reads the other way: newer works that CITE the studies the most principle, pattern
   and design pages lean on (`--forward-top`, published from `--since`), kept only when the title
   names a synthesis or a trial. That is where a replication or a contradiction of a load-bearing
   claim appears. Its decisions go to `eval/citation-chase/forward.ndjson`; its queue ids start `fc-`.

    python3 scripts/chase_citations.py --take 400
    python3 scripts/chase_citations.py --min-seeds 3 --take 200 --queue eval/runs/queues/citation-chase.ndjson
    python3 scripts/chase_citations.py --forward --forward-top 200 --since 2023 --open-only --take 150
"""
import argparse
import concurrent.futures
import json
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import requests

WIKI_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import evidence_rollup as er  # noqa: E402
from find_page_syntheses import known_dois  # noqa: E402
import openalex  # noqa: E402

OUT = WIKI_ROOT / "eval" / "citation-chase" / "candidates.ndjson"
FORWARD_OUT = WIKI_ROOT / "eval" / "citation-chase" / "forward.ndjson"
MAILTO = "contact@learningdesignalliance.org"
DOI = re.compile(r"10\.\d{4,9}/[^\s)\]>\"]+")
KEEP_TYPES = {"journal-article", "report", "proceedings-article"}
SYNTHESIS = re.compile(r"meta-?analy|systematic review|synthesis|research review|review of", re.I)
TRIAL = re.compile(r"randomi[sz]ed|controlled trial|field experiment|experiment", re.I)
# Every synthesis cites the meta-analysis methods literature (Egger's test, I-squared, metafor), so it
# tops a co-citation count without being learning research. Its venues and titles are dropped.
METHODS_VENUES = {"psychological methods", "bmj", "statistics in medicine", "journal of statistical software",
                  "research synthesis methods", "biometrics", "multivariate behavioral research",
                  "behavior research methods", "organizational research methods", "journal of clinical epidemiology",
                  "annals of internal medicine", "plos medicine", "journal of educational and behavioral statistics",
                  "educational and psychological measurement", "psychometrika", "the lancet"}
METHODS_TITLE = re.compile(r"publication bias|heterogeneity|inconsistency in meta|bias in meta|effect sizes? "
                           r"(estimate|calculation|for)|conducting meta|meta-analytic (review|methods)|writing meta|"
                           r"random[- ]effects|fixed[- ]effects?|trim and fill|statistical power|prisma|reporting items|"
                           r"matched groups or repeated|combining effect|meta-analysis in r|practical meta-analysis|"
                           r"robust variance|dependent effect sizes|small-study|meta-analytic models|tutorial|primary, secondary, and meta|"
                           r"quantitative synthesis of single|meta-analysis: (a|an) (guide|introduction)|how to (do|conduct)|fail-safe|file-drawer|methodolog|statistical methods|"
                           r"quantitative methods|complex research designs|confounded moderators|dichotomization|"
                           r"response ratios|in clinical trials|p-curve|p-hacking|discriminant validity|structural equation|"
                           r"crowdsourc|mechanical turk|thematic analysis|cross-lagged|risk of bias|homogeneity tests", re.I)
RETRACTED = re.compile(r"^\s*(retracted|withdrawn)\b", re.I)


def retracted(msg: dict, title: str) -> bool:
    """A retracted or withdrawn work, by its Crossref update record or its title. One got into the
    first chase (2026-10-15: nine pages from "RETRACTED ARTICLE: The effect of ChatGPT on ...")."""
    updates = (msg.get("updated-by") or []) + (msg.get("relation", {}).get("is-retracted-by") or [])
    return bool(RETRACTED.search(title)) or any(
        str(u.get("type", "")).lower() in ("retraction", "withdrawal", "removal") for u in updates if isinstance(u, dict))


def crossref(doi: str):
    for attempt in range(3):
        try:
            r = requests.get(f"https://api.crossref.org/works/{doi}", params={"mailto": MAILTO}, timeout=30)
            if r.status_code == 200:
                return r.json()["message"]
            if r.status_code in (429, 503):
                time.sleep(5 * (attempt + 1))
                continue
            return None
        except requests.RequestException:
            time.sleep(3)
    return None


def unpaywall(doi: str):
    """The best legal open copy of a work, or None. Unpaywall needs only a contact address."""
    for attempt in range(3):
        try:
            r = requests.get(f"https://api.unpaywall.org/v2/{doi}", params={"email": MAILTO}, timeout=30)
            if r.status_code == 200:
                loc = r.json().get("best_oa_location") or {}
                url = loc.get("url_for_pdf") or loc.get("url")
                return {"url": url, "host": loc.get("host_type"), "version": loc.get("version")} if url else None
            if r.status_code in (429, 503):
                time.sleep(5 * (attempt + 1))
                continue
            return None
        except requests.RequestException:
            time.sleep(3)
    return None


def attempted() -> set:
    """DOIs a batch has already tried to fetch and could not."""
    out = set()
    f = WIKI_ROOT / "eval" / "runs" / "queues" / "fetch-failed.ndjson"
    if f.exists():
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                d = json.loads(line).get("doi")
            except json.JSONDecodeError:
                continue
            if d:
                out.add(d.lower())
    return out


def seeds() -> dict:
    """{seed doi: study key} for the strong studies with a DOI."""
    claims = er.load_claims()
    st = er.Studies(claims, list(claims))
    out = {}
    for key, entries in st.entries.items():
        strong = (st.kind(key) == "quant-synthesis" or st.q(key) == 4
                  or (st.q(key) == 3 and st.reports_effect(key)))
        if not strong:
            continue
        for e in entries:
            m = DOI.search(f"{e.get('resource', '')} {e.get('title', '')}")
            if m:
                out[m.group(0).rstrip(".,;").lower()] = key
                break
    return out


def forward_seeds(top: int) -> list:
    """The DOIs of the studies the most curated pages lean on: claims ranked by design pages citing them,
    with a principle or pattern citation counted five times, each claim's first evidence DOI."""
    rev = json.loads((WIKI_ROOT / "reverse-index.json").read_text(encoding="utf-8"))["edges"]["claims"]
    weight = {s: len(v.get("designs", [])) + 5 * (len(v.get("principles", [])) + len(v.get("patterns", [])))
              for s, v in rev.items()}
    out = []
    for slug in sorted(weight, key=lambda s: (-weight[s], s)):
        if weight[slug] == 0 or len(out) >= top:
            break
        p = WIKI_ROOT / "claims" / f"{slug}.md"
        if not p.exists():
            continue
        m = DOI.search(p.read_text(encoding="utf-8").split("## Evidence", 1)[-1])
        if m:
            d = m.group(0).rstrip(".,;").lower()
            if d not in out:
                out.append(d)
    return out


def open_copies(dois: list, workers: int) -> dict:
    """{doi: open copy}: OpenAlex's best open location first, Unpaywall for the rest."""
    found = {}
    for d, w in openalex.works(dois, "doi,best_oa_location", workers).items():
        oa = openalex.open_copy(w) if not w.get("error") else None
        if oa:
            found[d] = oa
    rest = [d for d in dois if d not in found]
    with concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for d, oa in zip(rest, ex.map(unpaywall, rest)):
            if oa:
                found[d] = oa
    return found


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--min-seeds", type=int, default=2)
    ap.add_argument("--take", type=int, default=400)
    ap.add_argument("--queue", default=None,
                    help="default eval/runs/queues/citation-chase.ndjson (forward: citation-forward.ndjson)")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--open-only", action="store_true", help="queue only works with a legal open copy")
    ap.add_argument("--refs", choices=["both", "crossref", "openalex"], default="both",
                    help="where a seed's reference list comes from (default: the union)")
    ap.add_argument("--forward", action="store_true", help="newer works citing the load-bearing studies")
    ap.add_argument("--forward-top", type=int, default=200, help="--forward: how many load-bearing studies")
    ap.add_argument("--since", type=int, default=None, help="--forward: earliest publication year (default: 3 years ago)")
    args = ap.parse_args()
    out_path = FORWARD_OUT if args.forward else OUT
    prefix = "fc" if args.forward else "cc"
    queue = args.queue or str(WIKI_ROOT / "eval" / "runs" / "queues" /
                              ("citation-forward.ndjson" if args.forward else "citation-chase.ndjson"))
    known = known_dois()
    cited_by = defaultdict(set)

    if args.forward:
        since = args.since or time.gmtime().tm_year - 3
        seed = forward_seeds(args.forward_top)
        print(f"{len(seed)} load-bearing studies with a DOI; citing works from {since}", flush=True)
        with concurrent.futures.ThreadPoolExecutor(min(args.workers, 4)) as ex:
            for doi, works in zip(seed, ex.map(lambda d: openalex.citing(d, since), seed)):
                for w in works or []:
                    title = w.get("title") or ""
                    if w.get("doi") and (SYNTHESIS.search(title) or TRIAL.search(title)):
                        cited_by[openalex.clean_doi(w["doi"])].add(doi)
        pool = [d for d in cited_by if d not in known and d not in seed]
        print(f"{len(cited_by)} citing syntheses or trials; {len(pool)} not in the wiki", flush=True)
    else:
        seed = seeds()
        print(f"{len(seed)} seed studies with a DOI; references from {args.refs}", flush=True)
        with_refs = set()
        if args.refs in ("both", "crossref"):
            with concurrent.futures.ThreadPoolExecutor(args.workers) as ex:
                for doi, msg in zip(seed, ex.map(crossref, seed)):
                    refs = (msg or {}).get("reference") or []
                    if refs:
                        with_refs.add(doi)
                    for r in refs:
                        if r.get("DOI"):
                            cited_by[r["DOI"].lower()].add(doi)
        if args.refs in ("both", "openalex"):
            for doi, refs in openalex.references(seed, min(args.workers, 4)).items():
                with_refs.add(doi)
                for r in refs:
                    cited_by[r].add(doi)
        pool = [d for d, s in cited_by.items() if len(s) >= args.min_seeds and d not in known and d not in seed]
        print(f"{len(with_refs)} seeds have a reference list; {len(cited_by)} cited DOIs; "
              f"{len(pool)} cited by {args.min_seeds}+ seeds and not in the wiki", flush=True)

    rows = []
    with concurrent.futures.ThreadPoolExecutor(args.workers) as ex:
        for doi, msg in zip(pool, ex.map(crossref, pool)):
            if not msg:
                rows.append({"doi": doi, "kept": False, "why": "no Crossref record"})
                continue
            title = re.sub(r"<[^>]+>", "", (msg.get("title") or [""])[0])
            title = re.sub(r"\s+", " ", title).strip()
            kind = msg.get("type")
            year = ((msg.get("issued") or {}).get("date-parts") or [[None]])[0][0]
            authors = [f"{a.get('family', '')}" for a in (msg.get("author") or [])][:3]
            row = {"doi": doi, "title": title, "type": kind, "year": year, "authors": authors,
                   "venue": (msg.get("container-title") or [""])[0], "seeds": len(cited_by[doi]),
                   "synthesis": bool(SYNTHESIS.search(title)), "trial": bool(TRIAL.search(title))}
            if args.forward:
                row["cites"] = sorted(cited_by[doi])
            methods = (row["venue"].replace("&amp;", "&").lower() in METHODS_VENUES
                       or bool(METHODS_TITLE.search(title)))
            gone = retracted(msg, title)
            row["kept"] = kind in KEEP_TYPES and bool(title) and not methods and not gone
            row["why"] = ("kept" if row["kept"] else "retracted" if gone else
                          "research-methods literature" if methods else f"type {kind}")
            rows.append(row)
    kept = sorted((r for r in rows if r["kept"]),
                  key=lambda r: (-(2 * r["synthesis"] + r["trial"]), -r["seeds"], -(r["year"] or 0)))
    if args.open_only:
        oa = open_copies([r["doi"] for r in kept], args.workers)
        for r in rows:
            r["open_copy"] = oa.get(r["doi"])
        tried = attempted()
        kept = [r for r in kept if r.get("open_copy")]
        print(f"{len(kept)} have a legal open copy ({sum(r['doi'] in tried for r in kept)} of them failed a fetch before)")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as fh:
        for r in sorted(rows, key=lambda r: r["doi"]):
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    q = Path(queue)
    q.parent.mkdir(parents=True, exist_ok=True)
    with q.open("w", encoding="utf-8") as fh:
        for r in kept[:args.take]:
            slug = re.sub(r"[^a-z0-9]+", "-", f"{(r['authors'] or ['anon'])[0]}-{r['year']}-{r['title']}".lower())[:70].strip("-")
            hint = (f"forward chase: cites {r['seeds']} load-bearing studies" if args.forward
                    else f"citation chase: cited by {r['seeds']} strong studies")
            fh.write(json.dumps({"id": f"{prefix}-{slug}", "source": "web", "title": r["title"],
                                 "authors": ", ".join(r["authors"]), "year": r["year"],
                                 "url": f"https://doi.org/{r['doi']}",
                                 "fetch_url": (r.get("open_copy") or {}).get("url") or f"https://doi.org/{r['doi']}",
                                 "doi": r["doi"], "topic_hint": hint,
                                 "list_key": f"{prefix}-{slug}"}, ensure_ascii=False) + "\n")
    c = Counter((r["synthesis"], r["trial"]) for r in kept)
    print(f"{len(kept)} candidates kept ({c[(True, False)] + c[(True, True)]} syntheses, "
          f"{c[(False, True)]} trials or experiments); queued {min(len(kept), args.take)} -> {q}")


if __name__ == "__main__":
    main()
