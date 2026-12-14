#!/usr/bin/env python3
"""Graph-task search study (eval/search/graph-tasks/PREREGISTRATION.md).

Subcommands are added in the order the pre-registration fixes:

    draw   seeded draw of each query's subject, written before any query or ranker exists

The draw is what keeps the query writer from choosing subjects that suit one system:
every query is written from its drawn subject alone.
"""
import argparse
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDY = ROOT / "eval/search/graph-tasks"
SEED = 20261214
PER_FAMILY = 40

# Family A: the tag values a designer's situation is described in (evidence-dimensions.json).
# "?", "mixed" and "unknown" are left out: a designer states a situation, not an absence.
POPULATION_AGE = {"pre-k-12": ["child", "adolescent"], "postsecondary": ["adult"],
                  "adult-workplace": ["adult"]}
EXPERTISE = ["novice", "intermediate", "advanced"]
SETTING = ["classroom", "online-self-paced", "online-instructor-led", "workplace-clinical"]
KNOWLEDGE = ["verbal-association", "concept", "procedure", "principle", "complex-skill",
             "metacognitive-strategy", "attitude-motivation"]
ASKED_KIND = ["strategy", "pattern", "design", "any"]


def canonical(folder):
    out = []
    for p in sorted((ROOT / folder).glob("*.md")):
        if p.name == "index.md":
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        fm = text.split("\n---", 1)[0]
        if re.search(r"^canonical:\s*true\s*$", fm, re.M) and not re.search(r"^hypothesis:", fm, re.M):
            m = re.search(r"^title:\s*(.+)$", fm, re.M)
            out.append({"kind": folder, "slug": p.stem,
                        "title": (m.group(1).strip().strip('"\'') if m else p.stem)})
    return out


def draw(_args):
    rng = random.Random(SEED)
    pools = {f: canonical(f) for f in ("principles", "patterns", "elements", "theories")}
    rows = []

    def phrasings():
        # half named, half described, in a shuffled order per family
        ph = ["named"] * (PER_FAMILY // 2) + ["described"] * (PER_FAMILY // 2)
        rng.shuffle(ph)
        return ph

    ph = phrasings()
    for i in range(PER_FAMILY):
        band = rng.choice(sorted(POPULATION_AGE))
        rows.append({"family": "A", "phrasing": ph[i], "subject": {
            "population_band": band, "age": rng.choice(POPULATION_AGE[band]),
            "expertise": rng.choice(EXPERTISE), "setting": rng.choice(SETTING),
            "knowledge_type": rng.choice(KNOWLEDGE), "asked_kind": rng.choice(ASKED_KIND)}})

    for fam, folders in (("B", ["principles", "patterns", "elements"]),
                         ("C", ["theories", "principles"]),
                         ("D", ["patterns", "elements", "principles"])):
        pool = [p for f in folders for p in pools[f]]
        picks = rng.sample(pool, PER_FAMILY)
        ph = phrasings()
        for i, p in enumerate(picks):
            rows.append({"family": fam, "phrasing": ph[i], "subject": p})

    # stratified tune/test split by family and phrasing
    for fam in "ABCD":
        for phr in ("named", "described"):
            cell = [r for r in rows if r["family"] == fam and r["phrasing"] == phr]
            idx = list(range(len(cell)))
            rng.shuffle(idx)
            for k, j in enumerate(idx):
                cell[j]["split"] = "tune" if k < len(cell) // 2 else "test"

    for n, r in enumerate(rows, 1):
        r["id"] = f"g{n:03d}"
    out = STUDY / "subjects.ndjson"
    with out.open("w") as fh:
        for r in rows:
            fh.write(json.dumps({"id": r["id"], **{k: v for k, v in r.items() if k != "id"}}) + "\n")
    print(f"wrote {len(rows)} drawn subjects to {out.relative_to(ROOT)}; "
          f"pools: " + ", ".join(f"{k} {len(v)}" for k, v in pools.items()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("draw").set_defaults(fn=draw)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
