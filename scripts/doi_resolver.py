#!/usr/bin/env python3
"""
doi_resolver.py — Verify every DOI cited in the wiki actually exists and
matches the paper it's cited for, by resolving it against Crossref.

check_citations.py catches DOI DISAGREEMENT across pages (two pages citing
"the same paper" with different DOIs) — a strong signal something is
wrong, but it needs a second citation of the same paper to notice anything
at all, and it can't say which of two disagreeing DOIs (if either) is
right. This resolves against ground truth instead, catching two distinct
defects manual review already found by hand this session:

  - a DOI that doesn't resolve at all (strategies/fishbowl.md's fabricated
    Webb 2009 DOI, strategies/leaderboards.md's fabricated Sailer & Homner
    2020 DOI) — confirmed fabricated, not just internally inconsistent.
  - a DOI that resolves fine but to an unrelated paper (strategies/
    teach-ok.md cited a real, live Contemporary Educational Psychology DOI
    for a completely different article than the one it named) — a live
    link to the wrong content, which passes any check that only asks
    "does this DOI exist."

Results are cached (eval/corpus/doi_resolution_cache.json, keyed by DOI)
so re-running this after every scrape/enrich batch only checks DOIs newly
cited since the last run, not the whole wiki every time — Crossref is a
shared public service, and re-verifying thousands of unchanged citations
on every run would be both slow and impolite. Entries older than
CACHE_TTL_DAYS are re-checked even if unchanged, since a DOI's Crossref
record can itself be corrected after the fact.

Usage:
    python3 scripts/doi_resolver.py                  # whole wiki, cache-backed
    python3 scripts/doi_resolver.py --type strategies
    python3 scripts/doi_resolver.py --force           # ignore cache, re-check everything
    python3 scripts/doi_resolver.py --out doi-report.md
"""

import argparse
import html
import json
import re
import urllib.parse
import os
import sys
import time
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import check_citations as cc

sys.path.insert(0, str(Path(__file__).parent.parent))  # for scripts.eval.compliance
from scripts.eval import compliance

WIKI_ROOT = Path(__file__).parent.parent
CACHE_PATH = WIKI_ROOT / "eval" / "corpus" / "doi_resolution_cache.json"
CACHE_TTL_DAYS = 30
CROSSREF_BASE = "https://api.crossref.org/works/"
MAX_RETRIES = 4
RETRY_BASE_DELAY = 5  # seconds; doubles each retry, for 429/5xx


def _get_with_retry(url: str, params: dict):
    """GET with retry-on-429/5xx (exponential backoff, honoring Retry-After
    when Crossref sends one) — added after resolve_doi_conflicts.py's
    search-fallback pass (hundreds of live Crossref calls in one run, none
    cached) hit real 429s from Crossref in production. Without this, a
    single rate-limit response used to raise straight out of resolve_doi()/
    search_crossref() with nothing catching it in classify_doi(), which
    would have crashed an entire multi-hundred-cluster run over one
    transient rate limit."""
    import requests
    delay = RETRY_BASE_DELAY
    last_error = None
    for attempt in range(1, MAX_RETRIES + 1):
        resp = requests.get(url, params=params, headers={"User-Agent": compliance.USER_AGENT}, timeout=15)
        if resp.status_code == 429 or resp.status_code >= 500:
            last_error = resp
            if attempt < MAX_RETRIES:
                retry_after = resp.headers.get("Retry-After")
                try:
                    sleep_s = min(float(retry_after), 120) if retry_after else delay
                except ValueError:
                    sleep_s = delay
                print(f"  [Crossref {resp.status_code} — retrying in {sleep_s:.0f}s "
                      f"(attempt {attempt}/{MAX_RETRIES})]", file=sys.stderr)
                time.sleep(sleep_s)
                delay *= 2
                continue
        return resp
    return last_error


def load_cache() -> dict:
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict) -> None:
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Replaced in one step, so a batch extracting beside another batch's post-ingest steps never
    # reads half a file; an entry lost to the other's save is only looked up again.
    tmp = CACHE_PATH.with_name(f"{CACHE_PATH.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(cache, indent=2, sort_keys=True), encoding="utf-8")
    os.replace(tmp, CACHE_PATH)


def _is_stale(entry: dict) -> bool:
    # An unresolved entry with no "registry" key was written before
    # resolve_doi() asked DataCite, so its "not found" covers Crossref only.
    # Re-resolve it rather than let a cached Crossref 404 keep stripping a
    # DataCite DOI for another 30 days.
    if not entry.get("resolved") and "registry" not in entry:
        return True
    # A resolved Crossref entry written before records carried authors, year
    # and type cannot answer citation_identity's questions; re-fetch it rather
    # than read the missing fields as "the registry named no authors".
    if entry.get("resolved") and entry.get("registry", "crossref") == "crossref" and "authors" not in entry:
        return True
    return date.today() - date.fromisoformat(entry["checked_at"]) > timedelta(days=CACHE_TTL_DAYS)


def resolve_doi(doi: str) -> dict:
    """Query Crossref for this DOI. Returns {"doi", "resolved": bool,
    "title": str|None, "checked_at": iso-date}. A 404 is a real, useful
    "this DOI does not exist" result, not an error — only a genuine
    network/transport failure raises (after MAX_RETRIES on 429/5xx)."""
    # Encoded: a SICI-form DOI carries "#", "<" and ">", and an unencoded "#" is
    # read as a URL fragment, so Crossref was asked for a DOI cut short there and
    # answered 404 (Kuhlthau 1991, 2026-09-27). Characters DOIs commonly carry stay.
    url = CROSSREF_BASE + urllib.parse.quote(doi, safe="/():;[],")
    contact = os.environ.get("EVAL_HARNESS_CONTACT_EMAIL", "")
    params = {"mailto": contact} if contact else {}
    compliance.guard(url)
    resp = _get_with_retry(url, params)
    today = date.today().isoformat()
    if resp.status_code == 404:
        # Crossref indexes only its own registrations, so a 404 here is not
        # proof the DOI is wrong: a DataCite DOI (repositories, institutional
        # journals such as Utah State's digitalcommons, Zenodo) is simply
        # absent. The ingest gate used to strip those as not_found. Ask
        # DataCite before concluding anything.
        datacite = resolve_datacite(doi)
        if datacite is not None:
            return datacite
        other = resolve_other_agency(doi)
        if other is not None:
            return other
        return {"doi": doi, "resolved": False, "title": None,
                "registry": None, "checked_at": today}
    resp.raise_for_status()
    msg = resp.json().get("message", {})
    # Crossref returns these HTML-escaped — "Youth &amp; Society", "Children
    # &#x0026; Schools". Writing that into markdown puts the entity on the page
    # verbatim, so unescape once here rather than at each of the call sites.
    def _u(s):
        return html.unescape(s) if isinstance(s, str) else s
    # Some publishers deposit markup in titles ("<i>Responsive Classroom</i>",
    # "<scp>H</scp>arry <scp>P</scp>otter"); a title compared or written with the
    # tags in it matches nothing on a page.
    titles = [" ".join(re.sub(r"<[^>]+>", "", _u(x)).split()) for x in (msg.get("title") or [])]
    containers = [_u(x) for x in (msg.get("container-title") or [])]
    pages = _u(msg.get("page") or "")
    def _names(people):
        return [_u(a.get("family") or a.get("name") or "") for a in (people or [])]
    year = None
    for k in ("published-print", "published-online", "issued", "created"):
        parts = (msg.get(k) or {}).get("date-parts")
        if parts and parts[0] and parts[0][0]:
            year = parts[0][0]
            break
    # Every year the work appeared: an article online in 2021 and in a 2023 issue is cited either way.
    years = sorted({p[0][0] for k in ("published-print", "published-online", "issued")
                    if (p := (msg.get(k) or {}).get("date-parts")) and p[0] and p[0][0]})
    return {
        "doi": doi,
        "resolved": True,
        "registry": "crossref",
        "title": titles[0] if titles else None,
        # Who and when, for citation_identity.identity_mismatch: a title check
        # alone passed a 2008 paper as Pronovost et al. (2006), and a book
        # review as the book it reviews.
        "authors": _names(msg.get("author")),
        "editors": _names(msg.get("editor")),
        "year": year,
        "years": years,
        "type": msg.get("type"),
        # Bibliographic fields, so a caller can check the journal/volume/pages
        # a page asserts rather than only its title. Crossref omits any of
        # these freely (books have no volume, some records no page range), so
        # every consumer must treat None as "the registry did not say" and
        # leave the wiki's value alone — never as "the wiki is wrong".
        "journal": containers[0] if containers else None,
        "volume": str(msg["volume"]) if msg.get("volume") else None,
        "issue": str(msg["issue"]) if msg.get("issue") else None,
        "first_page": pages.split("-")[0].strip() or None if pages else None,
        "pages": pages or None,
        "checked_at": today,
    }


DATACITE_BASE = "https://api.datacite.org/dois/"


def resolve_datacite(doi: str):
    """Look `doi` up in DataCite. Returns a resolve_doi()-shaped record with
    "registry": "datacite" when DataCite has it, or None when it does not (a
    404) or the lookup failed. None never means "the DOI is wrong"; the
    caller falls back to its Crossref-only answer.

    Only the title is taken. journal, volume, issue and first page are always
    None, which every consumer already reads as "the registry did not say".
    DataCite's container metadata is supplied by each repository and is far
    less uniform than Crossref's, so it is not allowed to rewrite a page's
    journal coordinates. A DataCite DOI can therefore be verified by title,
    and nothing else about the citation changes."""
    import urllib.parse
    url = DATACITE_BASE + urllib.parse.quote(doi, safe="/")
    try:
        compliance.guard(url)
        resp = _get_with_retry(url, {})
        if resp.status_code != 200:
            return None
        attrs = (resp.json().get("data") or {}).get("attributes") or {}
    except Exception:
        return None
    entries = [t for t in (attrs.get("titles") or [])
               if isinstance(t, dict) and isinstance(t.get("title"), str)]
    # The main title carries no titleType; Subtitle and TranslatedTitle do.
    entries.sort(key=lambda t: bool(t.get("titleType")))
    titles = [html.unescape(t["title"]) for t in entries]
    return {
        "doi": doi,
        "resolved": True,
        "registry": "datacite",
        "title": titles[0] if titles else None,
        "journal": None, "volume": None, "issue": None,
        "first_page": None, "pages": None,
        "checked_at": date.today().isoformat(),
    }


def resolve_other_agency(doi: str):
    """A DOI neither Crossref nor DataCite holds may be registered with another agency (Airiti, mEDRA,
    JaLC): ask doi.org for the agency's own record. Returns a resolve_doi()-shaped record, or None when
    there is none or it lacks a title, an author or a year. Such a DOI counts only when its record can
    pass the same title, first-author and year check (maintainer, 2026-11-22), so a record that cannot
    be checked is not returned. Only what identifies the work is taken, as for DataCite."""
    import urllib.parse
    import requests
    url = "https://doi.org/" + urllib.parse.quote(doi, safe="/")
    try:
        compliance.guard(url)
        resp = requests.get(url, headers={"User-Agent": compliance.USER_AGENT,
                                          "Accept": "application/vnd.citationstyles.csl+json"}, timeout=15)
        if resp.status_code != 200:
            return None
        rec = resp.json()
        authors = [a.get("family") or (a.get("literal") or "").split()[-1] for a in rec.get("author") or []]
        year = int(rec["issued"]["date-parts"][0][0])
        title = html.unescape(rec["title"])
    except Exception:
        return None
    if not title or not authors or not authors[0]:
        return None
    return {
        "doi": doi, "resolved": True, "registry": "other",
        "title": title, "authors": authors, "year": year, "type": rec.get("type"),
        "journal": None, "volume": None, "issue": None, "first_page": None, "pages": None,
        "checked_at": date.today().isoformat(),
    }


def handle_registered(doi: str):
    """Ask the DOI handle system itself whether `doi` exists at all, with any
    registration agency. Returns True, False, or None when the lookup failed.

    This is what settles a Crossref 404. Crossref indexes only its own
    registrations, so a DataCite, mEDRA or JaLC DOI is legitimately absent
    there; doi.org resolves every agency's. responseCode 1 means the handle
    exists, 100 means no such handle. Anything else, or a transport error, is
    None, which callers must treat as "not established", never as False."""
    import urllib.parse
    url = "https://doi.org/api/handles/" + urllib.parse.quote(doi, safe="/")
    try:
        compliance.guard(url)
        resp = _get_with_retry(url, {})
        code = resp.json().get("responseCode") if resp.status_code in (200, 404) else None
    except Exception:
        return None
    return True if code == 1 else False if code == 100 else None


def search_crossref(title_text: str, author_surname: str = None) -> list:
    """Live Crossref bibliographic search (query.bibliographic + optional
    query.author) — NOT a direct DOI lookup, and not cached the way
    resolve_doi() is (a free-text query isn't a stable cache key the way
    a DOI is). Used only as a fallback by resolve_doi_conflicts.py, for a
    conflict cluster where none of the DOIs already cited on any page
    verify — i.e. only when there's a real, specific reason to make one
    more live call, not on every citation. Returns up to 3 candidates:
    [{"doi", "title", "score"}], ranked by Crossref's own relevance score.
    Never a source of a DOI value on its own — the caller still has to
    independently verify a candidate's title actually matches before
    treating it as real (same bar as resolve_doi())."""
    params = {"query.bibliographic": title_text, "rows": 3}
    if author_surname:
        params["query.author"] = author_surname
    contact = os.environ.get("EVAL_HARNESS_CONTACT_EMAIL", "")
    if contact:
        params["mailto"] = contact
    url = "https://api.crossref.org/works"
    compliance.guard(url)
    # The search endpoint gets hit far harder than resolve_doi() in a
    # resolve_doi_conflicts.py run (never cached — every fallback call is
    # live) and appears to be throttled more aggressively than plain DOI
    # lookups: a real run against ~600 conflict clusters hit repeated 429s
    # here specifically. A little extra fixed pacing on top of
    # compliance.guard's shared per-domain delay, before ever needing a
    # retry, costs almost nothing next to the alternative (a wasted
    # cluster reported as unfindable when it was actually just rate-limited).
    time.sleep(1.0)
    resp = _get_with_retry(url, params)
    resp.raise_for_status()
    items = resp.json().get("message", {}).get("items", [])
    results = []
    for item in items:
        titles = item.get("title") or []
        results.append({
            "doi": item.get("DOI"),
            "title": titles[0] if titles else None,
            "score": item.get("score", 0),
        })
    return results


_TITLE_AFTER_YEAR = re.compile(r"\((\d{4})[^)]*\)\.\s*(.+?)(?:\.\s*[\*\[]|\.\s*https?:|\*|$)")


def _title_prefix(line: str, year: str, registry_title: str) -> bool:
    """One title is the other with its end cut off: Crossref's "Two Strikes" for the
    page's "Two strikes: Race and the disciplining of young students", or a page's
    "The power of debate" for the registry's full title with its subtitle. A
    truncated record is not a different paper (CLAUDE.md, known open work). Only a
    PREFIX counts, never containment elsewhere, which is the trap that put a chapter
    ABOUT social learning theory on 69 pages as Bandura (cc.titles_align)."""
    m = _TITLE_AFTER_YEAR.search(line)
    if not m:
        return False
    words = lambda t: re.findall(r"[a-z0-9]+", t.lower())
    cited, reg = words(m.group(2)), words(registry_title)
    short, long_ = (cited, reg) if len(cited) <= len(reg) else (reg, cited)
    if len(short) >= 2 and long_[:len(short)] == short:
        return True
    # A one-word registry title is only a truncation when it is the page title's
    # whole first segment before a colon (Haidet et al. 2012, "Perspective: ...").
    head = words(m.group(2).split(":", 1)[0])
    return ":" in m.group(2) and reg == head


def _translated(key: str, result: dict, line: str, year: str) -> bool:
    """A registry record whose title is in another language, with author, year,
    journal and a coordinate agreeing (resolve_doi_conflicts.translated_record)."""
    import resolve_doi_conflicts as rdc
    from citation_identity import identity_mismatch
    if identity_mismatch(key, result):
        return False
    return bool(rdc.translated_record(result, cc._extract_title_text(line, year), line))


def check_all(page_types=None, force: bool = False, errors: list = None) -> list:
    """Returns flagged issues: [{"doi", "file", "line", "issue": "not_found"
    or "title_mismatch", "resolved_title"}]. Uses/updates the on-disk cache.

    A lookup that raised (Crossref unreachable) is not an issue and is not
    returned; pass `errors` to have each one appended as {"doi", "error"},
    so a caller can tell "0 problems" from "0 problems among the DOIs that
    could be checked"."""
    page_types = page_types or cc.PAGE_TYPES
    by_key = cc.load_all_citations(page_types)

    # One representative entry per unique DOI is enough to check against
    # Crossref — cross-page disagreement on the SAME DOI is check_citations.py's
    # job, not this one's.
    by_doi = {}
    for entries in by_key.values():
        for e in entries:
            if e["doi"] and e["doi"] not in by_doi:
                by_doi[e["doi"]] = e

    cache = load_cache()
    issues = []
    checked = 0
    for doi, entry in sorted(by_doi.items()):
        cached = cache.get(doi)
        if cached and not force and not _is_stale(cached):
            result = cached
        else:
            print(f"Resolving {doi} ({entry['source']})...", file=sys.stderr)
            try:
                result = resolve_doi(doi)
            except Exception as e:
                print(f"  [ERROR] {doi}: {e}", file=sys.stderr)
                if errors is not None:
                    errors.append({"doi": doi, "error": str(e)[:200]})
                continue
            cache[doi] = result
            checked += 1

        if not result["resolved"]:
            issues.append({"doi": doi, "file": entry["source"], "line": entry["line"],
                            "issue": "not_found", "resolved_title": None})
        elif result["title"]:
            year = entry["key"].rsplit("-", 1)[-1]
            # The full citation line, not the 160-character excerpt: with a long
            # author list the excerpt ends before the title does, and 58 of 58
            # "resolves to a different paper" findings on 2026-09-27 were that.
            line = entry.get("full_line") or entry["line"]
            cited_words = cc._title_words(line, year)
            resolved_words = cc._words_from_text(result["title"])
            if (not cc._same_paper(cited_words, resolved_words) and not _title_prefix(line, year, result["title"])
                    and not _translated(entry["key"], result, line, year)):
                issues.append({"doi": doi, "file": entry["source"], "line": entry["line"],
                                "issue": "title_mismatch", "resolved_title": result["title"]})

    save_cache(cache)
    print(f"Checked {checked} DOI(s) against Crossref ({len(by_doi) - checked} served from cache).", file=sys.stderr)
    return issues


def format_report(issues: list) -> str:
    if not issues:
        return "No DOI resolution problems found."
    lines = [f"{len(issues)} DOI resolution problem(s):\n"]
    for i in issues:
        if i["issue"] == "not_found":
            lines.append(f"- **{i['doi']}** ({i['file']}): does not exist on Crossref — likely fabricated")
        else:
            lines.append(f"- **{i['doi']}** ({i['file']}): resolves, but to a different paper "
                          f"— \"{i['resolved_title']}\" — likely misattributed")
        lines.append(f"  cited as: {i['line']}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--type", choices=cc.PAGE_TYPES, default=None,
                        help="Restrict to one page type (default: whole wiki)")
    parser.add_argument("--force", action="store_true", help="Ignore the cache, re-check every DOI")
    parser.add_argument("--out", default=None, help="Write the report to this path instead of stdout")
    args = parser.parse_args()

    page_types = (args.type,) if args.type else None
    issues = check_all(page_types, force=args.force)
    report = format_report(issues)
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
        print(f"Wrote report to {args.out}", file=sys.stderr)
    else:
        print(report)
    sys.exit(0 if not issues else 1)


if __name__ == "__main__":
    main()
