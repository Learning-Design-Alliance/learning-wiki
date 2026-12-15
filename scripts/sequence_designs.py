#!/usr/bin/env python3
"""sequence_designs.py: give each design a `## Sequence` of phases, each naming the element it uses.

A design page describes one setting's course or lesson sequence, but on 2026-12-15 only 13 of 6,889 had a
sequence section and 27 linked any element: the steps lived in the Description prose, so nothing said which
building block each step used. learning-design-spec builds a course as phases that each name a wiki element
(which it resolves to the Lazuli packs that realise it), and the mined patterns are written that way. This
writes designs the same way, so a design reaches its elements and a course builder can start from it.

For each design:
  1. Candidates: the canonical elements nearest the design by embedding (qwen3-embedding-8b), plus, with
     --pack-catalog, every canonical element some pack realises, marked so. Pages name elements only, never a
     pack (maintainer, 2026-12-14). The catalog is read, never written.
  2. Model A reads the design page and writes its phases in order: name, role, the candidate element it uses
     (or none), what it does, and a SHORT VERBATIM QUOTE from the page that shows the step. It may also name
     a canonical principle the page explicitly says it applies, with a quote.
  3. Code drops any phase whose quote is not in the page text, and any element or principle not offered.
  4. Model B, a different model, is shown the page and each phase with its element, and confirms or rejects
     the element. A rejected element leaves its phase in the sequence without an element; a design keeps its
     sequence only if at least one phase's element is confirmed. A principle needs B's confirmation too.

Written to the design as `## Sequence` (after `## Patterns Used`, or before `## Related Designs`), one line a
phase: `1. **Phase** (role): [Element](../elements/<id>.md). What it does.`, and confirmed principles as
`## Principles Applied`. A design that already has a sequence section is left alone. Decisions are kept in
eval/design-sequences/decisions.ndjson (committed), keyed by design and a hash of its text, so a run resumes
and a batch pays only for designs it has not judged.

    python3 scripts/sequence_designs.py --all [--limit N] [--dry-run] [--pack-catalog <spec>/knowledge/pack-catalog.json]
    python3 scripts/sequence_designs.py --new        # untracked designs (run_scrape_batch)
    python3 scripts/sequence_designs.py --patterns   # patterns without `## Phases and elements`
    python3 scripts/sequence_designs.py designs/<slug>.md ...
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import link_design_patterns as ldp  # noqa: E402  (ask, embed, nearest, page_text)

DECISIONS = ROOT / "eval" / "design-sequences" / "decisions.ndjson"
MODEL_A, MODEL_B = ldp.MODEL_A, ldp.MODEL_B
K_ELEMENTS, K_PRINCIPLES = 25, 8

DRAFT = """A learning-design wiki keeps ELEMENTS: the building blocks one step of a lesson or course uses (a debrief, a
worked example, a quiz, peer review). Below is a DESIGN page: one setting's course or lesson sequence.

Write the design's sequence as the phases a learner goes through, in order (2 to 8 phases). For each phase:
- "phase": a short name; "role": one or two words for what the step does;
- "element": the id of the ELEMENT it uses, from the list below only, or null if none fits;
- "does": one clause, in this design's own terms;
- "quote": a SHORT VERBATIM quote (5 to 25 words, copied exactly) from the page that shows this step.
Use only steps the page describes. If the page describes no sequence of steps, return "phases": [].

Also list any PRINCIPLE from the list below that the page EXPLICITLY says it applies or is built on (not one it
merely resembles), each with a verbatim quote. Usually none.

DESIGN PAGE:
{design}

ELEMENTS:
{elements}

PRINCIPLES:
{principles}

Reply with JSON only:
{{"phases": [{{"phase": "", "role": "", "element": "<id or null>", "does": "", "quote": ""}}],
  "principles": [{{"principle": "<id>", "quote": ""}}]}}"""

CHECK = """A learning-design wiki is writing a DESIGN page's sequence as phases, each naming the ELEMENT (building block)
that step uses. Another reviewer proposed the phases below, each with a quote from the page. Judge each element
independently: is it the building block this step of THIS design actually uses, as the page describes it? A
loosely related element is a no. Judge each principle: does the page explicitly say it applies it?

DESIGN PAGE:
{design}

PROPOSED PHASES:
{phases}

PROPOSED PRINCIPLES:
{principles}

Reply with JSON only: {{"phases": [{{"n": <phase number>, "element_ok": true | false}}],
                        "principles": [{{"principle": "<id>", "ok": true | false}}]}}"""


def canonical(folder):
    out = {}
    for f in sorted((ROOT / folder).glob("*.md")):
        if f.stem == "index":
            continue
        fm = f.read_text(encoding="utf-8", errors="replace").split("\n---", 1)[0]
        if not re.search(r"^canonical:\s*true\s*$", fm, re.M) or re.search(r"^hypothesis:", fm, re.M):
            continue
        t = re.search(r'^title:\s*"?(.+?)"?\s*$', fm, re.M)
        d = re.search(r'^description:\s*"?(.+?)"?\s*$', fm, re.M)
        out[f.stem] = {"title": t.group(1) if t else f.stem, "desc": (d.group(1) if d else "")[:200]}
    return out


def norm(s):
    return re.sub(r"\W+", " ", s.lower()).strip()


def has_sequence(text):
    return bool(re.search(r"^#{2,3} Sequence\s*$", text, re.M))


def write_sequence(path: Path, phases, principles, etitles, ptitles) -> bool:
    text = path.read_text(encoding="utf-8")
    if has_sequence(text):
        return False
    block = ["## Sequence",
             "<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs"
             " that realise it). Written by sequence_designs.py where two models agreed on the element. -->"]
    for i, p in enumerate(phases, 1):
        el = f"[{etitles[p['element']]}](../elements/{p['element']}.md)" if p.get("element") else "no wiki element named"
        does = str(p.get("does") or "").strip().rstrip(".")
        block.append(f"{i}. **{str(p.get('phase')).strip()}** ({str(p.get('role')).strip()}): {el}. "
                     f"{does[:1].upper() + does[1:]}.")
    block.append("")
    if principles:
        block += ["## Principles Applied"] + [f"- [{ptitles[x]}](../principles/{x}.md)" for x in principles] + [""]
    lines = text.split("\n")
    at = None
    if "## Patterns Used" in lines:
        i = lines.index("## Patterns Used") + 1
        while i < len(lines) and not lines[i].startswith("## "):
            i += 1
        at = i
    else:
        for head in ("## Related Designs", "## Examples", "## Key Sources"):
            if head in lines:
                at = lines.index(head)
                break
    if at is None:
        lines += [""] + block
    else:
        lines[at:at] = block
    path.write_text("\n".join(lines))
    return True


# ---------------------------------------------------------------- patterns (2026-12-15)
# The 76 mined patterns were written with `## Phases and elements`; the 54 written before them describe their
# sequence in prose (`## Sequence and conditional policy`, or `## Observation and adaptation` and `## Design
# Decisions` on the two oldest), and 10 of them named an element. --patterns gives each the same block, by the
# same two-model, quote-checked route as a design, read from those sections only.
PATTERN_SECTIONS = ("Description and scope", "Description", "Sequence and conditional policy",
                    "Observation and adaptation", "Design Decisions", "Elements and limits", "Elements")
PHASES_NOTE = ("<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs"
               " and components that realise it. Written by sequence_designs.py --patterns where two models agreed"
               " on the element; each phase is quoted from this page's sequence. -->")


def pattern_text(path: Path, n=7000) -> str:
    t = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8").split("\n---", 1)[-1], flags=re.S)
    parts, seen = [], set()
    for m in re.finditer(r"^## (.+?)\s*\n(.*?)(?=^## |\Z)", t, re.S | re.M):
        head = m.group(1).strip()
        if head in PATTERN_SECTIONS and head not in seen:
            seen.add(head)
            parts.append(f"## {head}\n{m.group(2).strip()}")
    return "\n\n".join(parts)[:n]


def write_pattern_phases(path: Path, phases, etitles) -> bool:
    text = path.read_text(encoding="utf-8")
    if re.search(r"^## Phases and elements\s*$", text, re.M):
        return False
    block = ["## Phases and elements", PHASES_NOTE]
    for i, p in enumerate(phases, 1):
        el = f"[{etitles[p['element']]}](../elements/{p['element']}.md)" if p.get("element") else "no wiki element named"
        does = str(p.get("does") or "").strip().rstrip(".")
        block.append(f"{i}. **{str(p.get('phase')).strip()}** ({str(p.get('role')).strip()}): {el}. "
                     f"{does[:1].upper() + does[1:]}.")
    block.append("")
    lines = text.split("\n")
    at = None
    for head in ("## Further evidence, not yet read against this model", "## Related Patterns", "## Examples",
                 "## Key Sources"):
        if head in lines:
            at = lines.index(head)
            break
    lines[at if at is not None else len(lines):at if at is not None else len(lines)] = block
    path.write_text("\n".join(lines))
    return True


def run(paths, dry, workers, pack_catalog, patterns=False):
    elements, principles = canonical("elements"), canonical("principles")
    packed = set()
    if pack_catalog:
        packed = {e for e in json.loads(Path(pack_catalog).read_text()).get("byElement", {}) if e in elements}
    eids, pids = sorted(elements), sorted(principles)
    ev = ldp.embed([f"{elements[e]['title']}. {elements[e]['desc']}" for e in eids])
    pv = ldp.embed([f"{principles[p]['title']}. {principles[p]['desc']}" for p in pids])
    if patterns:
        todo = [p for p in paths if not re.search(r"^## Phases and elements\s*$", p.read_text(encoding="utf-8"), re.M)]
        texts = {p.stem: pattern_text(p) for p in todo}
    else:
        todo = [p for p in paths if not has_sequence(p.read_text(encoding="utf-8"))]
        texts = {p.stem: ldp.page_text(p) for p in todo}
    print(f"{len(paths)} designs, {len(todo)} without a sequence; embedding", flush=True)
    dvec = dict(zip([p.stem for p in todo], ldp.embed([texts[p.stem][:2000] for p in todo]))) if todo else {}
    decided = {}
    if DECISIONS.exists():
        for line in DECISIONS.open():
            r = json.loads(line)
            decided[r["key"]] = r
    DECISIONS.parent.mkdir(parents=True, exist_ok=True)
    out = DECISIONS.open("a")

    def one(path):
        slug, design = path.stem, texts[path.stem]
        key = f"{'pattern:' if patterns else ''}{slug}|{hashlib.sha1(design.encode()).hexdigest()[:12]}"
        if key in decided:
            return decided[key], False
        near_e = [eids[j] for j in ldp.nearest(dvec[slug], ev, K_ELEMENTS)]
        cand_e = list(dict.fromkeys(near_e + sorted(packed)))
        cand_p = [pids[j] for j in ldp.nearest(dvec[slug], pv, K_PRINCIPLES)]
        etxt = "\n".join(f"- {e}: {elements[e]['title']}. {elements[e]['desc']}"
                         + (" (a course component exists for it)" if e in packed else "") for e in cand_e)
        ptxt = "\n".join(f"- {p}: {principles[p]['title']}" for p in cand_p)
        draft = DRAFT.format(design=design, elements=etxt, principles=ptxt)
        if patterns:
            draft = draft.replace("Below is a DESIGN page: one setting's course or lesson sequence.",
                                  "Below is a PATTERN page: a reusable design, general across settings.").replace(
                "Write the design's sequence", "Write the pattern's sequence").replace("DESIGN PAGE:", "PATTERN PAGE:")
        a, c1 = ldp.ask(draft, MODEL_A, 16000 if patterns else 8000)
        hay = norm(design)
        phases, dropped = [], 0
        for ph in (a or {}).get("phases") or []:
            if not isinstance(ph, dict) or not ph.get("phase"):
                continue
            q = norm(str(ph.get("quote") or ""))
            if len(q) < 10 or q not in hay:
                dropped += 1
                continue
            if ph.get("element") not in cand_e:
                ph["element"] = None
            phases.append(ph)
        props = [p for p in (a or {}).get("principles") or []
                 if isinstance(p, dict) and p.get("principle") in cand_p
                 and len(norm(str(p.get("quote") or ""))) >= 10 and norm(str(p.get("quote"))) in hay]
        conf, c2 = (None, 0.0)
        with_el = [(i, ph) for i, ph in enumerate(phases, 1) if ph.get("element")]
        if with_el or props:
            chk = CHECK if not patterns else CHECK.replace("DESIGN page's", "PATTERN page's").replace(
                "THIS design", "THIS pattern").replace("DESIGN PAGE:", "PATTERN PAGE:")
            conf, c2 = ldp.ask(chk.format(
                design=design,
                phases="\n".join(f"{i}. {ph['phase']} ({ph.get('role')}): element {ph['element']} "
                                 f"({elements[ph['element']]['title']}) | {ph.get('does')} | quote: \"{ph.get('quote')}\""
                                 for i, ph in with_el) or "(none)",
                principles="\n".join(f"- {p['principle']} ({principles[p['principle']]['title']}): \"{p['quote']}\""
                                     for p in props) or "(none)"), MODEL_B, 6000)
        ok = {v.get("n") for v in ((conf or {}).get("phases") or []) if isinstance(v, dict) and v.get("element_ok") is True}
        okp = {v.get("principle") for v in ((conf or {}).get("principles") or [])
               if isinstance(v, dict) and v.get("ok") is True}
        final = []
        for i, ph in enumerate(phases, 1):
            final.append({k: ph.get(k) for k in ("phase", "role", "does", "quote")}
                         | {"element": ph["element"] if ph.get("element") and i in ok else None,
                            "proposed_element": ph.get("element")})
        rec = {"key": key, "design": slug, "phases": final, "dropped_unquoted": dropped,
               "principles": [p["principle"] for p in props if p["principle"] in okp],
               "proposed_principles": [p["principle"] for p in props], "cost": c1 + c2,
               "complete": a is not None and (not (with_el or props) or conf is not None)}
        return rec, True

    n, cost, written, linked_el = 0, 0.0, 0, 0
    with ThreadPoolExecutor(workers) as pool:
        for rec, fresh in pool.map(one, todo):
            n += 1
            if fresh:
                cost += rec["cost"]
                if rec["complete"]:
                    out.write(json.dumps(rec) + "\n")
                    out.flush()
            if any(p.get("element") for p in rec["phases"]) and patterns:
                linked_el += 1
                if not dry and write_pattern_phases(ROOT / "patterns" / f"{rec['design']}.md", rec["phases"],
                                                    {e: elements[e]["title"] for e in elements}):
                    written += 1
            elif any(p.get("element") for p in rec["phases"]):
                linked_el += 1
                if not dry and write_sequence(ROOT / "designs" / f"{rec['design']}.md", rec["phases"],
                                              rec["principles"],
                                              {e: elements[e]["title"] for e in elements},
                                              {p: principles[p]["title"] for p in principles}):
                    written += 1
            if n % 500 == 0:
                print(f"  {n}/{len(todo)} designs, ${cost:.2f}", flush=True)
    print(json.dumps({"designs": len(todo), "with_confirmed_element": linked_el, "written": written,
                      "cost_usd": round(cost, 3)}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("designs", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--patterns", action="store_true", help="patterns without `## Phases and elements` (not designs)")
    ap.add_argument("--new", action="store_true")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--pack-catalog", help="learning-design-spec's knowledge/pack-catalog.json (read only)")
    a = ap.parse_args()
    if a.patterns:
        paths = sorted(p for p in (ROOT / "patterns").glob("*.md") if p.stem != "index")
    elif a.all:
        paths = sorted(p for p in (ROOT / "designs").glob("*.md") if p.stem != "index")
    elif a.new:
        out = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "designs"], cwd=ROOT,
                             capture_output=True, text=True).stdout.split()
        paths = [ROOT / p for p in out if p.endswith(".md") and not p.endswith("index.md")]
    else:
        paths = [ROOT / p if not Path(p).is_absolute() else Path(p) for p in a.designs]
    if a.limit:
        import random
        random.Random(20261215).shuffle(paths)
        paths = paths[:a.limit]
    if paths:
        run(paths, a.dry_run, a.workers, a.pack_catalog, a.patterns)


if __name__ == "__main__":
    main()
