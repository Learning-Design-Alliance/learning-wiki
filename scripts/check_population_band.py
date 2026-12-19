#!/usr/bin/env python3
"""How far the claim index's rule-derived population band agrees with a model reading the same text.

build_claim_index.population_band() derives `population_band` (pre-k-12 / postsecondary /
adult-workplace / mixed / unknown) from the coded age and the evidence entry's own words, because
no cell codes it. This asks a model, given only the entry text, the same question with the
vocabulary's own definitions, on a fixed random sample of claims, and reports the agreement. It
writes eval/claim-index/population-band-check-<seed>.ndjson (one line per sampled entry, both answers) and
prints a confusion table; nothing on a page or in the index changes.

    python3 scripts/check_population_band.py --sample 200            # judge and report
    python3 scripts/check_population_band.py --report                # report the stored judgements
    python3 scripts/check_population_band.py --seed 20261220         # a fresh sample, held out

The word lists were widened after reading the first sample's (seed 20261219) disagreements, so
that sample is no longer a fair test of them; the second (seed 20261220) was drawn afterwards.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import os
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))
import build_claim_index as bci  # noqa: E402

OUT_DIR = bci.WIKI_ROOT / "eval" / "claim-index"
BANDS = json.loads((bci.WIKI_ROOT / "evidence-dimensions.json").read_text(encoding="utf-8"))
BANDS = next(d for d in BANDS["dimensions"] if d["id"] == "learner-state")["fields"]["population_band"]
SYSTEM = "You classify the learners in a study for a learning-design wiki. Reply with JSON only."
PROMPT = """Below is one evidence entry describing a study. Which population band are the study's learners?

{bands}

Answer from what the text states. If it does not say who the learners were, answer "unknown".
Reply as {{"population_band": "<one of: {names}>", "words": "<the words that decided it, or empty>"}}

ENTRY:
{entry}"""


def sample(n: int, seed: int) -> list:
    """(claim, anchor, entry text, rule band) for one random entry of each of n random indexed claims."""
    entries = bci.current_entries()
    recs = []
    for shard in sorted(bci.OUT.glob("*.ndjson")):
        for line in shard.read_text(encoding="utf-8").splitlines():
            recs.append(json.loads(line))
    rng = random.Random(seed)
    out = []
    for r in rng.sample(recs, min(n, len(recs))):
        x = bci.expand(r)
        f = rng.choice(x["findings"])
        block = entries.get(r["id"], {}).get(f["entry"])
        if block:
            out.append((r["id"], f["entry"], block[0], f["population_band"]))
    return out


def judge(item, model, key):
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    claim, anchor, block, rule = item
    bands = "\n".join(f"- {k}: {v}" for k, v in BANDS.items())
    gen = oc.generate(model, SYSTEM, PROMPT.format(bands=bands, names=", ".join(BANDS), entry=block[:6000]),
                      key, max_tokens=800, temperature=0)
    d = extract_json(gen.raw_text) or {}
    return {"claim": claim, "entry": anchor, "rule": rule, "model": model,
            "judged": d.get("population_band"), "words": str(d.get("words") or "")[:200]}


def report(rows: list) -> None:
    rows = [r for r in rows if r.get("judged") in BANDS]
    if not rows:
        print("no judgements")
        return
    n = len(rows)
    agree = sum(r["rule"] == r["judged"] for r in rows)
    ca = collections.Counter(r["rule"] for r in rows)
    cb = collections.Counter(r["judged"] for r in rows)
    pe = sum(ca[k] * cb[k] for k in ca) / n / n
    kappa = (agree / n - pe) / (1 - pe) if pe < 1 else 1.0
    stated = [r for r in rows if r["rule"] != "unknown" and r["judged"] != "unknown"]
    sa = sum(r["rule"] == r["judged"] for r in stated)
    print(f"{n} entries: agreement {agree / n:.2f}, kappa {kappa:.2f}; "
          f"where both state a band {sa}/{len(stated)} ({sa / max(1, len(stated)):.2f})")
    names = list(BANDS)
    print("rule \\ model".ljust(18) + "".join(k[:10].rjust(11) for k in names))
    for a in names:
        print(a.ljust(18) + "".join(str(sum(1 for r in rows if r["rule"] == a and r["judged"] == b)).rjust(11)
                                    for b in names))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sample", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20261219)
    ap.add_argument("--model", default="google/gemini-3.7-flash")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    out = OUT_DIR / f"population-band-check-{a.seed}.ndjson"
    if a.report:
        report([json.loads(l) for l in out.read_text(encoding="utf-8").splitlines() if l.strip()])
        return
    items = sample(a.sample, a.seed)
    key = os.environ["OPENROUTER_API_KEY"]
    rows = []
    with concurrent.futures.ThreadPoolExecutor(16) as ex:
        for f in concurrent.futures.as_completed([ex.submit(judge, it, a.model, key) for it in items]):
            try:
                rows.append(f.result())
            except Exception as e:  # noqa: BLE001
                print("error:", str(e)[:160])
    rows.sort(key=lambda r: (r["claim"], r["entry"]))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    report(rows)


if __name__ == "__main__":
    main()
