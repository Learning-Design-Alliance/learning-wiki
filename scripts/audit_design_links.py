#!/usr/bin/env python3
"""audit_design_links.py: how often are the model-agreed design links right?

The design-to-element phases (sequence_designs.py) and design-to-pattern links (link_design_patterns.py,
including --rejudge) are written where two models agree. Agreement is not accuracy, so this grades a seeded
sample of each with a model that made none of those decisions, reading the design page and the linked page,
and writes eval/design-links-audit/audit.json with the share judged correct and a Wilson 95% interval. It also
writes hand-check.md: a short seeded list for a person to grade, which is the real check.

    python3 scripts/audit_design_links.py [--n 100] [--hand 30]
"""
import argparse
import json
import math
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import link_design_patterns as ldp  # noqa: E402

AUDITOR = "anthropic/claude-sonnet-5.5"   # made none of the link decisions
OUT = ROOT / "eval" / "design-links-audit"
SEED = 20261215

PROMPT = """A learning-design wiki links a DESIGN page (one setting's course or lesson sequence) to a {kind} page.
{rule}

DESIGN PAGE:
{design}

LINKED {KIND}:
{target}

WHAT THE LINK SAYS: {claim}

Is the link correct? Reply with JSON only: {{"correct": true | false, "why": "<one sentence>"}}"""

RULES = {
    "element": "The link says one step of the design uses this ELEMENT (a building block such as a debrief, a quiz or "
               "a worked example). It is correct if that step, as the page describes it, really uses this element.",
    "pattern": "The link says the design USES this PATTERN: its sequence runs the pattern's phases, adapted to its "
               "setting. Sharing a topic or one ingredient is not using it.",
}


def target_text(kind, slug):
    p = ROOT / f"{kind}s" / f"{slug}.md"
    t = re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8").split("\n---", 1)[-1], flags=re.S)
    if kind == "pattern":
        m = re.search(r"## Phases and elements\n(.*?)(?=\n## )", t, re.S)
        head = t.split("## Inputs")[0][:1500]
        return head + ("\nPHASES:\n" + m.group(1)[:800] if m else "")
    return t[:1500]


def wilson(k, n):
    if not n:
        return None
    z, p = 1.96, k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 3), round(c + h, 3)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--hand", type=int, default=30)
    a = ap.parse_args()
    rng = random.Random(SEED)
    el = []
    for line in (ROOT / "eval/design-sequences/decisions.ndjson").open():
        r = json.loads(line)
        for p in r["phases"]:
            if p.get("element"):
                el.append(("element", r["design"], p["element"],
                           f"the step '{p['phase']}' ({p.get('does')}) uses this element; page quote: \"{p.get('quote')}\""))
    pat = []
    for line in (ROOT / "eval/design-patterns/decisions.ndjson").open():
        r = json.loads(line)
        for u in r["confirmed"]:
            pat.append(("pattern", r["design"], u["pattern"], f"the design uses it for: {u.get('for')}"))
    rj = ROOT / "eval/design-patterns/rejudge.ndjson"
    if rj.exists():
        for line in rj.open():
            x = json.loads(line)
            if x["linked"]:
                pat.append(("pattern", x["design"], x["pattern"], f"the design uses it for: {x.get('for')} (re-judged)"))
    el = [x for x in el if (ROOT / "designs" / f"{x[1]}.md").exists()]
    pat = [x for x in pat if (ROOT / "designs" / f"{x[1]}.md").exists() and (ROOT / "patterns" / f"{x[2]}.md").exists()]
    sample = rng.sample(el, min(a.n, len(el))) + rng.sample(pat, min(a.n, len(pat)))

    def one(item):
        kind, d, t, claim = item
        v, c = ldp.ask(PROMPT.format(kind=kind, KIND=kind.upper(), rule=RULES[kind],
                                     design=ldp.page_text(ROOT / "designs" / f"{d}.md"),
                                     target=target_text(kind, t), claim=claim), AUDITOR, 2000)
        return {"kind": kind, "design": d, "target": t, "correct": (v or {}).get("correct"),
                "why": (v or {}).get("why"), "cost": c, "rejudged": "(re-judged)" in claim}

    with ThreadPoolExecutor(12) as pool:
        res = list(pool.map(one, sample))
    OUT.mkdir(parents=True, exist_ok=True)
    summ = {"auditor": AUDITOR, "seed": SEED, "population": {"element": len(el), "pattern": len(pat)}}
    for kind in ("element", "pattern"):
        r = [x for x in res if x["kind"] == kind and x["correct"] is not None]
        k = sum(x["correct"] for x in r)
        summ[kind] = {"graded": len(r), "correct": k, "share": round(k / len(r), 3) if r else None,
                      "wilson95": wilson(k, len(r))}
    rr = [x for x in res if x["rejudged"] and x["correct"] is not None]
    summ["pattern_rejudged_only"] = {"graded": len(rr), "correct": sum(x["correct"] for x in rr)}
    summ["cost_usd"] = round(sum(x["cost"] for x in res), 3)
    (OUT / "audit.json").write_text(json.dumps({"summary": summ, "items": res}, indent=1) + "\n")
    hand = rng.sample(el, min(a.hand // 2, len(el))) + rng.sample(pat, min(a.hand - a.hand // 2, len(pat)))
    lines = ["# Design links to check by hand", "",
             "A seeded sample of links two models agreed on. For each, open the design and say whether the link is right.",
             "", "| # | Design | Links to | What the link says | Right? |", "|---|---|---|---|---|"]
    for i, (kind, d, t, claim) in enumerate(hand, 1):
        lines.append(f"| {i} | [{d}](../../designs/{d}.md) | [{kind}: {t}](../../{kind}s/{t}.md) | "
                     f"{claim.replace('|', '/')[:220]} | |")
    (OUT / "hand-check.md").write_text("\n".join(lines) + "\n")
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
