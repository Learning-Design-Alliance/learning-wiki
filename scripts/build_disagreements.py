#!/usr/bin/env python3
"""
build_disagreements.py — `disagreements.md`: the questions on which the wiki's studies point different ways.

    python3 scripts/build_disagreements.py            # write disagreements.md (build_indexes.py runs it)
    python3 scripts/build_disagreements.py --check    # exit 1 if the committed copy is stale

A study table (eval/synthesis/, synthesize_claim.py) says of each claim whether it supports the table's general claim,
qualifies it or counts against it. Read across all tables, that shows where research is settled, where it divides, and
where nobody has reported the contrary result. This page lists the divided questions, most contested first: at least
two distinct studies on each side.

It counts distinct studies and draws no verdict: a count is not a vote, since a large trial and a small one each count
once. A study reached through claims of both directions is counted as qualifying.
"""
import argparse
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import synthesize_claim as sc  # noqa: E402
from synthesize_claim import WIKI_ROOT  # noqa: E402
import json  # noqa: E402

OUT = WIKI_ROOT / "disagreements.md"


def tables() -> dict:
    """{hub: {"question", "pages", "+", "~", "-"}}, counting distinct studies by direction."""
    specs, out = {}, {}
    for p in sorted((WIKI_ROOT / "eval" / "synthesis").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for f in d["findings"]:
            have = specs.setdefault(f["hub"], {"question": f["question"], "pages": set(), "members": f["members"]})
            have["pages"].add(d["principle"])
    for hub, s in specs.items():
        try:
            _, _, studies = sc.build({"hub": hub, "members": s["members"]})
        except SystemExit:
            continue
        n = collections.Counter()
        for st in studies.values():
            ways = {"+" if b == "hub" else b for _, b in st["claims"]}
            n["~" if len(ways) > 1 else ways.pop()] += 1
        out[hub] = {**s, "n": n}
    return out


def render(t: dict) -> str:
    split = sorted((h for h, s in t.items() if s["n"]["-"] >= 2 and s["n"]["+"] >= 2),
                   key=lambda h: (-min(t[h]["n"]["-"], t[h]["n"]["+"]), -sum(t[h]["n"].values()), h))
    against = [h for h, s in t.items() if s["n"]["-"]]
    big = sorted((h for h, s in t.items() if not s["n"]["-"] and not s["n"]["~"] and s["n"]["+"] >= 8),
                 key=lambda h: (-t[h]["n"]["+"], h))

    def page(p):
        return f"[{p.split('/')[1].replace('-', ' ')}]({p}.md)"

    lines = ["# Where studies disagree", "",
             "The questions on which the studies in this wiki point different ways, most divided first. Read the table on the "
             "linked claim before choosing a side: studies often differ in who was taught, for how long, and what the comparison "
             "group did, and that is usually the more useful thing to learn.", "",
             f"The wiki gathers studies into **{len(t):,} tables**, one per question. In {len(against):,} of them at least one "
             f"study counts against the general claim, and in **{len(split):,}** at least two studies stand on each side.", "",
             "**These counts are not votes.** A trial with thousands of pupils and one with thirty each count once, reviews "
             "repeat some of the studies counted beside them, and a wiki is not a systematic search. \"Against\" includes a clear "
             "finding of no difference. Directions were assigned by AI readers, and no person has checked them.", "",
             "| Question | General claim, with its table | Support | Depends | Against | Used on |", "|---|---|---|---|---|---|"]
    for h in split:
        s = t[h]
        used = ", ".join(page(p) for p in sorted(s["pages"])[:3])
        lines.append(f"| {s['question'].strip().replace('|', '/')} | [{sc.title_of(h).replace('|', '/')}](claims/{h}.md) | "
                     f"{s['n']['+']} | {s['n']['~']} | {s['n']['-']} | {used} |")
    lines += ["", "## No contrary study found", "",
              f"{len(big)} tables hold eight or more studies that all support the general claim. That can mean a robust result, or "
              "that studies finding nothing were never published or never reached this wiki. These are the questions where a search for "
              "null results would teach us most.", ""]
    lines += [f"- {t[h]['question'].strip()} [{sc.title_of(h)}](claims/{h}.md): {t[h]['n']['+']} studies" for h in big]
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    text = render(tables())
    if ap.parse_args().check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.exit("disagreements.md is stale: run python3 scripts/build_disagreements.py")
        print("disagreements.md is current")
        return
    OUT.write_text(text, encoding="utf-8")
    print("wrote disagreements.md")


if __name__ == "__main__":
    main()
