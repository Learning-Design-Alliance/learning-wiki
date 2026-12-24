#!/usr/bin/env python3
"""
page_standard.py — which principle and pattern pages meet the wiki's checking standard, and what each still lacks.

    python3 scripts/page_standard.py            # the count, and what the others lack
    python3 scripts/page_standard.py --pages    # one line per page

The idea is borrowed from the standard of an Anthropic-maintained mathematics library (formal-math-library/quantum-topology,
STANDARD.md, 2026-12-24): say in advance what "finished" means, work it out from the records and never declare it, count a check
as lapsed when the thing it checked has changed, and publish the list of what falls short. A principle or pattern page meets
the standard when

1. it gathers its evidence: at least one study table (eval/synthesis/);
2. each general claim heading its tables was READ BACK: a reader shown only the claim's evidence wrote down what it shows,
   and the title said the same (eval/readback/hubs.ndjson). The record carries a digest of the title and evidence, so a claim
   edited since counts as not read back;
3. every evidence entry of each of those claims was compared with its source and found faithful (`source_checked`);
4. no cited source is a recorded retraction.

It does not say the page is right, and no person has reviewed one. `build_check_report.py` prints the result on checks.md.
"""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
READBACK = WIKI_ROOT / "eval" / "readback" / "hubs.ndjson"
LACKS = {"tables": "no study table", "readback": "a general claim not read back since it last changed",
         "title": "a general claim whose title failed the read-back", "sources": "a general claim not fully compared with its sources",
         "retracted": "a retracted source"}


def digest(slug: str) -> str:
    """Of the claim's title and evidence as they stand: the two things a read-back compares."""
    t = re.sub(r"<!--.*?-->", "", (WIKI_ROOT / "claims" / f"{slug}.md").read_text(encoding="utf-8"), flags=re.S)
    title = re.search(r"^# (.*)$", t, re.M)
    ev = re.search(r"^## Evidence\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    body = (title.group(1) if title else "") + "\n" + (ev.group(1) if ev else "")
    return hashlib.sha256(re.sub(r"\s+", " ", body).strip().encode()).hexdigest()[:16]


def readbacks() -> dict:
    out = {}
    if READBACK.exists():
        for line in READBACK.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                out[r["claim"]] = r
    return out


def standing() -> dict:
    """{page: [what it lacks]}; an empty list means the page meets the standard."""
    hubs, back = collections.defaultdict(set), readbacks()
    for p in (WIKI_ROOT / "eval" / "synthesis").glob("*.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        hubs[d["principle"]].update(f["hub"] for f in d["findings"])
    bad = WIKI_ROOT / "eval" / "source-validity" / "retracted.ndjson"
    retracted = {str(json.loads(x).get("doi", "")).lower() for x in bad.read_text(encoding="utf-8").splitlines() if x.strip()} if bad.exists() else set()
    memo = {}

    def claim(slug):
        if slug not in memo:
            path = WIKI_ROOT / "claims" / f"{slug}.md"
            if not path.exists():
                return set()
            fm = path.read_text(encoding="utf-8").split("\n---", 1)[0]
            r, lack = back.get(slug), set()
            if not r or r["digest"] != digest(slug):
                lack.add("readback")
            elif r["title"] != "same":
                lack.add("title")
            if "\nsource_checked:" not in fm:
                lack.add("sources")
            if any(d.lower() in retracted for d in re.findall(r"doi\.org/([^\"\s]+)", fm)):
                lack.add("retracted")
            memo[slug] = lack
        return memo[slug]

    out = {}
    for kind in ("principles", "patterns"):
        for f in sorted((WIKI_ROOT / kind).glob("*.md")):
            if f.stem != "index":
                page = f"{kind}/{f.stem}"
                out[page] = sorted(set().union(*(claim(h) for h in hubs[page])) if hubs[page] else {"tables"})
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", action="store_true")
    s = standing()
    print(f"{sum(not v for v in s.values())} of {len(s)} principle and pattern pages meet the standard")
    for k, c in collections.Counter(x for v in s.values() for x in v).most_common():
        print(f"  {c:4} {LACKS[k]}")
    if ap.parse_args().pages:
        for p, v in s.items():
            print(p, "|", "meets it" if not v else "; ".join(LACKS[x] for x in v))


if __name__ == "__main__":
    main()
