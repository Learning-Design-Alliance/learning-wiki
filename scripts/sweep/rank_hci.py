#!/usr/bin/env python3
"""Order the HCI queue so sources that can change a design decision are read first (2026-12-22).

The openalex-hci-learning universe admits any usability study of a learning tool (INCLUSION.md), and about a
third of the first batch was one-off usability testing of a single site. This asks two models what kind of
evidence each queued source's abstract reports, and reorders the queue. It excludes nothing.

    python3 scripts/sweep/rank_hci.py            # classify what is not yet classified, then reorder the queue
    python3 scripts/sweep/rank_hci.py --summary  # counts only
"""
import argparse
import collections
import concurrent.futures
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
import screen_sources as ss  # noqa: E402

NAME = "openalex-hci-learning"
QUEUE = ROOT / "eval" / "runs" / "queues" / f"sweep-{NAME}.ndjson"
OUT = ROOT / "eval" / "screening" / f"{NAME}-kinds.ndjson"
# best first; a disagreement takes the mean of the two ranks
RANK = {"synthesis": 0, "learning": 0, "comparison": 1, "measurement": 2, "single-product": 3}
PROMPT = """What kind of evidence does this source report, for someone designing instruction or a learning tool?

- synthesis: a systematic review, meta-analysis, or guideline built from several studies
- learning: measures what learners learned, remembered, transferred or did better (not only their opinions), under a design it describes
- comparison: compares two or more interface or design versions, or tests a design feature, on usability, behaviour, load, engagement or experience, without measuring learning
- measurement: is about a measuring method (eye tracking, a detector, a questionnaire's validity, comparing evaluation methods)
- single-product: evaluates one existing or newly built product, site or app (satisfaction, a usability score, a list of problems) with nothing compared

Choose the first in this order that truly applies: synthesis, learning, comparison, measurement, single-product.

Title: {title}
Abstract: {abstract}

Reply with one JSON object: {{"kind": "<one of the five>"}}"""


def ask(model, m, key):
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    gen = oc.generate(model, "Reply with one JSON object.",
                      PROMPT.format(title=m["title"], abstract=(m.get("abstract") or "(none)")[:6000]),
                      key, max_tokens=1500)
    kind = (extract_json(gen.raw_text) or {}).get("kind")
    return kind if kind in RANK else None, gen.cost_usd or 0


def load():
    return {r["id"]: r for r in map(json.loads, OUT.read_text(encoding="utf-8").splitlines())} if OUT.exists() else {}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--summary", action="store_true")
    args = ap.parse_args()
    queue = [json.loads(l) for l in QUEUE.read_text(encoding="utf-8").splitlines() if l.strip()]
    recs = load()
    if not args.summary:
        key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
        members = {m["id"]: m for m in ss.load_members(NAME)}
        todo = [q["id"] for q in queue if q["id"] in members and q["id"] not in recs]

        def one(i):
            votes, cost = {}, 0.0
            for model in ss.MODELS:
                try:
                    votes[model], c = ask(model, members[i], key)
                    cost += c
                except Exception as e:  # noqa: BLE001 - a failed call is a missing vote; asked again next run
                    print(f"  {i} {model}: {type(e).__name__}", file=sys.stderr)
                    votes[model] = None
            return {"id": i, "title": members[i]["title"][:160], "votes": votes}, cost

        total = 0.0
        with OUT.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(24) as ex:
            for rec, cost in ex.map(one, todo):
                total += cost
                if all(rec["votes"].values()):
                    fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    fh.flush()
        print(f"classified {len(todo)}: ${total:.2f}")
        recs = load()

        def rank(q):   # an unclassified source goes in the middle, never last
            v = recs.get(q["id"], {}).get("votes")
            return sum(RANK[k] for k in v.values()) / len(v) if v else 1.5
        queue.sort(key=rank)   # stable: the universe's own order inside a rank
        QUEUE.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in queue), encoding="utf-8")
    pairs = collections.Counter(tuple(sorted(recs[q["id"]]["votes"].values())) for q in queue if q["id"] in recs)
    agree = sum(n for k, n in pairs.items() if k[0] == k[1])
    print(f"{sum(pairs.values())} of {len(queue)} classified, both models agree on {agree}")
    for k, n in pairs.most_common():
        print(f"  {n:4d}  {k[0] if k[0] == k[1] else ' / '.join(k)}")


if __name__ == "__main__":
    main()
