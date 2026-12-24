#!/usr/bin/env python3
"""
prune_tier_b.py — Tier B of the pruning plan (scripts/sweep/README.md, "Size budget and pruning").

Candidates: claims resting on one study coded q2 or below that no principle, element, pattern, design,
strategy, theory, product or other design-side page cites (only other claims, or nothing). Two models
from different families read each one and answer whether a learning designer could act on it. Only a
claim both models would remove is removed; a split vote keeps it, as INCLUSION.md's default is to keep.

Exempt, as in Tier A (2026-11-28): claims from sources a person or the simulator asked for (manifest ids
drive*, sim*, gap*, reg-, regd-), claims an observations/ record names, and claims in a study table (eval/synthesis/).

    python3 scripts/prune_tier_b.py --candidates            # count them; free
    python3 scripts/prune_tier_b.py --judge --sample 300     # judge a random sample (a pilot)
    python3 scripts/prune_tier_b.py --judge --limit 3000     # judge the oldest not yet judged
    python3 scripts/prune_tier_b.py --report                 # what the judged ones came to
    python3 scripts/prune_tier_b.py --apply --limit 3000     # remove the agreed ones (remove_pages.py)

Agents may cast one of the two votes, recorded as claude/unspecified, with the other model reading only what
they would remove (2026-12-23); a lone "keep" is enough to keep.

Decisions go to eval/prune/tier-b.ndjson (committed), one line per claim, so nothing is paid for twice.
"""
import argparse
import collections
import concurrent.futures
import json
import os
import random
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

WIKI_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(WIKI_ROOT))
import okf_lib  # noqa: E402

OUT = WIKI_ROOT / "eval" / "prune" / "tier-b.ndjson"
MODELS = ("z-ai/glm-5.3-flash", "openai/gpt-5.6-luna")
EXEMPT_SOURCE = re.compile(r"^(drive|sim|gap|reg-|regd-)")
EVIDENCE = re.compile(r"^> \*\*Evidence\*\* · (.*)$", re.M)

PROMPT = """A learning-design wiki is deciding whether to keep a weakly supported claim. It rests on one
study of modest design strength, and no design-side page (principle, pattern, design, strategy) uses it.

Claim: {title}
{description}
Evidence: {evidence}

KEEP it if a learning designer could act on it: it reports a specific result about an instructional or
design choice, about learners that would change how something is taught, or about the accuracy of a tool a
design could rely on, even if the result is tentative.
REMOVE it if a designer could not act on it: a description of one setting with no result that transfers
(who attended, what one institution offered), a perception or satisfaction tally with no comparison, a
restatement of the study's own procedure, a sub-result too narrow to inform a choice, or a fact about one
place and year.
When in doubt, KEEP.

Reply with JSON only: {{"decision": "keep" or "remove", "reason": "<one sentence>"}}"""


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    import yaml
    try:
        return yaml.load(m.group(1), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
    except Exception:
        return {}


def candidates():
    """[(slug, title, description, evidence line, generated date)], oldest first, exemptions applied."""
    edges = json.loads((WIKI_ROOT / "reverse-index.json").read_text(encoding="utf-8"))["edges"]["claims"]
    exempt = set()
    for e in okf_lib.load_manifest():
        if EXEMPT_SOURCE.match(str(e.get("id") or "")):
            exempt.update(Path(p).stem for p in e.get("pages") or [] if str(p).startswith("claims/"))
    for y in (WIKI_ROOT / "observations").glob("*.yaml"):
        exempt.update(re.findall(r"claim:\s*([a-z0-9][a-z0-9-]*)", y.read_text(encoding="utf-8", errors="replace")))
    # A claim in a study table is evidence a principle or pattern page reaches through the table's general claim, and
    # it is often the null or contrary result (2026-12-24).
    for spec in (WIKI_ROOT / "eval" / "synthesis").glob("*.json"):
        for f in json.loads(spec.read_text(encoding="utf-8"))["findings"]:
            exempt.update([f["hub"], *(m[0] for m in f["members"])])
    out = []
    for p in (WIKI_ROOT / "claims").glob("*.md"):
        slug = p.stem
        if slug == "index" or slug in exempt or any(k != "claims" for k in edges.get(slug, {})):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        m = EVIDENCE.search(text[:8000])
        ev = m.group(1) if m else ""
        n = re.search(r"(\d+) stud", ev)
        qs = [int(q) for q in re.findall(r"`q(\d)", ev)]
        if (int(n.group(1)) if n else 0) > 1 or (max(qs) if qs else 0) > 2:
            continue
        fm = frontmatter(text)
        gen = str((fm.get("generated") or {}).get("at") or "")
        out.append((slug, str(fm.get("title") or slug), str(fm.get("description") or ""), ev, gen))
    return sorted(out, key=lambda c: (c[4], c[0]))


def judged():
    out = {}
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                d = json.loads(line)
                out[d["claim"]] = d
    return out


def verdict(rec):
    votes = [v.get("decision") for v in rec["votes"].values()]
    if None in votes:
        return "retry"
    return "remove" if all(v == "remove" for v in votes) else "keep"


def ask(model, c, key):
    from scripts.eval import openrouter_client as oc
    from scripts.eval.jsonutil import extract_json
    gen = oc.generate(model, "Reply with one JSON object.",
                      PROMPT.format(title=c[1], description=c[2] if c[2] != c[1] else "", evidence=c[3] or "none recorded"),
                      key, max_tokens=2500)
    d = extract_json(gen.raw_text) or {}
    dec = str(d.get("decision") or "").strip().lower()
    return {"decision": dec if dec in ("keep", "remove") else None, "reason": str(d.get("reason") or "")[:300],
            "cost_usd": gen.cost_usd or 0}


def judge(todo, workers):
    key = os.environ.get("OPENROUTER_API_KEY") or sys.exit("OPENROUTER_API_KEY is not set")
    OUT.parent.mkdir(parents=True, exist_ok=True)

    def one(c):
        votes = {}
        for m in MODELS:
            try:
                votes[m] = ask(m, c, key)
            except Exception as e:  # noqa: BLE001 - a failed call is a missing vote, never a decision
                votes[m] = {"decision": None, "error": f"{type(e).__name__}: {e}"[:200], "cost_usd": 0}
        return {"claim": c[0], "evidence": c[3], "votes": votes, "at": date.today().isoformat()}

    cost = 0.0
    with OUT.open("a", encoding="utf-8") as fh, concurrent.futures.ThreadPoolExecutor(workers) as ex:
        for i, rec in enumerate(ex.map(one, todo)):
            cost += sum(v.get("cost_usd") or 0 for v in rec["votes"].values())
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if i % 250 == 0:
                print(i, f"${cost:.2f}", flush=True)
    print(f"judged {len(todo)}: ${cost:.2f}")


def report(cands):
    recs = judged()
    live = {c[0] for c in cands}
    c = collections.Counter(verdict(r) for s, r in recs.items() if s in live)
    print(f"{len(cands)} candidates; judged {sum(c.values())}: {dict(c)}")
    rem = [s for s, r in recs.items() if s in live and verdict(r) == "remove"]
    for s in random.Random(1).sample(rem, min(12, len(rem))):
        print(f"  remove  {s}: {list(recs[s]['votes'].values())[0]['reason']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--candidates", action="store_true")
    g.add_argument("--judge", action="store_true")
    g.add_argument("--report", action="store_true")
    g.add_argument("--apply", action="store_true")
    ap.add_argument("--sample", type=int, default=0, help="with --judge: a random sample instead of the oldest")
    ap.add_argument("--limit", type=int, default=3000)
    ap.add_argument("--workers", type=int, default=24)
    a = ap.parse_args()
    cands = candidates()
    if a.candidates:
        print(f"{len(cands)} candidates")
        return
    if a.report:
        report(cands)
        return
    done = judged()
    if a.judge:
        todo = [c for c in cands if c[0] not in done or verdict(done[c[0]]) == "retry"]
        todo = random.Random(7).sample(todo, min(a.sample, len(todo))) if a.sample else todo[:a.limit]
        judge(todo, a.workers)
        return
    live = {c[0]: c for c in cands}
    remove = [s for s in (c[0] for c in cands) if s in done and verdict(done[s]) == "remove"][:a.limit]
    if not remove:
        print("nothing agreed for removal")
        return
    lst = WIKI_ROOT / "eval" / "runs" / "tier-b-remove.txt"
    lst.parent.mkdir(parents=True, exist_ok=True)
    lst.write_text("".join(f"claims/{s}\n" for s in remove), encoding="utf-8")
    subprocess.run([sys.executable, str(WIKI_ROOT / "scripts" / "remove_pages.py"), "--list", str(lst),
                    "--reason", "Tier B: one study coded q2 or below, cited by no design-side page, and both "
                    "models judged that a designer could not act on it", "--apply"], check=True)
    print(f"removed {len(remove)} of {len(live)} candidates")


if __name__ == "__main__":
    main()
