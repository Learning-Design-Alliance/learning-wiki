#!/usr/bin/env python3
"""write_mined_patterns.py: write the patterns mine_patterns.py found as wiki pages.

mine_patterns.py --mine drafts candidate patterns from the wiki's designs and strategies, and --join has two
models join the duplicates, fold the ones an existing pattern already states, and map drafted element gaps
to existing elements (eval/runs/mine-patterns/joined.json, ignored). This script writes one page for each
joined group that is new and meets the promotion rule settle_candidates.py applies (two independent
sources, or one synthesis at q3 or above). The maintainer approved writing them on 2026-12-14, after
reading the candidate list.

A page is written in the conditional-model format of principle-pattern-authoring.md, which
check_design_page.py checks:

  1. The claims it may cite are fixed before any model sees them: the claims its designs cite, and the
     claims nearest the pattern by page embedding, ranked by similarity. Each is shown with its title,
     its `> **Evidence** ·` line, the strongest marker its recorded evidence allows
     (link_pages.strength_cap) and the first lines of its evidence entries. A model never sees a claim
     it could cite from memory.
  2. A writer model drafts the body. Its phases are the drafted phases, in order, each with the element
     the draft named, so the page stays a sequence of elements that learning-design-spec resolves to
     packs. Phases name wiki elements only, never a Lazuli pack (maintainer, 2026-12-14).
  3. Mechanical checks: every link resolves on disk and every claim link is one it was offered; every
     marker is capped; check_design_page.py passes.
  4. A second, different model reads the page against the same claim text and lists any statement the
     claims do not support. The writer revises once; a page the reviewer still faults is not written
     and is reported.

Two sections are written by code, not by a model: `## Phases and elements` (one line per phase:
name, role, element link, or the element the wiki lacks) and `## Key Sources` (the citation lines of
the claims the body cites, copied from their pages, never generated). Claims offered and not cited
in the body go under `## Further evidence, not yet read against this model` with the direction the
writer gave and the capped strength.

Designs are linked to the new pages by scripts/link_design_patterns.py, which also writes the pages'
`## Examples`; this script writes no design page.

    python3 scripts/write_mined_patterns.py --plan            # which groups become pages, and their slugs
    python3 scripts/write_mined_patterns.py --write [--only <slug> ...] [--limit N]
"""
import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import okf_lib  # noqa: E402
import link_pages as lp  # noqa: E402
import mine_patterns as mp  # noqa: E402

OUT = ROOT / "eval" / "runs" / "mine-patterns"
WRITER = "anthropic/claude-sonnet-5.5"
REVIEWER = "openai/gpt-5.6-luna"
TODAY = date.today().isoformat()
N_CLAIMS = 30
# how much of each claim's evidence the writer and the reviewer see; --retry-held shows more, since a held
# page is most often one the reviewer faulted for details beyond the excerpt
GIST_ENTRIES, GIST_CHARS = 2, 450

# Out of scope on reading the candidate list (2026-12-14): not instruction.
EXCLUDE = {"Cognitive-Behavioral Restructuring Program": "a therapy programme, not an instructional design"}

LINK = re.compile(r"\]\((?:\.\./)?(?:([a-z-]+)/)?([^)#\s]+)\.md(?:#[^)]*)?\)")
MARK = re.compile(r"(\]\(\.\./claims/([^)#\s]+)\.md(?:#[^)]*)?\))\s*\[([+~-])([SMW])\]")
TEMPLATE_SECTIONS = ["Description and scope", "Inputs: establish the design brief", "Sequence and conditional policy",
                     "Choosing configurations from evidence", "Fitting the design to a situation",
                     "Elements and limits", "Related Patterns"]


def exemplar() -> str:
    t = (ROOT / "patterns" / "think-pair-share.md").read_text(encoding="utf-8")
    a = t.index("## Description and scope")
    b = t.index("## The evidence by question")
    c = t.index("## Elements and limits")
    d = t.index("## Claims", c)
    return t[a:b] + t[c:d]


def fm_of(path: Path) -> dict:
    import yaml
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    try:
        return yaml.safe_load(text.split("\n---", 1)[0][3:]) or {}
    except Exception:
        return {}


def claim_info(slug: str) -> dict | None:
    p = ROOT / "claims" / f"{slug}.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8", errors="replace")
    rec = lp.record(f"claims/{slug}", p)
    body = text.split("\n---", 1)[-1]
    ev = body.split("## Evidence", 1)[-1] if "## Evidence" in body else ""
    entries = re.split(r"\n### ", ev)[1:1 + GIST_ENTRIES]
    gist = []
    for e in entries:
        paras = [x.strip() for x in e.split("\n\n")[1:] if x.strip() and not x.strip().startswith("`")
                 and not x.strip().startswith("<!--")]
        head = e.split("\n", 1)[0]
        cite = next((x for x in e.split("\n\n")[1:] if x.strip()), "")[:200]
        gist.append(f"{head}: {cite} | {' '.join(paras[1:4])[:GIST_CHARS]}")
    return {"slug": slug, "title": rec["title"], "evidence": rec["evidence"],
            "cap": lp.strength_cap(rec["evidence"]), "gist": gist, "sources": fm_of(p).get("sources") or []}


def existing_ids(kind: str) -> set:
    out = set()
    for f in (ROOT / kind).glob("*.md"):
        if f.stem == "index":
            continue
        out.add(f.stem)
        fm = fm_of(f)
        out |= {str(a) for a in (fm.get("aliases") or [])}
    return out


def slug_for(title: str) -> str:
    # an en or em dash joins words ("Predict–Observe–Explain"): make it a hyphen before slugify drops it
    return okf_lib.slugify(re.sub(r"[–—]", "-", re.sub(r"\(.*?\)", "", title)).split(":")[0])


def plan(groups: list) -> list:
    taken = existing_ids("patterns")
    out, seen = [], set()
    for g in groups:
        if g.get("existing") or not g["evidence"]["promote"]:
            continue
        reason = EXCLUDE.get(g["title"])
        slug = slug_for(g["title"])
        if not reason and slug in taken:
            reason = f"patterns/{slug} already exists"
        if not reason and slug in seen:
            reason = "slug taken by another group in this run"
        seen.add(slug)
        out.append({"slug": slug, "group": g, "skip": reason})
    return out


WRITE_PROMPT = """You are writing one PATTERN page for a learning-design wiki that course designers and course-building
agents read. A pattern is a reusable, research-based instructional design, general across subjects and settings.
Pages follow a conditional-model format. Here is an exemplar page body for a different pattern; match its
structure, tone, honesty about evidence, and level of concreteness:

<exemplar>
{exemplar}
</exemplar>

Write the page for this pattern:

TITLE: {title}
DESCRIPTION: {description}
GRAIN: {grain}
PHASES (keep these phases, in this order, in the Sequence; link each phase's element where one is given):
{phases}

Designs in the wiki that use it (one setting each; mention at most two, as illustrations):
{designs}

CLAIMS you may cite. Each shows its slug, title, its evidence line, CAP (the strongest marker it allows),
and the first lines of its evidence entries. These are the only claims you may link, and you may say about a
claim only what its text below says: no numbers, settings, populations, durations or effects not shown.
{claims}

Other pages you may link (and no others):
ELEMENTS: {elements}
PRINCIPLES: {principles}
PATTERNS: {patterns}

Rules:
- Write exactly these sections, in this order, as `## ` headings: Description and scope; Inputs: establish the
  design brief; Sequence and conditional policy; Choosing configurations from evidence; Fitting the design to a
  situation; Elements and limits; Related Patterns.
- Link a claim as `[words](../claims/<slug>.md) [<d><s>]`, where <d> is + (supports this pattern's use as
  described), ~ (depends on conditions, or mixed) or - (against, or a limit), and <s> is S, M or W, never
  stronger than the claim's CAP. A claim cited for a constraint or a failure takes - or ~, never +.
- Link elements, principles and patterns as `[Title](../elements/<id>.md)`, `../principles/`, `../patterns/`.
- Say plainly where no offered claim tests the whole pattern or a phase, always as "no claim in this wiki
  tests ...", never "remains to be tested" or "has not been studied". Label every untested branch or dose as an
  untested proposal.
- Describe each claim only by what its own text says. Do not generalise across claims ("all of this is
  self-report", "each study had a control group") unless every claim's text shows it. Do not say what a cited
  study did not mention, and do not carry a finding to a population or setting without saying it was not
  studied there.
- Sequence and conditional policy: numbered steps, one per phase, each naming its element; give the dose and
  how support changes from early to late sessions; then a table | Observation | Discriminating probe |
  Proposed action, with its uncertainty |.
- Fitting the design to a situation: first a sentence naming the three facts to ask for when a brief omits
  them; then a table | If the brief says… | Then change… | Basis | with 6 to 10 rows across learner expertise,
  age or stage, kind of goal, setting and mode, time, group size, stakes. Basis is a claim link with its marker,
  or the words `untested proposal`. Write situations with these tags where they fit: `novice`, `advanced`,
  `online-self-paced`, `online-instructor-led`, `classroom`, `workplace`, `concept`, `procedure`, `skill`.
- Related Patterns: 0 to 4 bullets from PATTERNS, each saying how it differs.
- No DOIs, no reference list, no frontmatter, no H1; do not say the page was mined or generated.

After the page, list every offered claim you did NOT cite that bears on this pattern, with its direction.
Reply in exactly this form:
<page>
...markdown...
</page>
<further>[{{"claim": "<slug>", "d": "+|~|-"}}]</further>"""

REVISE_PROMPT = """Your page has problems. Fix every one and return the whole page again in the same form
(<page>...</page><further>...</further>), with the same rules as before. Problems:
{problems}"""

REVIEW_PROMPT = """You check a learning-design wiki page for statements its cited claims do not support. Below are the
claims the page was allowed to cite (title, evidence line, first lines of evidence) and the page.

CLAIMS:
{claims}

PAGE:
{page}

List only real problems:
- a claim link whose surrounding sentence says something about the claim (a number, population, setting,
  duration, effect, comparison, study design) not in that claim's text above;
- a claim linked with + where its text shows it is against or only a limit, or with - where it supports;
- a statement that research or evidence is absent without saying the absence is in this wiki.
Wording, style, the page's own untested proposals and general design advice are not problems.
Reply with JSON only: {{"problems": ["<quote the sentence> — <what is wrong>"]}}"""


def claims_block(infos: list) -> str:
    rows = []
    for c in infos:
        rows.append(f"- {c['slug']} | {c['title']} | evidence: {c['evidence'] or 'none recorded'} | CAP {c['cap']}\n"
                    + "\n".join(f"    {g}" for g in c["gist"]))
    return "\n".join(rows)


def call(prompt_msgs, model, max_tokens):
    import requests
    import time
    key = os.environ["OPENROUTER_API_KEY"]
    for attempt in range(3):
        try:
            r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                              headers={"Authorization": f"Bearer {key}"},
                              json={"model": model, "temperature": 0, "max_tokens": max_tokens,
                                    "messages": prompt_msgs}, timeout=600)
            if r.status_code == 200:
                d = r.json()
                return d["choices"][0]["message"].get("content") or "", float((d.get("usage") or {}).get("cost") or 0)
        except Exception:
            pass
        time.sleep(5 * (attempt + 1))
    return "", 0.0


def split_reply(txt: str):
    m = re.search(r"<page>\s*(.*?)\s*</page>", txt or "", re.S)
    f = re.search(r"<further>\s*(\[.*?\])\s*</further>", txt or "", re.S)
    further = []
    if f:
        try:
            further = [x for x in json.loads(f.group(1)) if isinstance(x, dict)]
        except Exception:
            further = []
    return (m.group(1).strip() if m else None), further


def mechanical(body: str, offered: dict, allowed: dict) -> tuple:
    """Cap markers, and list links that do not resolve or were not offered."""
    probs = []

    def capm(m):
        slug, d, s = m.group(2), m.group(3), m.group(4)
        c = offered.get(slug, {}).get("cap", "W")
        if "WMS".index(s) > "WMS".index(c):
            s = c
        return f"{m.group(1)} [{d}{s}]"
    body = MARK.sub(capm, body)
    for m in re.finditer(r"\]\(([^)\s]+)\)", body):
        target = m.group(1).split("#")[0]
        if target.startswith("http") or not target.endswith(".md"):
            continue
        parts = target.split("/")
        if len(parts) == 1 and parts[0][:-3] in allowed.get("patterns", set()):
            kind, slug = "patterns", parts[0][:-3]
        elif len(parts) != 3 or parts[0] != "..":
            probs.append(f"link {target}: use ../<folder>/<id>.md")
            continue
        else:
            kind, slug = parts[1], parts[2][:-3]
        if kind == "claims" and slug not in offered:
            probs.append(f"claim {slug} was not in the offered list; remove the link")
        elif kind != "claims" and slug not in allowed.get(kind, set()):
            probs.append(f"{kind}/{slug} is not in the list of pages you may link")
        elif not (ROOT / kind / f"{slug}.md").exists():
            probs.append(f"{kind}/{slug} does not exist")
    for m in re.finditer(r"\]\(\.\./claims/([^)#\s]+)\.md(?:#[^)]*)?\)(?!\s*\[[+~-][SMW]\])", body):
        probs.append(f"claim link {m.group(1)} has no [±~][SMW] marker")
    heads = re.findall(r"^## (.+?)\s*$", body, re.M)
    for h in TEMPLATE_SECTIONS:
        if h not in heads:
            probs.append(f"missing section `## {h}`")
    return body, probs


def assemble(slug: str, g: dict, body: str, further: list, offered: dict, element_titles: dict) -> str:
    title, desc = g["title"], g["description"].replace('"', "'")
    cited = sorted(set(re.findall(r"\]\(\.\./claims/([^)#\s]+)\.md", body)))
    lines = ["---", "type: pattern", f"id: {slug}", f"title: \"{title}\"", f"description: \"{desc}\"",
             "canonical: true", "status: review", "generated:", "  by: claude/unspecified", f"  at: {TODAY}",
             f"grain_size: {g.get('grain_size') or 'lesson'}", "---", "", f"# {title}", "",
             "> **Pattern** · [All patterns](index.md)", ""]
    rel = ""
    if "## Related Patterns" in body:
        body, rel = body.split("## Related Patterns", 1)
    lines.append(body.rstrip())
    lines += ["", "## Phases and elements",
              "<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs"
              " and components that realise it; a phase whose element the wiki lacks says so. -->"]
    for i, p in enumerate(g["phases"], 1):
        e = str(p.get("element") or "")
        if e.startswith("new:") or e not in element_titles:
            el = f"an element the wiki does not have yet ({e[4:] if e.startswith('new:') else e})"
        else:
            el = f"[{element_titles[e]}](../elements/{e}.md)"
        does = str(p.get("does") or "").strip().rstrip(".")
        lines.append(f"{i}. **{p.get('phase')}** ({p.get('role')}): {el}. {does[:1].upper() + does[1:]}.")
    seen = set(cited)
    fur = []
    for f in further:
        s = str(f.get("claim") or "")
        d = f.get("d") if f.get("d") in ("+", "~", "-") else "~"
        if s in offered and s not in seen:
            seen.add(s)
            fur.append(f"- [{offered[s]['title']}](../claims/{s}.md) [{d}{offered[s]['cap']}]")
    lines += ["", "## Further evidence, not yet read against this model",
              "Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is"
              " the writer's reading and its strength is capped by the claim's recorded evidence."]
    lines += fur or ["- None offered beyond those cited above."]
    lines += ["", "## Related Patterns", rel.strip() or "- None yet.", "", "## Examples",
              "- Designs that use this pattern are listed here as they are linked.", "", "## Key Sources"]
    srcs, keys = [], set()
    for s in cited:
        for src in offered[s]["sources"]:
            t = str(src.get("title") or "").strip()
            k = str(src.get("resource") or t)
            if t and k not in keys:
                keys.add(k)
                srcs.append((-(src.get("q") if isinstance(src.get("q"), int) else 0), t))
    lines += [f"- {t}" for _, t in sorted(srcs)[:15]] or ["- See the cited claims."]
    return "\n".join(lines).rstrip() + "\n"


def check_page(path: Path) -> list:
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_design_page.py"), str(path)],
                       capture_output=True, text=True, cwd=ROOT)
    return [l for l in r.stdout.splitlines() if ": " in l and not l.startswith("\n")
            and not l.endswith("problem(s)") and "page(s) checked" not in l]


def write(args):
    import search_signals as ss
    data = json.loads((OUT / "joined.json").read_text())
    todo = [p for p in plan(data["patterns"]) if not p["skip"]]
    if args.retry_held:
        global GIST_ENTRIES, GIST_CHARS
        GIST_ENTRIES, GIST_CHARS = 3, 1200
        held = {k for k, r in mp.Store(OUT / "pages.ndjson").d.items() if r.get("status") == "held"}
        todo = [p for p in todo if p["slug"] in held]
    if args.only:
        todo = [p for p in todo if p["slug"] in args.only]
    if args.limit:
        todo = todo[:args.limit]
    ids, types, titles, descs = mp.load_index()
    where = {i: k for k, i in enumerate(ids)}
    emb = np.load(mp.RUNS / "emb.npy", mmap_mode="r")
    rows = {t: [k for k, tt in enumerate(types) if tt == t] for t in ("claim", "element", "principle", "pattern")}
    vecs = {t: mp.normed(emb, r) for t, r in rows.items()}
    texts = [mp.cand_text(p["group"]) for p in todo]
    pv, _ = ss.hosted(ss.API_MODEL, texts, batch=32)
    pv = pv / np.linalg.norm(pv, axis=1, keepdims=True)
    element_titles = {ids[r].split("/", 1)[1]: titles[r] for r in rows["element"]}
    ex = exemplar()
    store = mp.Store(OUT / "pages.ndjson")

    def near(kind, v, k):
        return [ids[rows[kind][j]].split("/", 1)[1] for j in np.argsort(-(vecs[kind] @ v))[:k]]

    def one(k):
        p = todo[k]
        slug, g, v = p["slug"], p["group"], pv[k]
        got = store.get(slug)
        if got and got.get("status") == "written" and (ROOT / "patterns" / f"{slug}.md").exists():
            return got
        dslugs = [c for c in g["claims"] if (ROOT / "claims" / f"{c}.md").exists()]
        sims = {}
        for c in set(dslugs) | set(near("claim", v, 25)):
            r = where.get(f"claim/{c}")
            if r is not None:
                sims[c] = float(np.asarray(emb[r], dtype=np.float32) @ v / (np.linalg.norm(emb[r]) or 1))
        chosen = sorted(sims, key=lambda c: -sims[c])[:N_CLAIMS]
        infos = [i for i in (claim_info(c) for c in chosen) if i]
        offered = {i["slug"]: i for i in infos}
        els = list(dict.fromkeys([str(x.get("element")) for x in g["phases"] if str(x.get("element")) in element_titles]
                                 + near("element", v, 15)))
        prins, pats = near("principle", v, 8), near("pattern", v, 8)
        allowed = {"elements": set(els), "principles": set(prins), "patterns": set(pats)}
        phases = "\n".join(f"{i}. {x.get('phase')} ({x.get('role')}): element "
                           + (f"{x.get('element')} ({element_titles[str(x.get('element'))]})"
                              if str(x.get("element")) in element_titles else "none in the wiki yet")
                           + f": {x.get('does')}" for i, x in enumerate(g["phases"], 1))
        designs = "\n".join(f"- {titles[where[d]]}" for d in g["designs"][:12] if d in where)
        prompt = WRITE_PROMPT.format(
            exemplar=ex, title=g["title"], description=g["description"], grain=g.get("grain_size"), phases=phases,
            designs=designs, claims=claims_block(infos),
            elements=", ".join(f"{e} ({element_titles[e]})" for e in els),
            principles=", ".join(f"{x} ({titles[where['principle/' + x]]})" for x in prins),
            patterns=", ".join(f"{x} ({titles[where['pattern/' + x]]})" for x in pats))
        msgs = [{"role": "user", "content": prompt}]
        cost, log = 0.0, []
        body, further, probs, review = None, [], ["no reply"], []
        for rnd in range(5):
            txt, c = call(msgs, WRITER, 16000)
            cost += c
            body, further = split_reply(txt)
            if body is None:
                probs = ["reply had no <page> block"]
                msgs = [msgs[0]]
                continue
            body, probs = mechanical(body, offered, allowed)
            if not probs:
                tmp = OUT / "tmp" / f"{slug}.md"
                tmp.parent.mkdir(parents=True, exist_ok=True)
                tmp.write_text(assemble(slug, g, body, further, offered, element_titles))
                probs = check_page(tmp)
            if not probs:
                rv, c2 = mp.ask(REVIEW_PROMPT.format(claims=claims_block(infos), page=body), model=REVIEWER,
                                max_tokens=8000)
                cost += c2
                review = (rv or {}).get("problems") or [] if rv is not None else ["reviewer returned nothing"]
                probs = review
            log.append({"round": rnd, "problems": probs})
            if not probs:
                break
            msgs = [msgs[0], {"role": "assistant", "content": txt},
                    {"role": "user", "content": REVISE_PROMPT.format(problems="\n".join(f"- {x}" for x in probs))}]
        rec = {"key": slug, "title": g["title"], "cost": cost, "log": log, "offered": len(infos),
               "status": "written" if not probs else "held", "problems": probs}
        if not probs:
            (ROOT / "patterns" / f"{slug}.md").write_text(assemble(slug, g, body, further, offered, element_titles))
        store.put(rec)
        print(f"{rec['status']:7s} {slug} (${cost:.3f}, rounds {len(log)})", flush=True)
        return rec

    with ThreadPoolExecutor(args.workers) as pool:
        res = list(pool.map(one, range(len(todo))))
    cost = sum(r.get("cost", 0) for r in res)
    print(json.dumps({"pages": len(res), "written": sum(r["status"] == "written" for r in res),
                      "held": [r["key"] for r in res if r["status"] != "written"], "cost_usd": round(cost, 3)}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    m = ap.add_mutually_exclusive_group(required=True)
    m.add_argument("--plan", action="store_true")
    m.add_argument("--write", action="store_true")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--retry-held", action="store_true", help="re-run held pages with longer claim excerpts")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    if a.plan:
        data = json.loads((OUT / "joined.json").read_text())
        for p in plan(data["patterns"]):
            g = p["group"]
            print(f"{'SKIP ' + p['skip'] if p['skip'] else 'write'} | {p['slug']} | {len(g['designs'])} designs | "
                  f"joined {len(g['joined'])}")
    else:
        write(a)


if __name__ == "__main__":
    main()
