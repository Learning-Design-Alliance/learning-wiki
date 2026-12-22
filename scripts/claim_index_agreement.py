#!/usr/bin/env python3
"""How far the coded evidence cells behind claim-index/ can be trusted, field by field.

Three measurements, each reproducible from committed files:

  --models        a second model re-codes a fixed sample of entries (code_evidence_axes.py --run <run>
                  --model <second model>); this compares its first cell per entry with the store's, per
                  field: raw agreement and Cohen's kappa over all entries, the same where both models state
                  a value, and how often exactly one of them says "?". Writes eval/claim-index/models.json.
  --human-sheet   writes eval/claim-index/human-sample.csv: entries from the same sample for a person to
                  code BLIND (no model value is in the sheet), with the source to read.
  --human         reads a filled sheet and compares the person's values with the store's, per field.

Agreement between two models is not accuracy: both can be wrong the same way. It says which fields a
filter can lean on and which are soft. Only the human comparison measures accuracy.

    python3 scripts/claim_index_agreement.py --models --run agree-gemini
    python3 scripts/claim_index_agreement.py --human-sheet --run agree-gemini --n 100
    python3 scripts/claim_index_agreement.py --human eval/claim-index/human-sample.csv
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import evidence_cells  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "eval" / "claim-index"
FIELDS = [("L", "expertise"), ("L", "age"), ("G", "knowledge_type"), ("C", "setting"), ("C", "duration"),
          ("D", "variable"), ("O", "outcome"), ("O", "timing"), ("result", "direction"), ("result", "design")]


def value(cell: dict, axis: str, field: str) -> str:
    return str((cell.get(axis) or {}).get(field, "?"))


def kappa(pairs: list) -> tuple:
    n = len(pairs)
    if not n:
        return None, None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in ca) / n / n
    return round(po, 3), (round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0)


def compare(pairs_by_field: dict) -> dict:
    out = {}
    for field, pairs in pairs_by_field.items():
        stated = [(a, b) for a, b in pairs if a != "?" and b != "?"]
        po, k = kappa(pairs)
        spo, sk = kappa(stated)
        out[field] = {"n": len(pairs), "agreement": po, "kappa": k, "both_stated_n": len(stated),
                      "both_stated_agreement": spo, "both_stated_kappa": sk,
                      "one_says_unstated": round(sum((a == "?") != (b == "?") for a, b in pairs) / max(1, len(pairs)), 3)}
    return out


def paired(run: str) -> list:
    store = {r["key"]: r for r in evidence_cells.read("cells")}
    other = {r["key"]: r for r in evidence_cells.read(run)}
    return [(store[k], other[k]) for k in sorted(other) if k in store and store[k]["cells"] and other[k]["cells"]]


def models(run: str) -> dict:
    pairs = paired(run)
    by = {f: [(value(a["cells"][0], ax, f), value(b["cells"][0], ax, f)) for a, b in pairs] for ax, f in FIELDS}
    second = sorted({(b.get("coder") or {}).get("model", "?") for _, b in pairs})
    first = collections.Counter((a.get("coder") or {}).get("model", "unrecorded (default openai/gpt-5.6-luna)")
                                for a, _ in pairs)
    return {"run": run, "entries": len(pairs), "first_coder": dict(first), "second_coder": second,
            "compared": "first cell of each entry", "fields": compare(by)}


def human_sheet(run: str, n: int, seed: int) -> Path:
    pairs = paired(run)
    rng = random.Random(seed)
    pick = rng.sample(pairs, min(n, len(pairs)))
    path = OUT / "human-sample.csv"
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["key", "claim", "entry", "source", "claim_page"] + [f for _, f in FIELDS] + ["notes"])
        for a, _ in sorted(pick, key=lambda p: p[0]["key"]):
            src = a.get("source") or ""
            if src.startswith("doi:"):
                src = "https://doi.org/" + src[4:]
            w.writerow([a["key"], a["claim"], a["entry"], src, f"claims/{a['claim']}.md#{a['entry']}"]
                       + [""] * len(FIELDS) + [""])
    return path


def human(path: Path) -> dict:
    store = {r["key"]: r for r in evidence_cells.read("cells")}
    by = collections.defaultdict(list)
    for row in csv.DictReader(path.open(encoding="utf-8")):
        rec = store.get(row["key"])
        if not rec or not rec["cells"]:
            continue
        for ax, f in FIELDS:
            if row.get(f, "").strip():
                by[f].append((row[f].strip(), value(rec["cells"][0], ax, f)))
    return {"sheet": str(path.relative_to(ROOT)), "fields": compare(by)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", action="store_true")
    ap.add_argument("--human-sheet", action="store_true")
    ap.add_argument("--human", type=Path)
    ap.add_argument("--run", default="agree-gemini")
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--seed", type=int, default=20261219)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.models:
        res = models(a.run)
        (OUT / "models.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        print(f"{res['entries']} entries coded by both; second coder {res['second_coder']}")
        for f, m in res["fields"].items():
            print(f"  {f:15} kappa {m['kappa']}  both stated: n={m['both_stated_n']} agreement "
                  f"{m['both_stated_agreement']}  one says '?': {m['one_says_unstated']}")
    if a.human_sheet:
        print("wrote", human_sheet(a.run, a.n, a.seed).relative_to(ROOT))
    if a.human:
        print(json.dumps(human(a.human), indent=1))


if __name__ == "__main__":
    main()
