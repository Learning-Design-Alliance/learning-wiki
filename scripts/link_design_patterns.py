#!/usr/bin/env python3
"""link_design_patterns.py: link each design to the patterns it uses, both ways.

A design is a pattern applied to one setting (CLAUDE.md), and its `## Patterns Used` section says which
patterns and for what. On 2026-12-14 only 18 of 6,889 designs linked a pattern, which left the graph with no
route from a designer's question about a pattern to the courses that run it, or back (eval/search/graph-tasks/
REPORT.md). This links them.

For each design:
  1. Candidates: the patterns nearest it by embedding (qwen3-embedding-8b on the design's title and first
     2,000 characters against each pattern's title and description), plus any pattern whose mining run
     listed this design as a member. Needs only requests and PyYAML; numpy is used when installed.
  2. Model A reads the design page and names the candidates it USES (it runs that pattern's phases, adapted
     to its setting, not merely shares a topic), each with what the design uses it for.
  3. Model B, a different model, is shown each proposal and confirms or rejects it. Only a link both models
     agree on is written.

A confirmed link is written to the design's `## Patterns Used` (created if missing, before `## Sequence`,
`## Related Designs`, `## Examples` or `## Key Sources`) as `- [Pattern](../patterns/<id>.md): <what for>`,
and the design is listed under the pattern's `## Examples`, at most EXAMPLES_PER_PATTERN per pattern (the
reverse index holds the rest). Hypothesis principles are not patterns and are never offered.

Every decision is kept in eval/design-patterns/decisions.ndjson (committed) keyed by design and candidate
set, so a batch pays only for designs it has not judged.

    python3 scripts/link_design_patterns.py --all [--limit N] [--dry-run]
    python3 scripts/link_design_patterns.py --new           # untracked designs (run_scrape_batch)
    python3 scripts/link_design_patterns.py designs/<slug>.md ...
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

DECISIONS = ROOT / "eval" / "design-patterns" / "decisions.ndjson"
MINED = ROOT / "eval" / "mine-patterns" / "joined.json"
MODEL_A = "z-ai/glm-5.3-flash"
MODEL_B = "openai/gpt-5.6-luna"
MODEL_C = "google/gemini-3.6-flash"   # --rejudge: settles a link A proposes and B still rejects
REJUDGE = ROOT / "eval" / "design-patterns" / "rejudge.ndjson"
EMBED_MODEL = "qwen/qwen3-embedding-8b"
K = 6
EXAMPLES_PER_PATTERN = 30

PROPOSE = """A learning-design wiki keeps PATTERNS (reusable instructional designs, general across subjects) and
DESIGNS (one setting's course or lesson sequence). A design USES a pattern when its sequence runs that pattern's
phases, adapted to its setting. Sharing a topic, a goal or one ingredient is not using it.

DESIGN:
{design}

CANDIDATE PATTERNS:
{patterns}

Which candidate patterns does this design use? Usually none or one; rarely more than two.
Reply with JSON only: {{"uses": [{{"pattern": "<id>", "for": "<one clause: what the design uses it for, in its setting>"}}]}}"""

CONFIRM = """A learning-design wiki links a DESIGN (one setting's course or lesson sequence) to the PATTERNS it uses. A
design uses a pattern only when its sequence runs that pattern's phases, adapted to its setting; sharing a topic,
goal or one ingredient is not enough. Another reviewer proposed the links below. Judge each independently.

DESIGN:
{design}

PROPOSED:
{proposed}

Reply with JSON only: {{"verdicts": [{{"pattern": "<id>", "uses": true | false}}]}}"""


def _post(path, payload, timeout):
    import requests
    import time
    key = os.environ["OPENROUTER_API_KEY"]
    for attempt in range(4):
        try:
            r = requests.post(f"https://openrouter.ai/api/v1/{path}", headers={"Authorization": f"Bearer {key}"},
                              json=payload, timeout=timeout)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass
        time.sleep(3 * (attempt + 1))
    return None


def ask(prompt, model, max_tokens=4000):
    """One JSON reply at temperature 0; a reply that does not parse is asked once more, then None."""
    cost = 0.0
    for _ in range(2):
        d = _post("chat/completions", {"model": model, "temperature": 0, "max_tokens": max_tokens,
                                       "messages": [{"role": "user", "content": prompt}]}, 60 + max_tokens // 50)
        if not d:
            continue
        cost += float((d.get("usage") or {}).get("cost") or 0)
        m = re.search(r"\{.*\}", d["choices"][0]["message"].get("content") or "", re.S)
        try:
            return json.loads(m.group(0)), cost
        except Exception:
            continue
    return None, cost


def embed(texts, batch=32):
    """Unit vectors (lists) from the embedding endpoint, in order, in parallel batches."""
    chunks = [texts[i:i + batch] for i in range(0, len(texts), batch)]

    def one(chunk):
        d = _post("embeddings", {"model": EMBED_MODEL, "input": chunk}, 180)
        if not d or len(d.get("data") or []) != len(chunk):
            raise RuntimeError("embedding request failed")
        out = []
        for e in sorted(d["data"], key=lambda e: e["index"]):
            v = e["embedding"]
            n = sum(x * x for x in v) ** 0.5 or 1.0
            out.append([x / n for x in v])
        return out
    with ThreadPoolExecutor(6) as pool:
        return [v for part in pool.map(one, chunks) for v in part]


def nearest(vec, mat, k):
    """Indices of the k rows of mat nearest vec (numpy when it is installed, plain Python otherwise)."""
    try:
        import numpy as np
        sims = np.asarray(mat, dtype=np.float32) @ np.asarray(vec, dtype=np.float32)
        return [int(j) for j in np.argsort(-sims)[:k]]
    except ImportError:
        sims = [sum(a * b for a, b in zip(vec, row)) for row in mat]
        return sorted(range(len(mat)), key=lambda j: -sims[j])[:k]


def page_text(path: Path, n=3500) -> str:
    t = path.read_text(encoding="utf-8", errors="replace")
    t = t.split("\n---", 1)[-1]
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = t.split("## Key Sources")[0]
    return t.strip()[:n]


def pattern_records():
    import yaml
    out = []
    for f in sorted((ROOT / "patterns").glob("*.md")):
        if f.stem == "index":
            continue
        t = f.read_text(encoding="utf-8")
        fm = yaml.load(t.split("\n---", 1)[0][3:], Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
        body = t.split("\n---", 1)[-1]
        ph = re.search(r"## Phases and elements\n(.*?)(?=\n## )", body, re.S)
        phases = re.sub(r"<!--.*?-->|\]\([^)]*\)|\[", "", ph.group(1), flags=re.S).strip() if ph else ""
        out.append({"id": f.stem, "title": str(fm.get("title") or f.stem),
                    "desc": str(fm.get("description") or "")[:400], "phases": phases[:500]})
    return out


def load_decisions() -> dict:
    d = {}
    if DECISIONS.exists():
        for line in DECISIONS.open():
            r = json.loads(line)
            d[r["key"]] = r
    return d


def members_hint() -> dict:
    import okf_lib
    hint = defaultdict(set)
    if MINED.exists():
        data = json.loads(MINED.read_text())
        for g in data["patterns"]:
            pid = g["existing"]["pattern"] if g.get("existing") else \
                okf_lib.slugify(re.sub(r"[–—]", "-", re.sub(r"\(.*?\)", "", g["title"])).split(":")[0])
            for d in g["designs"]:
                hint[d.split("/", 1)[1]].add(pid)
    return hint


def add_patterns_used(path: Path, bullets: list, heading: str = "## Patterns Used",
                      before=("## Sequence", "## Related Designs", "## Examples", "## Key Sources")) -> bool:
    text = path.read_text(encoding="utf-8")
    have = set(re.findall(r"\]\(\.\./patterns/([^)#\s]+)\.md", text.split(heading, 1)[1].split("\n## ")[0])) \
        if heading in text else set()
    new = [(pid, b) for pid, b in bullets if pid not in have]
    if not new:
        return False
    lines = text.split("\n")
    if heading in text:
        i = lines.index(heading) + 1
        while i < len(lines) and lines[i].startswith("- "):
            i += 1
        lines[i:i] = [b for _, b in new]
    else:
        at = None
        for head in before:
            if head in lines:
                at = lines.index(head)
                break
        block = [heading] + [b for _, b in new] + [""]
        if at is None:
            lines += [""] + block
        else:
            lines[at:at] = block
    path.write_text("\n".join(lines))
    return True


def add_examples(pid: str, designs: list):
    path = ROOT / "patterns" / f"{pid}.md"
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    placeholder = "- Designs that use this pattern are listed here as they are linked."
    if "## Examples" not in lines:
        at = lines.index("## Key Sources") if "## Key Sources" in lines else len(lines)
        lines[at:at] = ["## Examples", ""]
    i = lines.index("## Examples") + 1
    if placeholder in lines:
        lines.remove(placeholder)
    j = i
    while j < len(lines) and not lines[j].startswith("## ") and not lines[j].startswith("<!--"):
        j += 1
    sec = "\n".join(lines[i:j])
    have = set(re.findall(r"\]\(\.\./designs/([^)#\s]+)\.md", sec))
    n_have = len(have)
    add = []
    for slug, title in designs:
        if slug in have or n_have + len(add) >= EXAMPLES_PER_PATTERN:
            continue
        add.append(f"- [{title}](../designs/{slug}.md)")
    if not add:
        path.write_text("\n".join(lines))
        return
    k = j
    while k > i and not lines[k - 1].strip():
        k -= 1
    lines[k:k] = add
    path.write_text("\n".join(lines))


def run(paths: list, dry: bool, workers: int):
    pats = pattern_records()
    pids = [p["id"] for p in pats]
    pv = embed([f"{p['title']}. {p['desc']}" for p in pats])
    titles = {}
    for p in paths:
        m = re.search(r'^title:\s*"?(.+?)"?\s*$', p.read_text(encoding="utf-8").split("\n---", 1)[0], re.M)
        titles[p.stem] = m.group(1) if m else p.stem
    print(f"embedding {len(paths)} designs", flush=True)
    dvecs = dict(zip([p.stem for p in paths], embed([f"{titles[p.stem]}. {page_text(p, 2000)}" for p in paths])))
    hint = members_hint()
    pdesc = {p["id"]: p for p in pats}
    decided = load_decisions()
    DECISIONS.parent.mkdir(parents=True, exist_ok=True)
    out = DECISIONS.open("a")

    def one(path: Path):
        slug = path.stem
        cand = [pids[j] for j in nearest(dvecs[slug], pv, K)]
        cand += [h for h in sorted(hint.get(slug, ())) if h in pdesc and h not in cand]
        key = f"{slug}|{','.join(sorted(cand))}"
        if key in decided:
            return decided[key], False
        design = page_text(path)
        ptxt = "\n".join(f"- {c}: {pdesc[c]['title']}. {pdesc[c]['desc']}"
                         + (f" Phases: {pdesc[c]['phases']}" if pdesc[c]["phases"] else "") for c in cand)
        a, c1 = ask(PROPOSE.format(design=design, patterns=ptxt), model=MODEL_A)
        prop = [u for u in ((a or {}).get("uses") or []) if isinstance(u, dict) and u.get("pattern") in cand]
        conf, c2 = ({}, 0.0)
        if prop:
            conf, c2 = ask(CONFIRM.format(design=design, proposed="\n".join(
                f"- {u['pattern']}: {pdesc[u['pattern']]['title']}. {pdesc[u['pattern']]['desc']}"
                + (f" Phases: {pdesc[u['pattern']]['phases']}" if pdesc[u['pattern']]['phases'] else "")
                + f" (proposed use: {u.get('for')})" for u in prop)), model=MODEL_B)
        yes = {v.get("pattern") for v in ((conf or {}).get("verdicts") or []) if isinstance(v, dict) and v.get("uses") is True}
        rec = {"key": key, "design": slug, "candidates": cand, "proposed": prop,
               "confirmed": [u for u in prop if u["pattern"] in yes], "cost": c1 + c2,
               "complete": a is not None and (not prop or conf is not None)}
        return rec, True

    links = defaultdict(list)
    n, cost = 0, 0.0
    with ThreadPoolExecutor(workers) as pool:
        for rec, fresh in pool.map(one, paths):
            n += 1
            if fresh and rec["complete"]:
                out.write(json.dumps(rec) + "\n")
                out.flush()
            cost += rec["cost"] if fresh else 0
            for u in rec["confirmed"]:
                links[rec["design"]].append(u)
            if n % 500 == 0:
                print(f"  {n}/{len(paths)} designs, ${cost:.2f}", flush=True)
    by_pattern = defaultdict(list)
    changed = 0
    for slug, uses in links.items():
        path = ROOT / "designs" / f"{slug}.md"
        bullets = [(u["pattern"], f"- [{pdesc[u['pattern']]['title']}](../patterns/{u['pattern']}.md): "
                                  f"{str(u.get('for') or 'uses this pattern').strip().rstrip('.')}") for u in uses]
        if not dry and add_patterns_used(path, bullets):
            changed += 1
        for u in uses:
            by_pattern[u["pattern"]].append((slug, titles.get(slug, slug)))
    if not dry:
        for pid, ds in by_pattern.items():
            add_examples(pid, sorted(ds))
    print(json.dumps({"designs": len(paths), "linked_designs": len(links), "links": sum(map(len, links.values())),
                      "patterns_linked": len(by_pattern), "designs_changed": changed, "cost_usd": round(cost, 3)}))


STRATEGY_DECISIONS = ROOT / "eval" / "strategy-patterns" / "decisions.ndjson"

PROPOSE_S = """A learning-design wiki keeps PATTERNS (reusable instructional designs, general across subjects, each a sequence of
phases) and STRATEGIES (concrete teaching activity recipes). A strategy CARRIES OUT a pattern when it is a recipe for
running that whole pattern, or for one of its phases. Sharing a topic or a goal is not carrying it out.

STRATEGY:
{strategy}

CANDIDATE PATTERNS:
{patterns}

Which candidate patterns does this strategy carry out? Usually none or one.
Reply with JSON only: {{"carries_out": [{{"pattern": "<id>", "as": "<'the whole pattern' or the phase's name>"}}]}}"""

CONFIRM_S = """A learning-design wiki links a STRATEGY (a concrete teaching activity recipe) to the PATTERNS it carries out: the
whole pattern, or one of its phases. Sharing a topic or a goal is not enough. Another reviewer proposed the links
below. Judge each independently.

STRATEGY:
{strategy}

PROPOSED:
{proposed}

Reply with JSON only: {{"verdicts": [{{"pattern": "<id>", "ok": true | false}}]}}"""


def run_strategies(paths: list, dry: bool, workers: int):
    """Link strategies to the patterns they carry out (2026-12-15), where two models agree. Written to the
    strategy's `## Related Patterns` only: the pattern side is the reverse index, since a pattern's
    `## Examples` lists designs."""
    pats = pattern_records()
    pids = [p["id"] for p in pats]
    pdesc = {p["id"]: p for p in pats}
    pv = embed([f"{p['title']}. {p['desc']}" for p in pats])
    print(f"embedding {len(paths)} strategies", flush=True)
    svecs = dict(zip([p.stem for p in paths], embed([page_text(p, 2000) for p in paths])))
    decided = {}
    if STRATEGY_DECISIONS.exists():
        for line in STRATEGY_DECISIONS.open():
            r = json.loads(line)
            decided[r["key"]] = r
    STRATEGY_DECISIONS.parent.mkdir(parents=True, exist_ok=True)
    out = STRATEGY_DECISIONS.open("a")

    def one(path: Path):
        slug = path.stem
        cand = [pids[j] for j in nearest(svecs[slug], pv, K)]
        key = f"{slug}|{','.join(sorted(cand))}"
        if key in decided:
            return decided[key], False
        text = page_text(path)
        ptxt = "\n".join(f"- {c}: {pdesc[c]['title']}. {pdesc[c]['desc']}"
                         + (f" Phases: {pdesc[c]['phases']}" if pdesc[c]["phases"] else "") for c in cand)
        a, c1 = ask(PROPOSE_S.format(strategy=text, patterns=ptxt), model=MODEL_A)
        prop = [u for u in ((a or {}).get("carries_out") or []) if isinstance(u, dict) and u.get("pattern") in cand]
        conf, c2 = ({}, 0.0)
        if prop:
            conf, c2 = ask(CONFIRM_S.format(strategy=text, proposed="\n".join(
                f"- {u['pattern']}: {pdesc[u['pattern']]['title']}. {pdesc[u['pattern']]['desc']}"
                + (f" Phases: {pdesc[u['pattern']]['phases']}" if pdesc[u['pattern']]['phases'] else "")
                + f" (proposed: carries out {u.get('as')})" for u in prop)), model=MODEL_B)
        yes = {v.get("pattern") for v in ((conf or {}).get("verdicts") or []) if isinstance(v, dict) and v.get("ok") is True}
        return {"key": key, "strategy": slug, "candidates": cand, "proposed": prop,
                "confirmed": [u for u in prop if u["pattern"] in yes], "cost": c1 + c2,
                "complete": a is not None and (not prop or conf is not None)}, True

    n, cost, linked, changed = 0, 0.0, 0, 0
    with ThreadPoolExecutor(workers) as pool:
        for rec, fresh in pool.map(one, paths):
            n += 1
            if fresh and rec["complete"]:
                out.write(json.dumps(rec) + "\n")
                out.flush()
            cost += rec["cost"] if fresh else 0
            if rec["confirmed"]:
                linked += 1
                roles = defaultdict(list)
                for u in rec["confirmed"]:
                    r_ = str(u.get("as") or "the whole pattern").strip().rstrip(".")
                    if r_ not in roles[u["pattern"]]:
                        roles[u["pattern"]].append(r_)
                bullets = [(pid, f"- [{pdesc[pid]['title']}](../patterns/{pid}.md): carries out {', '.join(rs)}")
                           for pid, rs in roles.items()]
                if not dry and add_patterns_used(ROOT / "strategies" / f"{rec['strategy']}.md", bullets,
                                                 heading="## Related Patterns",
                                                 before=("## Related Strategies", "## Examples", "## Key Sources")):
                    changed += 1
            if n % 1000 == 0:
                print(f"  {n}/{len(paths)} strategies, ${cost:.2f}", flush=True)
    print(json.dumps({"strategies": len(paths), "linked": linked, "changed": changed, "cost_usd": round(cost, 3)}))


def rejudge(dry: bool, workers: int):
    """Links model A proposed and model B rejected in the first --all run (2026-12-15), when B was shown each
    pattern's title and description but not its phases. B is asked again with the phases; where it still
    rejects, a third model settles, so a link is written when two of the three agree."""
    pats = {p["id"]: p for p in pattern_records()}
    rows = [json.loads(l) for l in DECISIONS.open()] if DECISIONS.exists() else []
    seen = {}
    for r in rows:
        conf = {u["pattern"] for u in r["confirmed"]}
        for u in r["proposed"]:
            if u["pattern"] not in conf and u["pattern"] in pats:
                seen[(r["design"], u["pattern"])] = u
    done = {}
    if REJUDGE.exists():
        for line in REJUDGE.open():
            x = json.loads(line)
            done[(x["design"], x["pattern"])] = x
    todo = [(d, pid, u) for (d, pid), u in seen.items() if (d, pid) not in done
            and (ROOT / "designs" / f"{d}.md").exists()]
    print(f"{len(seen)} rejected proposals, {len(todo)} to re-judge", flush=True)
    out = REJUDGE.open("a")

    def one(job):
        d, pid, u = job
        design = page_text(ROOT / "designs" / f"{d}.md")
        p = pats[pid]
        prop = (f"- {pid}: {p['title']}. {p['desc']}" + (f" Phases: {p['phases']}" if p["phases"] else "")
                + f" (proposed use: {u.get('for')})")
        cost, verdicts = 0.0, {}
        for m in (MODEL_B, MODEL_C):
            v, c = ask(CONFIRM.format(design=design, proposed=prop), model=m)
            cost += c
            got = [x.get("uses") for x in ((v or {}).get("verdicts") or []) if isinstance(x, dict)]
            verdicts[m] = got[0] if got else None
            if m == MODEL_B and verdicts[m] is True:
                break
        # A link the third model alone settled is not written: on 2026-12-15 an audit found 14 of 19 such links
        # right against 63 of 70 first-pass ones, and the maintainer had them pruned. C's verdict stays recorded.
        ok = verdicts.get(MODEL_B) is True
        return {"design": d, "pattern": pid, "for": u.get("for"), "verdicts": verdicts, "linked": ok,
                "cost": cost, "complete": all(v is not None for v in verdicts.values())}

    n, cost, links = 0, 0.0, []
    with ThreadPoolExecutor(workers) as pool:
        for rec in pool.map(one, todo):
            n += 1
            cost += rec["cost"]
            if rec["complete"]:
                out.write(json.dumps(rec) + "\n")
                out.flush()
                done[(rec["design"], rec["pattern"])] = rec
            if n % 500 == 0:
                print(f"  {n}/{len(todo)}, ${cost:.2f}", flush=True)
    links = [x for x in done.values() if x["linked"]]
    by_design, by_pattern = {}, {}
    for x in links:
        by_design.setdefault(x["design"], []).append(x)
    changed = 0
    if not dry:
        for d, xs in by_design.items():
            path = ROOT / "designs" / f"{d}.md"
            bullets = [(x["pattern"], f"- [{pats[x['pattern']]['title']}](../patterns/{x['pattern']}.md): "
                                      f"{str(x.get('for') or 'uses this pattern').strip().rstrip('.')}") for x in xs]
            if add_patterns_used(path, bullets):
                changed += 1
            t = re.search(r'^title:\s*"?(.+?)"?\s*$', path.read_text(encoding="utf-8").split("\n---", 1)[0], re.M)
            for x in xs:
                by_pattern.setdefault(x["pattern"], []).append((d, t.group(1) if t else d))
        for pid, ds in by_pattern.items():
            add_examples(pid, sorted(ds))
    print(json.dumps({"rejudged": len(done), "linked": len(links), "designs_changed": changed,
                      "by_B_now": sum(1 for x in links if x["verdicts"].get(MODEL_B) is True),
                      "by_C": sum(1 for x in links if x["verdicts"].get(MODEL_B) is False), "cost_usd": round(cost, 3)}))


def prune_settled(dry: bool):
    """Remove the links the third model alone settled in the 2026-12-15 re-judge (maintainer, 2026-12-15), from
    the design's `## Patterns Used` and the pattern's `## Examples`, and mark each record `pruned`."""
    rows = [json.loads(l) for l in REJUDGE.open()]
    gone = [x for x in rows if x.get("linked") and x["verdicts"].get(MODEL_B) is False]
    n_d = n_p = 0
    for x in gone:
        d, pid = x["design"], x["pattern"]
        dp, pp = ROOT / "designs" / f"{d}.md", ROOT / "patterns" / f"{pid}.md"
        if dp.exists():
            t = dp.read_text(encoding="utf-8")
            lines = t.split("\n")
            if "## Patterns Used" in lines:
                i = lines.index("## Patterns Used") + 1
                j = i
                while j < len(lines) and not lines[j].startswith("## "):
                    j += 1
                keep = [l for l in lines[i:j] if f"](../patterns/{pid}.md)" not in l]
                if len(keep) != j - i:
                    n_d += 1
                    if not any(l.startswith("- ") for l in keep):  # the section held only this link
                        lines[i - 1:j] = []
                    else:
                        lines[i:j] = keep
                    if not dry:
                        dp.write_text("\n".join(lines))
        if pp.exists():
            t = pp.read_text(encoding="utf-8")
            new = "\n".join(l for l in t.split("\n") if not (l.startswith("- [") and f"](../designs/{d}.md)" in l))
            if new != t:
                n_p += 1
                if not dry:
                    pp.write_text(new)
    if not dry:
        for x in rows:
            if x in gone:
                x["linked"], x["pruned"] = False, "2026-12-15: settled by the third model alone"
        REJUDGE.write_text("".join(json.dumps(x) + "\n" for x in rows))
    print(json.dumps({"settled_links": len(gone), "design_bullets_removed": n_d, "pattern_examples_removed": n_p}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("designs", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--new", action="store_true", help="untracked design pages")
    ap.add_argument("--strategies", action="store_true", help="link strategies (all, or --new ones) to the patterns they carry out")
    ap.add_argument("--prune-settled", action="store_true", help="remove links the third model alone settled")
    ap.add_argument("--rejudge", action="store_true", help="re-ask B, with pattern phases, on links it rejected; a third model settles")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--workers", type=int, default=16)
    a = ap.parse_args()
    if a.prune_settled:
        prune_settled(a.dry_run)
        return
    if a.rejudge:
        rejudge(a.dry_run, a.workers)
        return
    if a.strategies:
        if a.new:
            out = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "strategies"], cwd=ROOT,
                                 capture_output=True, text=True).stdout.split()
            spaths = [ROOT / p for p in out if p.endswith(".md") and not p.endswith("index.md")]
        else:
            spaths = sorted(p for p in (ROOT / "strategies").glob("*.md") if p.stem != "index")
        if a.limit:
            spaths = spaths[:a.limit]
        if spaths:
            run_strategies(spaths, a.dry_run, a.workers)
        return
    if a.all:
        paths = sorted(p for p in (ROOT / "designs").glob("*.md") if p.stem != "index")
    elif a.new:
        out = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "designs"], cwd=ROOT,
                             capture_output=True, text=True).stdout.split()
        paths = [ROOT / p for p in out if p.endswith(".md") and not p.endswith("index.md")]
    else:
        paths = [ROOT / p if not Path(p).is_absolute() else Path(p) for p in a.designs]
    if a.limit:
        paths = paths[:a.limit]
    if not paths:
        print("no designs")
        return
    run(paths, a.dry_run, a.workers)


if __name__ == "__main__":
    main()
