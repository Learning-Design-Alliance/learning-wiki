#!/usr/bin/env python3
"""mine_patterns.py: find patterns the wiki does not have yet, from its designs and strategies.

The wiki has 54 patterns and about 6,900 designs. The candidate ledger builds patterns bottom-up from
single articles, and one article rarely describes a general design, so of the 83 clusters it has
promoted only one is a pattern. A design, though, is a pattern applied to one setting, and designs that
share a structure across settings point at the pattern they share. This script finds those.

Neither mode writes a wiki page: both write a report under eval/runs/mine-patterns/ (ignored), which a
person reads before any page is written. Two sources of candidates:

  designs     the designs are clustered on their page embeddings; a cluster whose centroid sits close
              to an existing pattern, principle or element is that page's to link, not a new pattern.
              For a seeded sample of the rest, a model is shown the cluster's designs and the nearest
              existing pages and asked whether they share a general, cross-domain design (CLAUDE.md:
              a pattern is general across domains; a course for one setting is a design). The claims
              the cluster's designs cite are counted against the promotion rule: two independent
              sources, or one synthesis at q3 or above.
  strategies  a seeded sample of strategies is screened for pattern grain: a multi-step design at
              lesson or unit level, general across domains, that no existing pattern already states.

--dry-run judges a sample with one model. --mine runs every design cluster and every strategy:

  1. Screen every strategy for pattern grain (model A). A positive becomes a seed with its ten nearest
     designs; every design cluster is a seed too.
  2. Model A drafts each seed against a strict definition, with all 54 existing patterns and the nearest
     principles in the prompt so a restatement is caught. A pattern is drafted as a SEQUENCE OF PHASES,
     each naming one wiki element and the role it plays: that is how learning-design-spec builds a course
     (a pattern doc's phase names an `element`, which resolves to the Lazuli packs and components that
     realise it). Phases name wiki elements only, never a pack (maintainer, 2026-12-14): the spec side
     resolves elements to packs. With --pack-catalog, the elements some pack realises are offered first,
     so a drafted pattern can be built from components that exist; the catalog is read, never written.
     A phase whose element the wiki lacks is written `new:<name>` and reported as an element gap.
  3. Model B, a different model, checks each draft independently. A candidate needs both to agree that it
     is a pattern, general across domains, and not covered by an existing page.
  4. Agreed drafts are embedded and those that state the same pattern are joined.
  5. Evidence: the claims the member designs cite, against the promotion rule settle_candidates.py
     applies (two independent sources, or one synthesis at q3 or above).

Reads the page embeddings left by search_graph_tasks.py (eval/runs/search-graph-tasks/). --mine resumes:
every model reply is appended to a file in the output folder and is not asked again.

    python3 scripts/mine_patterns.py --dry-run [--designs 25] [--strategies 200]
    python3 scripts/mine_patterns.py --mine [--pack-catalog <learning-design-spec>/knowledge/pack-catalog.json]
"""
import argparse
import json
import os
import random
import re
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "eval" / "runs" / "search-graph-tasks"
OUT = ROOT / "eval" / "runs" / "mine-patterns"
SEED = 20261215
MODEL = "z-ai/glm-5.3-flash"          # model A: screen and draft
CHECK_MODEL = "openai/gpt-5.6-luna"   # model B: independent check
K_CLUSTERS = 400
MIN_CLUSTER = 5
CLAIM_LINK = re.compile(r"\]\(\.\./claims/([^)#\s]+)\.md")


def load_index():
    ids, types, titles, descs = [], [], [], []
    with open(RUNS / "docs.ndjson") as f:
        for line in f:
            d = json.loads(line)
            ids.append(d["id"]); types.append(d["type"]); titles.append(d["title"])
            descs.append((d.get("description") or "")[:300])
    return ids, types, titles, descs


def normed(emb, rows):
    x = np.asarray(emb[rows], dtype=np.float32)
    return x / np.linalg.norm(x, axis=1, keepdims=True)


import threading
_why = threading.local()


def chat(prompt, max_tokens=4000, model=None):
    import requests
    key = os.environ["OPENROUTER_API_KEY"]
    for attempt in range(3):
        try:
            r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                              headers={"Authorization": f"Bearer {key}"},
                              json={"model": model or MODEL, "temperature": 0, "max_tokens": max_tokens,
                                    "messages": [{"role": "user", "content": prompt}]}, timeout=60 + max_tokens // 50)
            if r.status_code == 200:
                d = r.json()
                ch = d["choices"][0]
                _why.last = f"finish={ch.get('finish_reason')}"
                return ch["message"].get("content") or "", float((d.get("usage") or {}).get("cost") or 0)
            _why.last = f"http {r.status_code}: {r.text[:120]}"
        except Exception as e:
            _why.last = f"{type(e).__name__}"
        time.sleep(3 * (attempt + 1))
    return "", 0.0


def parse(txt):
    m = re.search(r"\{.*\}", txt or "", re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except Exception:
        return None


def ask(prompt, model=None, max_tokens=4000):
    cost = 0.0
    for _ in range(2):
        t, c = chat(prompt, max_tokens=max_tokens, model=model)
        cost += c
        v = parse(t)
        if v is not None:
            return v, cost
    return None, cost


CLUSTER_PROMPT = """You are helping a learning-design wiki find PATTERNS it lacks. A pattern is a reusable,
research-based instructional design at lesson, unit or course level, GENERAL ACROSS DOMAINS AND CONTEXTS
(e.g. "jigsaw", "mastery learning", "worked-example fading"). A course or programme for one setting,
subject or population is a DESIGN, not a pattern; context (mobile, clinical, 10 minutes a day) is never
what makes a pattern.

Below are designs that an embedding model grouped together, and the nearest pages the wiki already has.

DESIGNS:
{designs}

NEAREST EXISTING PAGES:
{nearest}

Do these designs share one general instructional structure that could be stated as a pattern, usable
in other subjects and settings? Answer "covered" if an existing page above already states that structure,
"pattern" if a new general pattern is shared, "no" if they share only a topic, subject or setting.
Reply with JSON only:
{{"verdict": "pattern" | "covered" | "no",
  "covered_by": "<existing page id or null>",
  "title": "<pattern name or null>",
  "structure": ["<step 1>", "<step 2>", "..."],
  "why": "<one sentence>",
  "member_fit": <how many of the listed designs actually use it>}}"""

STRATEGY_PROMPT = """A learning-design wiki separates STRATEGIES (a concrete classroom activity recipe, often one
step or one routine) from PATTERNS (a reusable multi-step instructional design at lesson, unit or course level,
general across domains and contexts). Context (a subject, a population, a medium) never makes a pattern.

STRATEGY PAGE: {title}
{desc}

NEAREST EXISTING PRINCIPLES AND PATTERNS: {nearest}

Is this page really a pattern the wiki lacks: multi-step, lesson-level or larger, general across domains,
and not already stated by one of the pages listed? Reply with JSON only:
{{"verdict": "pattern" | "covered" | "strategy" | "context-specific",
  "covered_by": "<page id or null>", "why": "<one clause>"}}"""


def claim_evidence(claims):
    """Distinct sources behind a set of claims, and how many sit at q3 or above."""
    srcs, q3 = set(), set()
    for c in claims:
        p = ROOT / "claims" / f"{c}.md"
        if not p.exists():
            continue
        fm = p.read_text(encoding="utf-8", errors="replace").split("\n---", 1)[0]
        for m in re.finditer(r"resource:\s*\"?([^\"\n]+)\"?(?:[^\n]*\n){1,6}?\s*q:\s*(\d)", fm):
            srcs.add(m.group(1).strip())
            if int(m.group(2)) >= 3:
                q3.add(m.group(1).strip())
    return len(srcs), len(q3)


def run(args):
    from sklearn.cluster import KMeans
    OUT.mkdir(parents=True, exist_ok=True)
    ids, types, titles, descs = load_index()
    emb = np.load(RUNS / "emb.npy", mmap_mode="r")
    idx = defaultdict(list)
    for i, t in enumerate(types):
        idx[t].append(i)
    kinds_x = {k: normed(emb, idx[k]) for k in ("pattern", "principle", "element")}
    pat = normed(emb, idx["pattern"])
    rng = random.Random(SEED)
    total = 0.0
    report = {"model": MODEL, "seed": SEED}

    # ---- designs
    drows = idx["design"]
    dx = normed(emb, drows)
    km = KMeans(n_clusters=K_CLUSTERS, random_state=SEED, n_init=3).fit(dx)
    groups = defaultdict(list)
    pos = {}
    for k, (r, lab) in enumerate(zip(drows, km.labels_)):
        groups[lab].append(r)
        pos[r] = k
    clusters = []
    for lab, rows in groups.items():
        if len(rows) < MIN_CLUSTER:
            continue
        c = dx[[pos[r] for r in rows]].mean(0)
        c /= np.linalg.norm(c)
        # the nearest three of EACH kind: elements outnumber patterns twenty to one, so a plain
        # top five would hide the pattern or principle a draft most needs to be checked against
        nearest = []
        for kind, kx in kinds_x.items():
            sims = kx @ c
            nearest += [(ids[idx[kind][j]], round(float(sims[j]), 3)) for j in np.argsort(-sims)[:3]]
        clusters.append({"label": int(lab), "rows": rows, "size": len(rows),
                         "nearest": sorted(nearest, key=lambda x: -x[1])})
    near = sorted(x["nearest"][0][1] for x in clusters)
    report["clusters_nearest_kind"] = dict(Counter(x["nearest"][0][0].split("/")[0] for x in clusters))
    report["design_clusters"] = {"designs": len(drows), "k": K_CLUSTERS, "clusters_ge_min": len(clusters),
                                 "nearest_sim_quartiles": [near[len(near) * q // 4] for q in (0, 1, 2, 3)]}
    sample = rng.sample(clusters, min(args.designs, len(clusters)))

    def judge_cluster(cl):
        rows = cl["rows"][:12]
        ds = "\n".join(f"- {ids[r]}: {titles[r]}. {descs[r]}" for r in rows)
        nr = "\n".join(f"- {i}: {titles[ids.index(i)]}" for i, _ in cl["nearest"])
        v, c = ask(CLUSTER_PROMPT.format(designs=ds, nearest=nr))
        claims = set()
        for r in cl["rows"]:
            p = ROOT / "designs" / f"{ids[r].split('/', 1)[1]}.md"
            if p.exists():
                claims |= set(CLAIM_LINK.findall(p.read_text(encoding="utf-8", errors="replace")))
        n_src, n_q3 = claim_evidence(claims)
        return {**{k: cl[k] for k in ("label", "size", "nearest")},
                "designs": [f"{ids[r]}: {titles[r]}" for r in rows], "verdict": v,
                "claims": len(claims), "sources": n_src, "sources_q3": n_q3}, c

    with ThreadPoolExecutor(8) as pool:
        res = list(pool.map(judge_cluster, sample))
    total += sum(c for _, c in res)
    report["design_sample"] = [r for r, _ in res]

    # ---- strategies
    srows = rng.sample(idx["strategy"], min(args.strategies, len(idx["strategy"])))
    sx = normed(emb, srows)

    def judge_strategy(k):
        r = srows[k]
        sims = pat @ sx[k]
        top = np.argsort(-sims)[:5]
        sp = kinds_x["principle"] @ sx[k]
        nr = "; ".join(f"{ids[idx['principle'][j]]} ({titles[idx['principle'][j]]})" for j in np.argsort(-sp)[:3]) + "; " + "; ".join(f"{ids[idx['pattern'][j]]} ({titles[idx['pattern'][j]]})" for j in top)
        v, c = ask(STRATEGY_PROMPT.format(title=titles[r], desc=descs[r], nearest=nr))
        return {"id": ids[r], "title": titles[r], "verdict": v}, c

    with ThreadPoolExecutor(8) as pool:
        sres = list(pool.map(judge_strategy, range(len(srows))))
    total += sum(c for _, c in sres)
    report["strategy_sample"] = [r for r, _ in sres]
    report["cost_usd"] = round(total, 4)

    dv = Counter((r["verdict"] or {}).get("verdict") for r in report["design_sample"])
    sv = Counter((r["verdict"] or {}).get("verdict") for r in report["strategy_sample"])
    report["summary"] = {"design_verdicts": dict(dv), "strategy_verdicts": dict(sv)}
    (OUT / "dry-run.json").write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(report["design_clusters"]))
    print(json.dumps(report["summary"]), f"cost ${total:.3f}")


# ---------------------------------------------------------------- full run

DEFINITION = """A PATTERN is a reusable, research-based instructional design at lesson, unit or course level, GENERAL
ACROSS DOMAINS AND CONTEXTS: a sequence of phases a teacher or a course runs, each phase using one instructional
element (examples: jigsaw, mastery learning, worked-example fading, flipped classroom, peer instruction).
NOT a pattern:
- a tool, platform, app, software feature or AI pipeline;
- an artifact or instrument: a rubric, framework, grading scheme, curriculum map, knowledge graph;
- a programme or curriculum for one topic or skill (an executive-function curriculum, an anti-bullying programme);
- a single activity, routine or technique (that is a strategy) or a single building block such as quizzes,
  feedback or worked examples (that is an element);
- a course for one subject, setting or population (that is a design); context such as mobile, clinical,
  online or 10 minutes a day never makes a pattern;
- a design process for producing courses (ADDIE, design thinking): that is a process."""

DRAFT_PROMPT = DEFINITION + """

A learning-design wiki already has these patterns:
{patterns}

and these principles near this group:
{principles}

Below are designs (one setting's course or lesson sequence each) that may share a pattern{seed_note}:
{designs}

Is there ONE pattern, by the definition above, that at least three of these designs use and that no existing
pattern or principle above already states (a narrower or renamed version of an existing pattern is covered)?
If so, draft it as phases. For each phase name the element it uses, by id, from this list; if none fits,
write "new:<short element name>":
{elements}

Reply with JSON only:
{{"verdict": "pattern" | "covered" | "no",
  "covered_by": "<existing pattern or principle id, or null>",
  "title": "<general pattern name, no subject or setting in it>",
  "description": "<one sentence a designer in any subject could act on>",
  "grain_size": "lesson" | "unit" | "course",
  "phases": [{{"phase": "<short name>", "role": "<one or two words: what this step does in the pattern>",
              "element": "<element id or new:name>", "does": "<one clause>"}}],
  "members": ["<ids of the listed designs that use it>"],
  "why": "<one sentence>"}}"""

CHECK_PROMPT = DEFINITION + """

A first reviewer proposed this as a NEW pattern for a learning-design wiki:

TITLE: {title}
DESCRIPTION: {description}
PHASES:
{phases}

It was drawn from these designs:
{designs}

The wiki already has these patterns:
{patterns}
and these principles near it:
{principles}

Judge independently. Is it a pattern by the definition (not a tool, artifact, topic programme, single
activity, element, one setting's course or a design process)? Is it general across subjects and settings?
Does an existing pattern or principle above already state it, under any name?
Reply with JSON only:
{{"is_pattern": true | false, "general": true | false, "covered_by": "<id or null>", "why": "<one sentence>"}}"""

SCREEN_PROMPT = DEFINITION + """

The wiki files this page as a STRATEGY:
{title}
{desc}

The wiki already has these patterns:
{patterns}

Is this page really a pattern by the definition, multi-step, and not stated by an existing pattern? Most strategy
pages are single activities and are rightly strategies. Reply with JSON only:
{{"verdict": "pattern" | "covered" | "strategy" | "not-a-pattern", "covered_by": "<id or null>", "why": "<one clause>"}}"""


class Store:
    """Append-only replies, keyed, so a stopped run resumes without asking anything twice."""

    def __init__(self, path):
        self.path = path
        self.d = {}
        if path.exists():
            for line in path.open():
                r = json.loads(line)
                self.d[r["key"]] = r
        self.f = path.open("a")

    def get(self, key):
        return self.d.get(key)

    def put(self, rec):
        self.d[rec["key"]] = rec
        self.f.write(json.dumps(rec) + "\n")
        self.f.flush()


def pmap(fn, items, workers=16, label=""):
    out, n, cost = [], 0, 0.0
    with ThreadPoolExecutor(workers) as pool:
        for r in pool.map(fn, items):
            out.append(r)
            n += 1
            cost += (r or {}).get("cost", 0) if isinstance(r, dict) else 0
            if n % 500 == 0:
                print(f"  {label} {n}/{len(items)}", flush=True)
    return out


def source_evidence(claims):
    """The sources behind a set of claims, and whether they meet the promotion rule."""
    import yaml
    sys.path.insert(0, str(ROOT / "scripts"))
    import settle_candidates as sc
    srcs, synth = {}, False
    for c in claims:
        p = ROOT / "claims" / f"{c}.md"
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if not text.startswith("---"):
            continue
        try:
            fm = yaml.safe_load(text.split("\n---", 1)[0][3:]) or {}
        except Exception:
            continue
        for s in fm.get("sources") or []:
            res = str(s.get("resource") or s.get("id") or "")
            if not res:
                continue
            srcs.setdefault(res, {"article_id": res, "citation": str(s.get("title") or "")})
            q = s.get("q")
            if s.get("kind") in ("quant-synthesis", "review") and isinstance(q, int) and q >= 3:
                synth = True
    firsts = list(srcs.values())
    indep = any(sc.independent(x, y) for i, x in enumerate(firsts) for y in firsts[i + 1:i + 40])
    return {"claims": len(claims), "sources": len(srcs), "independent": indep, "synthesis": synth,
            "promote": indep or synth}


def mine(args):
    from sklearn.cluster import KMeans
    OUT.mkdir(parents=True, exist_ok=True)
    ids, types, titles, descs = load_index()
    where = {i: k for k, i in enumerate(ids)}
    emb = np.load(RUNS / "emb.npy", mmap_mode="r")
    idx = defaultdict(list)
    for i, t in enumerate(types):
        idx[t].append(i)
    kx = {k: normed(emb, idx[k]) for k in ("pattern", "principle", "element", "design")}
    patterns_txt = "\n".join(f"- {ids[r]}: {titles[r]}" for r in idx["pattern"])
    element_ids = {ids[r].split("/", 1)[1] for r in idx["element"]}
    packed = []
    if args.pack_catalog:
        cat = json.loads(Path(args.pack_catalog).read_text())
        packed = sorted(e for e in cat.get("byElement", {}) if e in element_ids)
    print(f"elements realised by a pack: {len(packed)}")

    def nearest(kind, vec, k):
        sims = kx[kind] @ vec
        return [idx[kind][j] for j in np.argsort(-sims)[:k]]

    def elements_txt(vec):
        near = [ids[r].split("/", 1)[1] for r in nearest("element", vec, 15)]
        rows = []
        for e in packed:
            rows.append(f"- {e}: {titles[where['element/' + e]]} (a course component exists for it)")
        for e in near:
            if e not in packed:
                rows.append(f"- {e}: {titles[where['element/' + e]]}")
        return "\n".join(rows)

    def designs_txt(rows):
        return "\n".join(f"- {ids[r]}: {titles[r]}. {descs[r]}" for r in rows)

    # ---- seeds from design clusters
    dx = kx["design"]
    km = KMeans(n_clusters=K_CLUSTERS, random_state=SEED, n_init=3).fit(dx)
    groups = defaultdict(list)
    for k, lab in enumerate(km.labels_):
        groups[int(lab)].append(k)
    seeds = []
    for lab, ks in sorted(groups.items()):
        if len(ks) < MIN_CLUSTER:
            continue
        c = dx[ks].mean(0)
        c /= np.linalg.norm(c)
        order = sorted(ks, key=lambda k: -float(dx[k] @ c))
        seeds.append({"key": f"cluster-{lab}", "rows": [idx["design"][k] for k in order][:14],
                      "all_rows": [idx["design"][k] for k in order], "vec": c, "seed_note": ""})
    print(f"design clusters: {len(seeds)}")

    # ---- strategy screen
    screen = Store(OUT / "screen.ndjson")
    srows = idx["strategy"][:args.limit] if args.limit else idx["strategy"]

    def screen_one(r):
        key = ids[r]
        if (got := screen.get(key)) is not None and got.get("verdict") is not None:
            return got
        v, c = ask(SCREEN_PROMPT.format(title=titles[r], desc=descs[r], patterns=patterns_txt))
        rec = {"key": key, "verdict": v, "cost": c, "fail": None if v else getattr(_why, "last", "?")}
        screen.put(rec)
        return rec

    pmap(screen_one, srows, label="screen")
    pos = [r for r in srows if ((screen.get(ids[r]) or {}).get("verdict") or {}).get("verdict") == "pattern"]
    sx = normed(emb, pos) if pos else np.zeros((0, dx.shape[1]))
    for k, r in enumerate(pos):
        near = nearest("design", sx[k], 10)
        seeds.append({"key": f"strategy-{ids[r]}", "rows": near, "all_rows": near, "vec": sx[k],
                      "seed_note": f", around the strategy page {ids[r]}: {titles[r]}. {descs[r]}"})
    if args.limit:
        seeds = seeds[:args.limit // 10] + [sd for sd in seeds if sd["key"].startswith("strategy-")]
    print(f"strategy positives: {len(pos)}; seeds: {len(seeds)}")

    # ---- draft (model A)
    drafts = Store(OUT / "drafts.ndjson")

    def draft_one(sd):
        if (got := drafts.get(sd["key"])) is not None and got.get("draft") is not None:
            return got
        prin = "\n".join(f"- {ids[r]}: {titles[r]}" for r in nearest("principle", sd["vec"], 6))
        v, c = ask(DRAFT_PROMPT.format(patterns=patterns_txt, principles=prin, seed_note=sd["seed_note"],
                                       designs=designs_txt(sd["rows"]), elements=elements_txt(sd["vec"])),
                   max_tokens=12000)
        rec = {"key": sd["key"], "draft": v, "cost": c, "principles": prin,
               "fail": None if v else getattr(_why, "last", "?")}
        drafts.put(rec)
        return rec

    pmap(draft_one, seeds, label="draft")
    by_key = {sd["key"]: sd for sd in seeds}

    # ---- check (model B)
    checks = Store(OUT / "checks.ndjson")

    def check_one(sd):
        d = (drafts.get(sd["key"]) or {}).get("draft") or {}
        if d.get("verdict") != "pattern" or not d.get("title"):
            return None
        if (got := checks.get(sd["key"])) is not None and got.get("check") is not None:
            return got
        ph = "\n".join(f"{i + 1}. {p.get('phase')} [{p.get('role')}] element {p.get('element')}: {p.get('does')}"
                       for i, p in enumerate(d.get("phases") or []) if isinstance(p, dict))
        v, c = ask(CHECK_PROMPT.format(title=d["title"], description=d.get("description", ""), phases=ph,
                                       designs=designs_txt(sd["rows"]), patterns=patterns_txt,
                                       principles=drafts.get(sd["key"])["principles"]), model=CHECK_MODEL)
        rec = {"key": sd["key"], "check": v, "cost": c, "fail": None if v else getattr(_why, "last", "?")}
        checks.put(rec)
        return rec

    pmap(check_one, seeds, label="check")

    agreed = []
    for sd in seeds:
        d = (drafts.get(sd["key"]) or {}).get("draft") or {}
        ch = (checks.get(sd["key"]) or {}).get("check") or {}
        if d.get("verdict") == "pattern" and ch.get("is_pattern") is True and ch.get("general") is True \
                and not ch.get("covered_by") and not d.get("covered_by"):
            agreed.append({"key": sd["key"], "draft": d, "check": ch})
    print(f"agreed by both models: {len(agreed)}")

    # ---- join drafts that state the same pattern
    groups_out = []
    if agreed:
        sys.path.insert(0, str(ROOT / "scripts"))
        import search_signals as ss
        texts = [f"{a['draft']['title']}. {a['draft'].get('description', '')} Phases: " +
                 "; ".join(str(p.get("phase")) for p in a["draft"].get("phases") or [] if isinstance(p, dict))
                 for a in agreed]
        v, _ = ss.hosted(ss.API_MODEL, texts, batch=32)
        v = v / np.linalg.norm(v, axis=1, keepdims=True)
        sim = v @ v.T
        parent = list(range(len(agreed)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for i in range(len(agreed)):
            for j in range(i + 1, len(agreed)):
                if sim[i, j] >= args.join_at:
                    parent[find(i)] = find(j)
        g = defaultdict(list)
        for i in range(len(agreed)):
            g[find(i)].append(i)
        for members in g.values():
            items = [agreed[i] for i in members]
            design_ids = sorted({m for it in items for m in (it["draft"].get("members") or [])
                                 if isinstance(m, str) and m.startswith("design/")})
            claims = set()
            for did in design_ids:
                p = ROOT / "designs" / f"{did.split('/', 1)[1]}.md"
                if p.exists():
                    claims |= set(CLAIM_LINK.findall(p.read_text(encoding="utf-8", errors="replace")))
            lead = max(items, key=lambda it: len(it["draft"].get("members") or []))
            phases = [p for p in lead["draft"].get("phases") or [] if isinstance(p, dict)]
            groups_out.append({
                "title": lead["draft"]["title"], "description": lead["draft"].get("description"),
                "grain_size": lead["draft"].get("grain_size"), "phases": phases,
                "element_gaps": sorted({str(p.get("element")) for p in phases
                                        if str(p.get("element", "")).startswith("new:")}),
                "unknown_elements": sorted({str(p.get("element")) for p in phases
                                            if not str(p.get("element", "")).startswith("new:")
                                            and p.get("element") not in element_ids}),
                "phases_on_packed_elements": sum(1 for p in phases if p.get("element") in packed),
                "seeds": [it["key"] for it in items], "variants": [it["draft"]["title"] for it in items],
                "designs": design_ids, "evidence": source_evidence(claims)})
    groups_out.sort(key=lambda g: (-g["evidence"]["promote"], -len(g["designs"])))

    cost = sum(r.get("cost", 0) for st in (screen, drafts, checks) for r in st.d.values())
    dv = Counter(((drafts.get(sd["key"]) or {}).get("draft") or {}).get("verdict") for sd in seeds)
    sv = Counter(((r.get("verdict") or {}).get("verdict")) for r in screen.d.values())
    summary = {"strategies_screened": len(screen.d), "strategy_verdicts": dict(sv), "seeds": len(seeds),
               "draft_verdicts": dict(dv), "agreed": len(agreed), "candidates": len(groups_out),
               "promotable": sum(g["evidence"]["promote"] for g in groups_out), "join_at": args.join_at,
               "models": {"A": MODEL, "B": CHECK_MODEL}, "cost_usd": round(cost, 3)}
    (OUT / "candidates.json").write_text(json.dumps({"summary": summary, "candidates": groups_out}, indent=1) + "\n")
    print(json.dumps(summary))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="one model on a sample: report, write no page")
    mode.add_argument("--mine", action="store_true", help="every cluster and strategy, two models: report, write no page")
    ap.add_argument("--pack-catalog", help="learning-design-spec's knowledge/pack-catalog.json: offer elements a pack realises first")
    ap.add_argument("--limit", type=int, help="smoke test: the first N strategies and N/10 clusters (replies are kept)")
    ap.add_argument("--join-at", type=float, default=0.85, help="draft similarity at which two drafts are one pattern")
    ap.add_argument("--designs", type=int, default=25, help="design clusters to judge")
    ap.add_argument("--strategies", type=int, default=200, help="strategies to screen")
    a = ap.parse_args()
    mine(a) if a.mine else run(a)


if __name__ == "__main__":
    sys.exit(main())
