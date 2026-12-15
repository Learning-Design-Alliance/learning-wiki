#!/usr/bin/env python3
"""write_gap_elements.py: write the elements the mined patterns name and the wiki lacks.

A mined pattern's phase whose element the wiki had no page for says "an element the wiki does not have yet
(<name>)" (write_mined_patterns.py). Each such phase is a step a course builder cannot resolve to a pack.
On 2026-12-15 there were 54 distinct names. Many are one building block under several names (tiered content,
tiered activities, tiered objectives) or an element the wiki already has under another name, so:

  1. Consolidate (model A, then model B). A is shown every name with the phases that use it and the
     existing elements (canonical or not) nearest each by embedding, and groups the names: a group either IS
     an existing element, or is one new element (slug, title, description), or is not a building block at all
     (a step specific to one pattern). B checks each group on its own. Only a group both agree on is acted on.
  2. Write each agreed new element in the Element template, from a fixed list of the wiki's claims nearest it,
     by write_mined_patterns.py's route: one model writes, code checks links and caps markers, a second model
     reads the page against the claims' text and lists unsupported statements, and the writer revises.
     `## Key Sources` is copied from the cited claims, never generated. New elements are `canonical: true`, so
     the sequencers offer them.
  3. Every phase line naming a resolved gap is relinked to its element.

Decisions are kept in eval/gap-elements/ (committed).

    python3 scripts/write_gap_elements.py --plan     # consolidate only, write nothing
    python3 scripts/write_gap_elements.py --write
"""
import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import link_design_patterns as ldp  # noqa: E402
import write_mined_patterns as wm  # noqa: E402

OUT = ROOT / "eval" / "gap-elements"
GAP = re.compile(r"an element the wiki does not have yet \(([^)]+)\)")
TODAY = date.today().isoformat()

GROUP_PROMPT = """A learning-design wiki keeps ELEMENTS: building blocks that one step of a lesson or course uses (a debrief,
a quiz, worked examples, peer review), general across subjects. Patterns written from the wiki's designs named
the element names below for phases the wiki had no element page for. Each name is shown with the phases that use
it and the existing elements nearest it.

{gaps}

Group the names. For each group decide ONE of:
- "existing": the phases use an existing element listed under one of its names (give its id);
- "new": a genuine building block the wiki lacks, general across subjects (give a slug, a title and a one-sentence
  description); join names that are one building block;
- "skip": not a reusable building block (a step specific to one pattern or programme, or a whole activity).
Reply with JSON only: {{"groups": [{{"names": ["..."], "decision": "existing" | "new" | "skip",
  "element": "<existing id, for existing>", "slug": "", "title": "", "description": "", "why": ""}}]}}"""

CHECK_PROMPT = """A learning-design wiki keeps ELEMENTS: building blocks one step of a lesson or course uses, general across
subjects. A reviewer proposed this decision about element names that patterns used for phases the wiki had no page
for. Judge it independently.

NAMES AND THE PHASES THAT USE THEM:
{gaps}

DECISION: {decision}

Is the decision right? For "existing", is that element the building block these phases use? For "new", is it a
genuine, general building block, and is none of the listed existing elements already it? Reply with JSON only:
{{"ok": true | false, "why": "<one sentence>"}}"""

ELEMENT_PROMPT = """You are writing one ELEMENT page for a learning-design wiki that course designers and course-building agents
read. An element is a building block one step of a lesson or course uses, general across subjects.

TITLE: {title}
DESCRIPTION: {description}
PATTERN PHASES THAT USE IT:
{phases}

CLAIMS you may cite. Each shows its slug, title, evidence line, CAP (the strongest marker it allows) and the first
lines of its evidence. These are the only claims you may link, and you may say about a claim only what its text
says: no numbers, settings, populations or effects not shown.
{claims}

Other pages you may link (and no others):
ELEMENTS: {elements}
PRINCIPLES: {principles}

Write exactly these sections, as in the wiki's Element template:
## Description   (what the element is and how it functions; 1-2 paragraphs)
## Design Implications
### Context
#### Requirements   (bullets)
#### Constraints    (bullets; a claim cited here takes - or ~, never +)
### Target Learners  (bullets)
### Target Learning Goals  (bullets)
### Affordances   (bullets linking principles from the list)
### Claims   (bullets: one claim link each, with a sentence on what it shows for this element)
## Related Elements   (bullets from ELEMENTS)

Link a claim as `[words](../claims/<slug>.md) [<d><s>]`, d one of + ~ -, s one of S M W and never above the claim's
CAP. Link elements and principles as `[Title](../elements/<id>.md)` and `../principles/`. Where no offered claim
tests the element, say so as "no claim in this wiki tests ..." and keep the guidance labelled as a proposal. No
DOIs, no reference list, no frontmatter, no H1. Reply with the sections only, between <page> and </page>."""


def gaps_in_patterns():
    gaps = {}
    for f in sorted((ROOT / "patterns").glob("*.md")):
        for line in f.read_text(encoding="utf-8").split("\n"):
            m = GAP.search(line)
            if m:
                ph = re.sub(r"\s+", " ", line)
                gaps.setdefault(m.group(1).strip(), []).append((f.stem, ph[:300]))
    return gaps


def all_elements():
    out = {}
    for f in sorted((ROOT / "elements").glob("*.md")):
        if f.stem == "index":
            continue
        fm = f.read_text(encoding="utf-8", errors="replace").split("\n---", 1)[0]
        t = re.search(r'^title:\s*"?(.+?)"?\s*$', fm, re.M)
        d = re.search(r'^description:\s*"?(.+?)"?\s*$', fm, re.M)
        out[f.stem] = {"title": t.group(1) if t else f.stem, "desc": (d.group(1) if d else "")[:200],
                       "canonical": bool(re.search(r"^canonical:\s*true\s*$", fm, re.M))}
    return out


def consolidate():
    OUT.mkdir(parents=True, exist_ok=True)
    gaps = gaps_in_patterns()
    els = all_elements()
    eids = sorted(els)
    ev = ldp.embed([f"{els[e]['title']}. {els[e]['desc']}" for e in eids])
    names = sorted(gaps)
    gv = ldp.embed([f"{n.replace('-', ' ')}: {gaps[n][0][1]}" for n in names])
    near = {n: [eids[j] for j in ldp.nearest(gv[i], ev, 8)] for i, n in enumerate(names)}

    def block(ns):
        rows = []
        for n in ns:
            rows.append(f"- {n}\n" + "\n".join(f"    phase in {p}: {t}" for p, t in gaps[n][:2])
                        + "\n    nearest existing: " + "; ".join(f"{e} ({els[e]['title']})" for e in near[n]))
        return "\n".join(rows)

    a, c1 = ldp.ask(GROUP_PROMPT.format(gaps=block(names)), wm.WRITER, 16000)
    groups = [g for g in (a or {}).get("groups") or [] if isinstance(g, dict)]

    def check(g):
        ns = [n for n in g.get("names") or [] if n in gaps]
        if not ns:
            return None
        if g.get("decision") == "existing":
            dec = f"existing element {g.get('element')} ({els.get(g.get('element'), {}).get('title')})"
        elif g.get("decision") == "new":
            dec = f"new element {g.get('slug')}: {g.get('title')}. {g.get('description')}"
        else:
            return {**g, "names": ns, "ok": True, "checked": False}
        v, c = ldp.ask(CHECK_PROMPT.format(gaps=block(ns), decision=dec), ldp.MODEL_B, 4000)
        return {**g, "names": ns, "ok": (v or {}).get("ok") is True, "check_why": (v or {}).get("why"),
                "checked": True, "cost": c}

    with ThreadPoolExecutor(8) as pool:
        res = [r for r in pool.map(check, groups) if r]
    for r in res:
        if r.get("decision") == "existing" and r.get("element") not in els:
            r["ok"] = False
        if r.get("decision") == "new":
            r["slug"] = ldp.re.sub(r"[^a-z0-9-]+", "-", str(r.get("slug") or "").lower()).strip("-")
            if r["slug"] in els:
                r["ok"], r["check_why"] = False, "slug already an element"
    covered = {n for r in res for n in r["names"]}
    plan = {"gaps": len(names), "unassigned": sorted(set(names) - covered), "cost_usd": round(
        c1 + sum(r.get("cost", 0) for r in res), 3), "groups": res}
    (OUT / "plan.json").write_text(json.dumps(plan, indent=1) + "\n")
    agreed = [r for r in res if r["ok"]]
    print(json.dumps({"gaps": len(names), "groups": len(res),
                      "existing_agreed": sum(r["decision"] == "existing" for r in agreed),
                      "new_agreed": sum(r["decision"] == "new" for r in agreed),
                      "skip": sum(r["decision"] == "skip" for r in res),
                      "disagreed": sum(not r["ok"] for r in res), "cost_usd": plan["cost_usd"]}))
    return plan


def write_elements(plan):
    import search_signals as ss  # noqa: F401  (embedding helpers via ldp)
    import mine_patterns as mp
    gaps = gaps_in_patterns()
    new = [g for g in plan["groups"] if g["ok"] and g["decision"] == "new"]
    ids, types, titles, descs = mp.load_index()
    emb = np.load(mp.RUNS.parent / "search-graph-relinked" / "emb.npy", mmap_mode="r")
    docs = [json.loads(l) for l in open(mp.RUNS.parent / "search-graph-relinked" / "docs.ndjson")]
    rows = {t: [k for k, d in enumerate(docs) if d["type"] == t] for t in ("claim", "element", "principle")}
    vecs = {t: mp.normed(emb, r) for t, r in rows.items()}
    did = [d["id"] for d in docs]
    gv = ldp.embed([f"{g['title']}. {g['description']}" for g in new])
    gv = np.asarray(gv, dtype=np.float32)
    els = all_elements()

    def near(kind, v, k):
        return [did[rows[kind][j]].split("/", 1)[1] for j in np.argsort(-(vecs[kind] @ v))[:k]]

    def one(i):
        g = new[i]
        v = gv[i]
        infos = [x for x in (wm.claim_info(c) for c in near("claim", v, 20)) if x]
        offered = {x["slug"]: x for x in infos}
        elist = [e for e in near("element", v, 12) if e in els]
        plist = near("principle", v, 8)
        allowed = {"elements": set(elist), "principles": set(plist), "patterns": set()}
        phases = "\n".join(f"- {p}: {t}" for n in g["names"] for p, t in gaps.get(n, [])[:2])
        prompt = ELEMENT_PROMPT.format(title=g["title"], description=g["description"], phases=phases,
                                       claims=wm.claims_block(infos),
                                       elements=", ".join(f"{e} ({els[e]['title']})" for e in elist),
                                       principles=", ".join(plist))
        msgs = [{"role": "user", "content": prompt}]
        cost, probs, body = 0.0, ["no reply"], None
        for rnd in range(4):
            txt, c = wm.call(msgs, wm.WRITER, 12000)
            cost += c
            m = re.search(r"<page>\s*(.*?)\s*</page>", txt or "", re.S)
            if not m:
                probs = ["reply had no <page> block"]
                continue
            body = m.group(1).strip()
            body, probs = wm.mechanical(body, offered, allowed)
            probs = [p for p in probs if not p.startswith("missing section")]
            for h in ("## Description", "## Design Implications", "## Related Elements"):
                if h not in body:
                    probs.append(f"missing section `{h}`")
            if not probs:
                rv, c2 = ldp.ask(wm.REVIEW_PROMPT.format(claims=wm.claims_block(infos), page=body), wm.REVIEWER, 8000)
                cost += c2
                probs = ((rv or {}).get("problems") or []) if rv is not None else ["reviewer returned nothing"]
            if not probs:
                break
            msgs = [msgs[0], {"role": "assistant", "content": txt},
                    {"role": "user", "content": wm.REVISE_PROMPT.replace("(<page>...</page><further>...</further>)",
                                                                         "(<page>...</page>)").format(
                        problems="\n".join(f"- {x}" for x in probs))}]
        rec = {"slug": g["slug"], "names": g["names"], "cost": cost, "problems": probs,
               "status": "written" if not probs else "held"}
        if not probs:
            cited = sorted(set(re.findall(r"\]\(\.\./claims/([^)#\s]+)\.md", body)))
            srcs, keys = [], set()
            for s_ in cited:
                for src in offered[s_]["sources"]:
                    t = str(src.get("title") or "").strip()
                    k = str(src.get("resource") or t)
                    if t and k not in keys:
                        keys.add(k)
                        srcs.append(t)
            desc = g["description"].replace('"', "'")
            page = "\n".join(["---", "type: element", f"id: {g['slug']}", f"title: \"{g['title']}\"",
                              f"description: \"{desc}\"", "canonical: true", "status: review", "generated:",
                              "  by: claude/unspecified", f"  at: {TODAY}", "---", "", f"# {g['title']}", "",
                              "> **Element** · [All elements](index.md)", "", body, "", "## Examples",
                              "- Patterns that use this element are listed in the reverse index.", "",
                              "## Key Sources"] + ([f"- {t}" for t in srcs[:12]] or ["- See the cited claims."]))
            (ROOT / "elements" / f"{g['slug']}.md").write_text(page.rstrip() + "\n")
        print(f"{rec['status']:7s} {g['slug']} (${cost:.3f})", flush=True)
        return rec

    with ThreadPoolExecutor(6) as pool:
        recs = list(pool.map(one, range(len(new))))
    (OUT / "pages.ndjson").write_text("".join(json.dumps(r) + "\n" for r in recs))
    return recs


def relink(plan):
    els = all_elements()
    target = {}
    for g in plan["groups"]:
        if not g["ok"]:
            continue
        e = g.get("element") if g["decision"] == "existing" else g.get("slug")
        if e in els:
            for n in g["names"]:
                target[n] = e
    changed = 0
    for f in sorted((ROOT / "patterns").glob("*.md")):
        t = f.read_text(encoding="utf-8")
        new = GAP.sub(lambda m: (f"[{els[target[m.group(1).strip()]]['title']}](../elements/"
                                 f"{target[m.group(1).strip()]}.md)") if m.group(1).strip() in target else m.group(0), t)
        if new != t:
            f.write_text(new)
            changed += 1
    print(json.dumps({"relinked_names": len(target), "patterns_changed": changed}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    m = ap.add_mutually_exclusive_group(required=True)
    m.add_argument("--plan", action="store_true")
    m.add_argument("--write", action="store_true")
    a = ap.parse_args()
    plan = consolidate() if a.plan or not (OUT / "plan.json").exists() else json.loads((OUT / "plan.json").read_text())
    if a.write:
        write_elements(plan)
        relink(plan)


if __name__ == "__main__":
    main()
