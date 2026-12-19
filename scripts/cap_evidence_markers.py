#!/usr/bin/env python3
"""
cap_evidence_markers.py — lower a claim citation's evidence marker to the strength its claim's recorded
evidence allows.

CLAUDE.md: "Markers are capped by the claim's recorded evidence (strength_cap)". A marker's strength letter
may not exceed the cap that link_pages.strength_cap computes from the claim's `> **Evidence** ·` line: S needs
two or more studies with one coded q3 or above, M one study coded q2 or above, anything else W. Batches cap
the markers they write, but a marker written earlier keeps its letter when the claim later loses a study (a
merge, a removal, a recode), so caps drift. This lowers the letter only. The direction (+, ~, -) is the
writer's reading of how the page uses the claim and is never changed, and nothing is raised.

Links inside HTML comments (deprecated and merged blocks) are left alone: they count for nothing.

    python3 scripts/cap_evidence_markers.py            # report
    python3 scripts/cap_evidence_markers.py --apply    # lower them
"""
import argparse
import collections
import re
import sys
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from link_pages import strength_cap  # noqa: E402

FOLDERS = ["principles", "elements", "patterns", "designs", "products", "strategies", "processes", "methods",
           "research-methods", "theories", "learner-variables"]
EVIDENCE = re.compile(r"^> \*\*Evidence\*\* · (.*)$", re.M)
LINK = re.compile(r"(\]\(<?\.\./claims/([^)>#]+)\.md[^)]*>?\)\s*\[)([+~\-])([SMW])(\])")
COMMENT = re.compile(r"<!--.*?-->", re.S)
ORDER = {"W": 0, "M": 1, "S": 2}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    caps = {}

    def cap(slug):
        if slug not in caps:
            p = WIKI_ROOT / "claims" / f"{slug}.md"
            if not p.exists():
                caps[slug] = None
            else:
                m = EVIDENCE.search(p.read_text(encoding="utf-8", errors="replace")[:8000])
                caps[slug] = strength_cap(m.group(1) if m else "")
        return caps[slug]

    lowered, pages = collections.Counter(), 0
    for folder in FOLDERS:
        for p in sorted((WIKI_ROOT / folder).glob("*.md")):
            text = p.read_text(encoding="utf-8")
            out, last = [], 0
            changed = False
            # rewrite only outside comments
            for cm in list(COMMENT.finditer(text)) + [None]:
                end = cm.start() if cm else len(text)
                chunk = text[last:end]

                def sub(m):
                    nonlocal changed
                    k = cap(m.group(2))
                    if k is None or ORDER[m.group(4)] <= ORDER[k]:
                        return m.group(0)
                    changed = True
                    lowered[f"{m.group(4)}->{k}"] += 1
                    return f"{m.group(1)}{m.group(3)}{k}{m.group(5)}"

                out.append(LINK.sub(sub, chunk))
                if cm:
                    out.append(cm.group(0))
                    last = cm.end()
            if changed:
                pages += 1
                if a.apply:
                    p.write_text("".join(out), encoding="utf-8")
    print(f"{sum(lowered.values())} marker(s) above their claim's cap on {pages} page(s): {dict(lowered)}"
          + ("" if a.apply else " (report only; --apply lowers them)"))


if __name__ == "__main__":
    main()
