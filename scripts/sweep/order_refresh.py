#!/usr/bin/env python3
"""Order the monthly refresh's queue, because a month reads at most six batches of it (README.md).

Reviews and meta-analyses first (CLAUDE.md: new sources come from syntheses), then trials and experiments, then the
rest; newest first inside each. A synthesis or a trial is told by its title, or for the HCI universe by the kind both
models gave it (rank_hci.py). Nothing is dropped: what a month does not reach waits for the next.

    python3 scripts/sweep/order_refresh.py
"""
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
QUEUE = ROOT / "eval" / "runs" / "queues" / "sweep-refresh.ndjson"
KINDS = ROOT / "eval" / "screening" / "openalex-hci-learning-kinds.ndjson"
SYNTHESIS = re.compile(r"meta[- ]?analy|systematic(?:\s+\w+){0,2}\s+review|umbrella review|scoping review|"
                       r"review of reviews|evidence synthesis|research synthesis", re.I)
TRIAL = re.compile(r"randomi[sz]ed|controlled trial|\bRCT\b|quasi-experiment|experimental study|field experiment|"
                   r"\beffects? of\b|\beffectiveness of\b|\bimpact of\b", re.I)


def main():
    queue = [json.loads(l) for l in QUEUE.read_text(encoding="utf-8").splitlines() if l.strip()]
    kinds = {}
    if KINDS.exists():
        for r in map(json.loads, KINDS.read_text(encoding="utf-8").splitlines()):
            kinds[r["id"]] = set(r["votes"].values())

    def group(q):
        k = kinds.get(q["id"], set())
        if SYNTHESIS.search(q["title"]) or k == {"synthesis"}:
            return 0
        return 1 if TRIAL.search(q["title"]) or k == {"learning"} else 2

    queue.sort(key=lambda q: (group(q), -(q.get("year") or 0)))
    QUEUE.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in queue), encoding="utf-8")
    n = collections.Counter(group(q) for q in queue)
    print(f"{len(queue)} queued: {n[0]} syntheses, {n[1]} trials and experiments, {n[2]} others")


if __name__ == "__main__":
    main()
