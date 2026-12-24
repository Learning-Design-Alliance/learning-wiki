#!/usr/bin/env python3
"""
install_synthesis_specs.py — add an agent's groupings of claims to eval/synthesis/ and to the pages they were made for.

Agents read a principle or pattern page's claims and write, per page, which claims bear on which question
(`{"page", "findings": [{"hub", "marker", "question", "members": [[slug, "+|~|-"], ...]}]}`). This folds those files
into the specs `synthesize_claim.py` renders:

    python3 scripts/install_synthesis_specs.py DIR           # say what would change
    python3 scripts/install_synthesis_specs.py DIR --apply   # write the specs and each page's list of questions
    # then, one at a time: synthesize_claim.py --apply <each spec it names>

- A hub shared by several pages carries one table, so every spec naming it gets the union of their members.
- Where two readers gave one claim different directions under one hub, the cautious one stands: `~`, unless one of them
  is the spec already in the repo, which is kept. Each is listed.
- A finding resting on fewer than three distinct studies is dropped, unless its table already exists.
- A page gains one line per new question under `## The evidence by question`, created after the situation table where
  it is missing. Nothing already on the page is changed.
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import synthesize_claim as sc  # noqa: E402

SPECS = WIKI_ROOT / "eval" / "synthesis"
HEAD = "## The evidence by question"
INTRO = ("Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct "
         "study, with those that count against it. No effect is averaged.")


def exists(slug: str) -> bool:
    return (WIKI_ROOT / "claims" / f"{slug}.md").exists()


def spec_name(page: str) -> str:
    kind, slug = page.split("/")
    p = SPECS / f"{slug}.json"
    if not p.exists():
        return p.name
    return p.name if json.loads(p.read_text(encoding="utf-8")).get("principle") == page else f"{kind.rstrip('s')}_{slug}.json"


def add_lines(page: str, new: list) -> int:
    """One line per hub the page's section does not name yet."""
    path = WIKI_ROOT / f"{page}.md"
    text = path.read_text(encoding="utf-8")
    live = re.sub(r"<!--.*?-->", lambda m: " " * len(m.group(0)), text, flags=re.S)    # same length, so offsets hold
    m = re.search(rf"^{HEAD}\n", live, re.M)
    end = None
    if m:
        nxt = re.search(r"^(?:## |<!-- )", text[m.end():], re.M)
        end = m.end() + (nxt.start() if nxt else len(text) - m.end())
        section = text[m.end():end]
    else:
        section = ""
    lines = [f"- *{f['question'].strip()}* [{sc.title_of(f['hub'])}](../claims/{f['hub']}.md) {f['marker']}"
             for f in new if f"/{f['hub']}.md" not in section]
    if not lines:
        return 0
    if m:
        text = text[:end].rstrip("\n") + "\n" + "\n".join(lines) + "\n\n" + text[end:]
    else:
        heads = [(h.start(), h.group(1)) for h in re.finditer(r"^## (.+)$", live, re.M)]
        names = [n for _, n in heads]
        after = next((n for n in ("Fitting the design to a situation", "Design", "Implications") if n in names), None)
        i = names.index(after) + 1 if after else len(names)
        at = heads[i][0] if i < len(heads) else len(text)
        text = text[:at].rstrip("\n") + f"\n\n{HEAD}\n\n{INTRO}\n\n" + "\n".join(lines) + "\n\n" + text[at:]
    path.write_text(text.rstrip("\n") + "\n", encoding="utf-8")
    return len(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    specs = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(SPECS.glob("*.json"))}
    before = {n: json.dumps(s, sort_keys=True) for n, s in specs.items()}
    members, question, settled = collections.defaultdict(dict), {}, set()
    for s in specs.values():
        for f in s["findings"]:
            question.setdefault(f["hub"], f["question"])
            for slug, d in f["members"]:
                members[f["hub"]].setdefault(slug, d)
                settled.add((f["hub"], slug))
    clashes, missing, per_page = [], 0, collections.defaultdict(list)
    for p in sorted(Path(args.dir).glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for f in d["findings"]:
            hub = f["hub"]
            if not exists(hub):
                missing += 1
                continue
            per_page[d["page"]].append(f)
            question.setdefault(hub, f["question"])
            for slug, way in f["members"]:
                if slug == hub or not exists(slug):
                    missing += not exists(slug)
                    continue
                have = members[hub].get(slug)
                if have is None:
                    members[hub][slug] = way
                elif have != way:
                    clashes.append((hub, slug, have, way))
                    if (hub, slug) not in settled:
                        members[hub][slug] = "~"
    known = {f["hub"] for s in specs.values() for f in s["findings"]}
    thin = {h for h in members if h not in known
            and len(sc.build({"hub": h, "members": [[m, "+"] for m in members[h]]})[2]) < 3}
    lines = 0
    for page, found in per_page.items():
        name = next((n for n, s in specs.items() if s["principle"] == page), None) or spec_name(page)
        spec = specs.setdefault(name, {"principle": page, "note": "Groupings by agents from the claims they read "
                                       "(install_synthesis_specs.py).", "findings": []})
        have = {f["hub"] for n, s in specs.items() if s["principle"] == page for f in s["findings"]}
        fresh = [f for f in found if f["hub"] not in have and f["hub"] not in thin]
        spec["findings"] += [{"hub": f["hub"], "question": question[f["hub"]], "members": []} for f in fresh]
        if args.apply:
            lines += add_lines(page, [f for f in found if f["hub"] not in thin])
    changed = []
    for n, s in specs.items():
        for f in s["findings"]:
            f["members"] = [[m, w] for m, w in members[f["hub"]].items()]
        s["findings"] = [f for f in s["findings"] if f["members"]]
        if s["findings"] and json.dumps(s, sort_keys=True) != before.get(n):
            changed.append(n)
            if args.apply:
                (SPECS / n).write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    hubs = {f["hub"] for s in specs.values() for f in s["findings"]}
    held = {m for h in hubs for m in members[h]} | hubs
    print(f"{len(per_page)} pages read; {len(hubs - known)} new tables, {len(hubs)} in all; {len(held)} claims in a table; "
          f"{len(thin)} dropped on fewer than three studies; {len(clashes)} direction clashes; {missing} missing claims; "
          f"{lines} lines added to pages")
    for c in clashes:
        print("  clash", *c)
    (Path(args.dir).parent / "changed-specs.txt").write_text("\n".join(changed) + "\n", encoding="utf-8")
    print(f"{len(changed)} specs {'written' if args.apply else 'would change'}")


if __name__ == "__main__":
    main()
