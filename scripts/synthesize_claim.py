#!/usr/bin/env python3
"""
synthesize_claim.py — gather the single-study claims that bear on one general claim into a table of
the distinct studies behind it.

Extraction writes one claim per finding per article, so 97% of claims rest on one study, and a
designer reading any one of them sees one study's result rather than what the literature says. The
principle pages were the only place evidence came together. This adds the missing level: a general
claim (the hub) carries a `## Studies bearing on this claim` table, one row per DISTINCT study, built
from the evidence entries of the hub and of the narrower claims that bear on it (its members).

What the table does and does not do, following CLAUDE.md's evidence rules:

- It counts distinct studies, never claims: a study is its DOI, or its first author and year where
  it has none, so a meta-analysis cited by six claims is one row.
- It copies each entry's codes as written (design tier, kind and rigour, the effect size as
  printed). Nothing is re-judged, converted or averaged, and there is no verdict: the header gives
  counts and the range of design tiers.
- Each member's direction relative to the hub (supports, qualifies, counts against) comes from the
  spec, which a person or agent writes after reading the claims, and is shown per claim.
- Members are not folded or edited, apart from a `## Related Claims` link up to the hub.

The grouping lives in a spec, so it can be reviewed and re-run; the table sits between
<!-- synthesis:start --> and <!-- synthesis:end --> markers and a re-run replaces it.

    python3 scripts/synthesize_claim.py eval/synthesis/retrieval-practice.json --check
    python3 scripts/synthesize_claim.py eval/synthesis/retrieval-practice.json --apply
    python3 scripts/synthesize_claim.py --tidy          # every spec: drop claims removed since it was written

`--tidy` (2026-12-24, run in every batch before the tables are re-rendered): a claim removed from the wiki leaves its
spec too, and one merged into another is replaced by it. Until then one removed member stopped its whole spec's tables
from refreshing: 100 of 455 specs were stuck after December's removals.
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

WIKI_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import okf_lib  # noqa: E402

BEARS = {"+": "supports", "~": "qualifies", "-": "counts against"}
KINDS = r"(causal|quant-synthesis|review|associational|qualitative|design|theoretical) · r[1-3?]"
START, END = "<!-- synthesis:start -->", "<!-- synthesis:end -->"
SECTION = "## Studies bearing on this claim"


_ALIASES = None


def _claim_aliases() -> dict:
    """Retired claim slug -> current slug, from wiki-index.json's resolve map."""
    global _ALIASES
    if _ALIASES is None:
        try:
            index = json.loads((WIKI_ROOT / "wiki-index.json").read_text(encoding="utf-8"))
            _ALIASES = {k: v.split("/")[-1] for k, v in index.get("resolve", {}).get("claim", {}).items()
                        if isinstance(v, str) and v.split("/")[-1] != k}
        except (OSError, ValueError):
            _ALIASES = {}
    return _ALIASES


def resolve(prefix: str) -> str:
    # An exact slug always wins, and nearly every member is one: test for it before listing the
    # folder, which holds 100,000 pages (13,000 listings a batch took 20 minutes, 2026-12-22).
    if (WIKI_ROOT / "claims" / f"{prefix}.md").exists():
        return prefix
    hits = [p.stem for p in (WIKI_ROOT / "claims").glob(f"{prefix}*.md")]
    if not hits:
        # A member merged into another claim since the spec was written answers to its old slug
        # as an alias; follow it rather than failing the table on every merge.
        alias = _claim_aliases().get(prefix)
        if alias and (WIKI_ROOT / "claims" / f"{alias}.md").exists():
            return alias
    if len(hits) != 1:
        sys.exit(f"claim prefix {prefix!r} matches {len(hits)} pages")
    return hits[0]


def title_of(slug: str) -> str:
    fm_lines, _ = okf_lib.split_frontmatter((WIKI_ROOT / "claims" / f"{slug}.md").read_text(encoding="utf-8"))
    return str(okf_lib.parse_frontmatter_scalars(fm_lines).get("title") or slug).replace("[", "(").replace("]", ")")


def entries(slug: str) -> list:
    """[{heading, citation, doi, q, i, kind}] for each evidence entry on a claim page, outside comments."""
    text = (WIKI_ROOT / "claims" / f"{slug}.md").read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    ev = text.split("\n## Evidence", 1)[1] if "\n## Evidence" in text else ""
    ev = re.split(r"\n## (?!#)", ev, maxsplit=1)[0]
    out = []
    for block in re.split(r"^### ", ev, flags=re.M)[1:]:
        lines = block.split("\n")
        heading = lines[0].strip()
        body = [l for l in lines[1:] if l.strip()]
        citation = next((l for l in body if not l.startswith("`") and not l.startswith(">")), "")
        codes = next((l for l in body if l.startswith("`q")), "")
        spans = re.findall(r"`([^`]*)`", codes)
        joined = " · ".join(spans)
        q = re.search(r"\bq([1-4?])\b[^·`]*", joined)
        i = re.search(r"\bi([0-3?])\b(?:\s*·\s*(?!\s*(?:causal|quant-synthesis|review|associational|qualitative|"
                      r"design|theoretical)\b|\s*n=|\s*r[1-3?]\b)([^·`]*))?", joined)
        kind = re.search(KINDS, joined)
        # A DOI may carry balanced parentheses (10.1016/s0959-4752(01)00011-5); stopping at the first ")"
        # truncated it, and the table linked a DOI that does not resolve (2026-10-14).
        doi = re.search(r"10\.\d{4,9}/(?:[^\s()\]>]|\([^\s()]*\))+", citation)
        out.append({"heading": heading, "citation": citation,
                    "doi": doi.group(0).rstrip(".,;").lower() if doi else None,
                    "q": q.group(0).strip() if q else "q?",
                    "i": (f"i{i.group(1)}" + (f" · {i.group(2).strip()}" if i.group(2) else "")) if i else "i?",
                    "kind": kind.group(0) if kind else ""})
    return out


def study_key(e: dict) -> str:
    """A study is its DOI; else the citation's URL; else its first author and year, read from the
    citation and then the heading. A heading that is not "Author Year" (kuh-foreword, a slug) used to
    be the key, so one report cited under several anchors counted as several studies (2026-10-16)."""
    if e["doi"]:
        return "doi:" + e["doi"]
    url = re.search(r"https?://[^\s)\]>]+", e.get("citation") or "")
    if url and not re.search(r"scholar\.google|\.(?:org|com|edu|gov)/?$", url.group(0)):
        return "url:" + url.group(0).rstrip(".,;/").lower()
    c = re.match(r"\s*([A-Z][^\s,.(]+)[^()]*?\((\d{4})", e.get("citation") or "")
    if c:
        return f"{c.group(1).lower()}-{c.group(2)}"
    m = re.match(r"([^\d(]+?)\s*(?:et al\.?|and [^\d]+|& [^\d]+)?\s*\(?(\d{4})", e["heading"])
    if m:
        return f"{m.group(1).strip().lower().split()[-1]}-{m.group(2)}"
    return e["heading"].lower()


def author_year(e: dict):
    c = re.match(r"\s*([A-Z][^\s,.(]+)[^()]*?\((\d{4})", e.get("citation") or "")
    if c:
        return f"{c.group(1).lower()}-{c.group(2)}"
    m = re.match(r"([^\d(]+?)\s*(?:et al\.?|and [^\d]+|& [^\d]+)?\s*\(?(\d{4})", e["heading"])
    return f"{m.group(1).strip().lower().split()[-1]}-{m.group(2)}" if m else None


def build(finding: dict) -> tuple:
    hub = resolve(finding["hub"])
    members = [(resolve(p), d) for p, d in finding["members"]]
    studies = collections.OrderedDict()
    by_author_year = {}
    for slug, bearing in [(hub, "hub")] + members:
        for e in entries(slug):
            k = study_key(e)
            # The same study cited with a DOI on one claim and without on another is one study:
            # match on first author and year as well (Sun 2015, Double 2020; 2026-10-16).
            ay = author_year(e)
            if ay:
                k = by_author_year.setdefault(ay, k)
            s = studies.setdefault(k, {"entry": e, "q": set(), "i": [], "claims": []})
            s["q"].add(e["q"])
            if e["i"] not in s["i"]:
                s["i"].append(e["i"])
            if (slug, bearing) not in s["claims"]:
                s["claims"].append((slug, bearing))
    return hub, members, studies


def table(hub: str, members: list, studies: dict, question: str) -> str:
    tiers = sorted({re.match(r"q([1-4])", q).group(1) for s in studies.values() for q in s["q"] if re.match(r"q[1-4]", q)})
    kinds = collections.Counter((s["entry"]["kind"].split(" · ")[0] or "kind not coded") for s in studies.values())
    with_es = sum(1 for s in studies.values() if any(re.match(r"i[0-3]\b", i) for i in s["i"]))
    rows = []
    for s in studies.values():
        e = s["entry"]
        name = e["heading"]
        if e["doi"]:
            url = f"https://doi.org/{e['doi']}"
            name = f"[{name}](<{url}>)" if "(" in url else f"[{name}]({url})"   # a bare ")" ends the link
        design = " / ".join(sorted(s["q"])) + (f" · {e['kind']}" if e["kind"] else "")
        effect = "; ".join(s["i"]).replace("|", "/")
        via = "; ".join(("this claim" if b == "hub" else f"[{title_of(c)[:90]}]({c}.md) ({BEARS[b]})")
                        for c, b in s["claims"])
        rows.append(f"| {name} | {design} | {effect} | {via} |")
    tier = (f"`q{tiers[0]}`–`q{tiers[-1]}`" if len(tiers) > 1 else f"`q{tiers[0]}`") if tiers else "no design tier coded"
    head = (f"{SECTION}\n\n{START}\n"
            f"*{question}* This table gathers the studies behind this claim and the {len(members)} narrower "
            f"claims that bear on it: **{len(studies)} distinct studies** "
            f"({', '.join(f'{v} {k}' for k, v in kinds.most_common())}), {tier}, "
            f"{with_es} of {len(studies)} with an effect size coded. One row per study, codes as each entry "
            f"records them; no effect is averaged and no verdict is drawn. Built by "
            f"`scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the "
            f"claim it comes from.\n\n"
            f"| Study | Design | Effect as recorded | Bears on this claim through |\n|---|---|---|---|\n")
    return head + "\n".join(rows) + f"\n{END}\n"


def write_hub(hub: str, block: str) -> None:
    path = WIKI_ROOT / "claims" / f"{hub}.md"
    text = path.read_text(encoding="utf-8")
    if START in text:
        text = re.sub(re.escape(SECTION) + r"\n\n" + re.escape(START) + r".*?" + re.escape(END) + r"\n",
                      lambda m: block, text, count=1, flags=re.S)
    else:
        anchor = next((h for h in ("\n## Discussion", "\n## Related Claims") if h in text), None)
        text = text.replace(anchor, "\n" + block + anchor, 1) if anchor else text.rstrip("\n") + "\n\n" + block
    path.write_text(text, encoding="utf-8")


def link_up(member: str, hub: str) -> bool:
    path = WIKI_ROOT / "claims" / f"{member}.md"
    text = path.read_text(encoding="utf-8")
    if f"]({hub}.md)" in re.sub(r"<!--.*?-->", "", text, flags=re.S):
        return False
    bullet = f"- [{title_of(hub)}]({hub}.md) — the general claim this finding bears on, with the studies behind it"
    if "\n## Related Claims" in text:
        text = text.replace("\n## Related Claims\n", f"\n## Related Claims\n\n{bullet}\n", 1)
    else:
        text = text.rstrip("\n") + f"\n\n## Related Claims\n\n{bullet}\n"
    path.write_text(re.sub(r"\n{3,}", "\n\n", text), encoding="utf-8")
    return True


def tidy(path: Path) -> tuple:
    """Take removed claims out of a spec. Returns (members dropped, findings dropped)."""
    def now(slug):
        if (WIKI_ROOT / "claims" / f"{slug}.md").exists():
            return slug
        hits = [p.stem for p in (WIKI_ROOT / "claims").glob(f"{slug}*.md")]
        if len(hits) == 1:
            return hits[0]
        new = _claim_aliases().get(slug)
        return new if new and (WIKI_ROOT / "claims" / f"{new}.md").exists() else None

    spec, lost, gone, keep = json.loads(path.read_text(encoding="utf-8")), 0, 0, []
    before = json.dumps(spec)
    for f in spec["findings"]:
        hub, members, seen = now(f["hub"]), [], set()
        for m in f["members"]:
            slug = now(m[0])
            if slug and slug != hub and slug not in seen:
                members.append([slug, *m[1:]])
                seen.add(slug)
            else:
                lost += 1
        if hub and members:
            keep.append({**f, "hub": hub, "members": members})
            continue
        gone += 1
        if hub:                                    # a table of one claim's own studies says nothing its evidence does not
            page = WIKI_ROOT / "claims" / f"{hub}.md"
            text = page.read_text(encoding="utf-8")
            new = re.sub(rf"(?s){re.escape(SECTION)}\n+{re.escape(START)}.*?{re.escape(END)}\n*", "", text)
            if new != text:
                page.write_text(new, encoding="utf-8")
    spec["findings"] = keep
    if json.dumps(spec) != before:
        if keep:
            path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        else:
            path.unlink()
    return lost, gone


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", nargs="?")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--apply", action="store_true")
    g.add_argument("--tidy", action="store_true")
    args = ap.parse_args()
    if args.tidy:
        n = [tidy(p) for p in ([Path(args.spec)] if args.spec else sorted((WIKI_ROOT / "eval" / "synthesis").glob("*.json")))]
        print(f"{sum(a for a, _ in n)} removed claim(s) taken out of {sum(bool(a) for a, _ in n)} spec(s); "
              f"{sum(b for _, b in n)} table(s) left with nothing to gather and dropped")
        return
    if not args.spec:
        ap.error("name a spec")
    if args.apply:
        # Specs share hubs and members. Run side by side, two of them wrote one page at once and left 22 claims with
        # their table and nothing else (2026-12-24), so only one may write at a time; the others wait.
        import fcntl
        import tempfile
        lock = open(Path(tempfile.gettempdir()) / "learning-wiki-synthesis.lock", "w")  # noqa: SIM115 - held until exit
        fcntl.flock(lock, fcntl.LOCK_EX)
    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    linked = 0
    for f in spec["findings"]:
        hub, members, studies = build(f)
        claims = 1 + len(members)
        print(f"{hub}: {claims} claims -> {len(studies)} distinct studies")
        if args.apply:
            write_hub(hub, table(hub, members, studies, f["question"]))
            linked += sum(link_up(m, hub) for m, _ in members)
    if args.apply:
        print(f"{linked} member claim(s) given a link up to their hub")


if __name__ == "__main__":
    main()
