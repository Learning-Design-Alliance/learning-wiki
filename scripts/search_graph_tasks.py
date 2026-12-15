#!/usr/bin/env python3
"""Graph-task search study (eval/search/graph-tasks/PREREGISTRATION.md).

Does semantic retrieval followed by typed graph expansion (G2) find better material than
semantic retrieval alone (S), for four task families: recommend (A), evidence for and
against (B), explain (C) and exemplars (D)?

    draw          seeded draw of each query's subject (run before any query was written)
    route         router family and situation tags for every query (fixed prompts, glm)
    graph         typed sparse link matrices from reverse-index.json
    rank          S, K and the G1/G2 features for every query and every (m, hops)
    pool --round  pages to judge: top 50 of every system run so far, answering kinds only
    judge         primary judge, family rubric, page text only
    tune          per-family fit on tune: G1's m; G2's m, hops, lambdas, edge-type weights
    score         test split, paired bootstrap, Holm across families, decision per family
    agree         second judge on a seeded 15% sample, broken down by which system found the page
    answers       secondary outcome: answers within 12,000 tokens, pairwise judged both orders
    report-data   numbers for REPORT.md

Large intermediates go to eval/runs/search-graph-tasks/ (ignored). The committed record is in
eval/search/graph-tasks/. Needs numpy and scipy (a virtualenv: the rest of the repo needs none).
"""
import argparse
import json
import math
import os
import random
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# GRAPH_STUDY names the study folder (default: graph-tasks, the 2026-12-14 study). The re-test after the
# design-pattern links (eval/search/graph-relinked/) runs this same code with GRAPH_STUDY=graph-relinked,
# its own seed and draw, and RELINKED=1, which filters every system's list to the kinds the routed family
# asks for (its PREREGISTRATION.md). The prompts are the first study's, unchanged.
STUDY_NAME = os.environ.get("GRAPH_STUDY", "graph-tasks")
STUDY = ROOT / "eval/search" / STUDY_NAME
RUNS = ROOT / "eval/runs" / f"search-{STUDY_NAME}"
PROMPTS = ROOT / "eval/search/graph-tasks/prompts"
SEED = int(os.environ.get("GRAPH_SEED", "20261214"))
PER_FAMILY = int(os.environ.get("GRAPH_PER_FAMILY", "40"))
RELINKED = os.environ.get("RELINKED") == "1"
# The evidence-only test (eval/search/graph-evidence/, 2026-12-15) runs the same code again with RELINKED=1, a
# draw of family B alone (GRAPH_DRAW_FAMILIES=B), its own id prefix, the judgments it carries over from the
# re-test (GRAPH_CARRIED_FROM), and one confirmatory comparison (GRAPH_HYPOTHESES="B:G2-route - S").
DRAW_FAMILIES = os.environ.get("GRAPH_DRAW_FAMILIES", "ABCD")
ID_PREFIX = os.environ.get("GRAPH_ID_PREFIX") or ("r" if RELINKED else "g")
CARRIED_FROM = os.environ.get("GRAPH_CARRIED_FROM", "eval/search/graph-tasks/judgments.ndjson")
HYPOTHESES = [tuple(h.split(":", 1)) for h in os.environ.get("GRAPH_HYPOTHESES", "").split(",") if h.strip()]

ROUTER_MODEL = "z-ai/glm-5.3-flash"
PRIMARY_JUDGE = "openai/gpt-5.6-luna"
SECOND_JUDGE = "z-ai/glm-5.3-flash"
ANSWER_MODEL = "openai/gpt-5.6-luna"
ANSWER_JUDGE = "z-ai/glm-5.3-flash"

TOP = 200
POOL_DEPTH = 50
FILTERED_DEPTH = 20  # deviation: exploratory kind-filtered metric
BODY_CHARS = 1500
ANSWER_TOKENS = 12000
CHARS_PER_TOKEN = 4  # budget is counted as characters / 4, the same for every system

# Kinds whose pages answer each family (the pre-registration's table). Other kinds score 0.
ANSWER_KINDS = {"A": {"pattern", "strategy", "design", "principle"},
                "B": {"claim"},
                "C": None,  # any kind
                "D": {"design", "product"}}
CUT = {"A": "ndcg@10", "B": "balanced_recall@50", "C": "ndcg@20", "D": "ndcg@10"}

FOLDER_KIND = {"claims": "claim", "designs": "design", "elements": "element",
               "learner-variables": "learner-variable", "methods": "method", "patterns": "pattern",
               "principles": "principle", "processes": "process", "products": "product",
               "research-methods": "research-method", "theories": "theory", "strategies": "strategy"}
MARKER = {"S": 1.0, "M": 2 / 3, "W": 1 / 3}
UNMARKED = 1 / 3
EDGE_TYPES = ("cites", "cited_by", "related", "learner_var", "patterns_used")
M_CHOICES = (5, 10, 20)
HOPS = (1, 2)
GRID = [round(0.1 * i, 1) for i in range(11)]
W_CHOICES = (0.0, 0.5, 1.0)

# ---------------------------------------------------------------- small helpers


def read_ndjson(p):
    p = Path(p)
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def queries():
    return read_ndjson(STUDY / "queries.ndjson")


def load_docs():
    return read_ndjson(RUNS / "docs.ndjson")


def chat(model, prompt, max_tokens=400):
    """One completion at temperature 0. Returns (text, cost); text is None after retries fail."""
    import requests
    key = os.environ["OPENROUTER_API_KEY"]
    for attempt in range(6):
        try:
            r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                              headers={"Authorization": f"Bearer {key}"},
                              json={"model": model, "temperature": 0, "max_tokens": max_tokens,
                                    "messages": [{"role": "user", "content": prompt}]},
                              timeout=180)
            if r.status_code == 200:
                d = r.json()
                txt = d["choices"][0]["message"].get("content")
                # an empty reply is a reply: the caller's parse check decides, and retries once
                return txt or "", float((d.get("usage") or {}).get("cost") or 0)
        except Exception:
            pass
        time.sleep(4 * (attempt + 1))
    return None, 0.0


def parse_json(txt):
    if not txt:
        return None
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None


def ask_json(model, prompt, check, max_tokens=400):
    """The pre-registered rule: a reply that fails to parse is retried once; a second failure is
    recorded as missing (None), never filled in."""
    cost = 0.0
    for _ in range(2):
        txt, c = chat(model, prompt, max_tokens)
        cost += c
        v = check(txt)
        if v is not None:
            return v, cost
    return None, cost


def pmap(fn, items, workers=8):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(workers) as ex:
        yield from ex.map(fn, items)


# ---------------------------------------------------------------- draw (frozen, run 2026-12-14)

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


def cmd_draw(_):
    rng = random.Random(SEED)
    pools = {f: canonical(f) for f in ("principles", "patterns", "elements", "theories")}
    rows = []

    def phrasings():
        ph = ["named"] * (PER_FAMILY // 2) + ["described"] * (PER_FAMILY // 2)
        rng.shuffle(ph)
        return ph

    ph = phrasings()
    for i in range(PER_FAMILY if "A" in DRAW_FAMILIES else 0):
        band = rng.choice(sorted(POPULATION_AGE))
        rows.append({"family": "A", "phrasing": ph[i], "subject": {
            "population_band": band, "age": rng.choice(POPULATION_AGE[band]),
            "expertise": rng.choice(EXPERTISE), "setting": rng.choice(SETTING),
            "knowledge_type": rng.choice(KNOWLEDGE), "asked_kind": rng.choice(ASKED_KIND)}})
    for fam, folders in (("B", ["principles", "patterns", "elements"]),
                         ("C", ["theories", "principles"]),
                         ("D", ["patterns", "elements", "principles"])):
        if fam not in DRAW_FAMILIES:
            continue
        pool = [p for f in folders for p in pools[f]]
        picks = rng.sample(pool, PER_FAMILY)
        ph = phrasings()
        for i, p in enumerate(picks):
            rows.append({"family": fam, "phrasing": ph[i], "subject": p})
    for fam in "ABCD":
        for phr in ("named", "described"):
            cell = [r for r in rows if r["family"] == fam and r["phrasing"] == phr]
            idx = list(range(len(cell)))
            rng.shuffle(idx)
            for k, j in enumerate(idx):
                cell[j]["split"] = "test" if RELINKED else ("tune" if k < len(cell) // 2 else "test")
    for n, r in enumerate(rows, 1):
        r["id"] = f"{ID_PREFIX}{n:03d}"
    out = STUDY / "subjects.ndjson"
    with out.open("w") as fh:
        for r in rows:
            fh.write(json.dumps({"id": r["id"], **{k: v for k, v in r.items() if k != "id"}}) + "\n")
    print(f"wrote {len(rows)} drawn subjects to {out.relative_to(ROOT)}")


# ---------------------------------------------------------------- route: router family + situation tags

TAG_VALUES = {"age": {"child", "adolescent", "adult"},
              "expertise": {"novice", "intermediate", "advanced"},
              "population_band": {"pre-k-12", "postsecondary", "adult-workplace"},
              "setting": {"classroom", "online-self-paced", "online-instructor-led", "workplace-clinical"},
              "knowledge_type": {"verbal-association", "concept", "procedure", "principle", "complex-skill",
                                 "metacognitive-strategy", "attitude-motivation"}}


def check_family(txt):
    if not txt:
        return None
    m = re.match(r"\s*\**\s*([ABCD])\b", txt.strip())
    return m.group(1) if m else None


def check_tags(txt):
    d = parse_json(txt)
    if not isinstance(d, dict):
        return None
    return {k: v for k, v in d.items() if k in TAG_VALUES and isinstance(v, str) and v in TAG_VALUES[k]}


def cmd_route(_):
    rt = (PROMPTS / "router.txt").read_text()
    tg = (PROMPTS / "situation-tags.txt").read_text()
    qs = queries()

    def one(q):
        fam, c1 = ask_json(ROUTER_MODEL, rt.replace("{query}", q["query"]), check_family, 1000)
        tags, c2 = ask_json(ROUTER_MODEL, tg.replace("{query}", q["query"]), check_tags, 1000)
        return {"id": q["id"], "router_family": fam, "tags": tags}, c1 + c2

    cost = 0.0
    rows = []
    for r, c in pmap(one, qs):
        rows.append(r)
        cost += c
    rows.sort(key=lambda r: r["id"])
    with open(STUDY / "routing.ndjson", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    fam = {q["id"]: q["family"] for q in qs}
    acc = sum(r["router_family"] == fam[r["id"]] for r in rows) / len(rows)
    print(f"routed {len(rows)} queries, router accuracy (all) {acc:.3f}, "
          f"missing family {sum(r['router_family'] is None for r in rows)}, "
          f"missing tags {sum(r['tags'] is None for r in rows)}, cost ${cost:.3f}")


# ---------------------------------------------------------------- graph: typed sparse matrices


def cmd_graph(_):
    import numpy as np
    import scipy.sparse as sp
    docs = load_docs()
    idx = {d["id"]: i for i, d in enumerate(docs)}
    n = len(docs)
    ri = json.loads((ROOT / "reverse-index.json").read_text())
    trip = {t: defaultdict(float) for t in EDGE_TYPES}
    other = defaultdict(float)
    concept = {"principle", "pattern", "element", "theory", "strategy", "design", "product", "process",
               "method", "research-method"}

    def add(t, a, b, w):
        key = (a, b)
        trip[t][key] = max(trip[t][key], w)

    for tf, targets in ri["edges"].items():
        tk = FOLDER_KIND.get(tf)
        for ts, srcs in targets.items():
            t = idx.get(f"{tk}/{ts}")
            if t is None:
                continue
            for sf, lst in srcs.items():
                sk = FOLDER_KIND.get(sf)
                for e in lst:
                    s = idx.get(f"{sk}/{e['slug']}")
                    if s is None or s == t:
                        continue
                    w = MARKER.get(e.get("strength"), UNMARKED)
                    # every link, untyped, for G1
                    other[(s, t)] = max(other[(s, t)], 1.0)
                    other[(t, s)] = max(other[(t, s)], 1.0)
                    if tk == "claim" and sk in concept:
                        add("cites", s, t, w)        # page -> the claim it cites
                        add("cited_by", t, s, w)     # claim -> the page citing it
                    elif tk == "claim" and sk == "claim":
                        add("related", s, t, w)
                        add("related", t, s, w)
                    elif (tk == "learner-variable" and sk == "claim") or (tk == "claim" and sk == "learner-variable"):
                        add("learner_var", s, t, w)
                        add("learner_var", t, s, w)
                    elif tk == "pattern" and sk == "design":
                        add("patterns_used", s, t, 1.0)  # design -> pattern it uses
                        add("patterns_used", t, s, 1.0)  # pattern -> design using it
                    elif tk == "claim" and sk == "learner-variable":
                        pass
    mats = {}
    for t, d in list(trip.items()) + [("any", other)]:
        if d:
            ij = np.array(list(d.keys()), dtype=np.int64)
            v = np.array(list(d.values()), dtype=np.float32)
        else:
            ij = np.zeros((0, 2), dtype=np.int64)
            v = np.zeros(0, dtype=np.float32)
        # stored as row = from, col = to
        mats[t] = sp.coo_matrix((v, (ij[:, 0], ij[:, 1])), shape=(n, n)).tocsr()
        print(f"  {t}: {mats[t].nnz} directed edges")
    sp.save_npz(RUNS / "g-any.npz", mats.pop("any"))
    for t, m in mats.items():
        sp.save_npz(RUNS / f"g-{t}.npz", m)
    # situation rows -> page and claim indices, with their tags
    si = json.loads((ROOT / "situation-index.json").read_text())
    rows = []
    for r in si["rows"]:
        tags = set(r.get("tags") or []) | set(r.get("inferred_tags") or [])
        if not tags:
            continue
        folder, slug = r["page"].split("/", 1)
        targets = [idx.get(f"{FOLDER_KIND.get(folder)}/{slug}")]
        targets += [idx.get(f"claim/{c['id']}") for c in r.get("claims") or []]
        targets = [t for t in targets if t is not None]
        if targets:
            rows.append({"tags": sorted(tags), "targets": targets})
    (RUNS / "situation-rows.json").write_text(json.dumps(rows))
    print(f"graph for {n} pages; {len(rows)} tagged situation rows")


# ---------------------------------------------------------------- rank: S, K, and G features


def keyword_top(wiki, m, q, limit=TOP):
    terms = [t for t in m._tokens(q) if len(t) > 1]
    r = m._search_indexed(wiki, q, terms, " ".join(terms), None, limit)
    if r is None:
        r = m.tool_search(wiki, q, limit=50)
    return [x["id"] for x in r["results"]]


def situation_vector(n, rows, tags):
    """sit(v) = the best share of the query's tags any situation row pointing at v carries."""
    import numpy as np
    out = np.zeros(n, dtype=np.float32)
    qt = set(tags.values()) if tags else set()
    if not qt:
        return out
    for r in rows:
        share = len(qt & set(r["tags"])) / len(qt)
        if share > 0:
            for t in r["targets"]:
                if share > out[t]:
                    out[t] = share
    return out


def cmd_rank(_):
    import numpy as np
    import scipy.sparse as sp
    docs = load_docs()
    ids = [d["id"] for d in docs]
    n = len(ids)
    E = np.load(RUNS / "emb.npy")
    Q = np.load(RUNS / "qemb.npy")
    G = {t: sp.load_npz(RUNS / f"g-{t}.npz") for t in EDGE_TYPES}
    GT = {t: G[t].T.tocsr() for t in EDGE_TYPES}  # column form: GT @ x spreads x along from->to
    Gany = sp.load_npz(RUNS / "g-any.npz").T.tocsr()
    rows = json.loads((RUNS / "situation-rows.json").read_text())
    routing = {r["id"]: r for r in read_ndjson(STUDY / "routing.ndjson")}
    sys.path.insert(0, str(ROOT / "scripts"))
    import mcp_server as mcp
    wiki = mcp.Wiki(ROOT)
    idx = {p: i for i, p in enumerate(ids)}
    (RUNS / "feat").mkdir(exist_ok=True)
    out = {}
    for qi, q in enumerate(queries()):
        s = E @ Q[qi]
        order = np.argsort(-s)
        rec = {"S": [ids[i] for i in order[:TOP]]}
        rec["K"] = keyword_top(wiki, mcp, q["query"])
        sit = situation_vector(n, rows, (routing.get(q["id"]) or {}).get("tags"))
        for m_ in M_CHOICES:
            seeds = order[:m_]
            sv = np.zeros(n, dtype=np.float32)
            sv[seeds] = np.clip(s[seeds], 0, None)
            # G1: the seeds and their one-hop neighbours, by S
            neigh = set((Gany @ (sv > 0).astype(np.float32)).nonzero()[0].tolist())
            rec[f"G1-m{m_}"] = sorted(set(seeds.tolist()) | neigh, key=lambda i: -s[i])
            rec[f"G1-m{m_}"] = [ids[i] for i in rec[f"G1-m{m_}"][:TOP]]
            hop1 = [GT[t] @ sv for t in EDGE_TYPES]
            # the second hop starts from every page the first reached, carrying that page's S,
            # and counts half
            hit = np.zeros(n, dtype=bool)
            for f1 in hop1:
                hit |= f1 > 0
            reach = np.zeros(n, dtype=np.float32)
            reach[hit] = np.clip(s[hit], 0, None)
            hop2 = [f1 + 0.5 * (GT[t] @ reach) for f1, t in zip(hop1, EDGE_TYPES)]
            for h in HOPS:
                F = np.vstack(hop1 if h == 1 else hop2)
                tot = F.sum(0)
                # candidates: S's top 200, plus the 300 pages the expansion reaches most strongly,
                # plus every page a situation row points at with a match
                cand = set(order[:TOP].tolist())
                reached = np.nonzero(tot)[0]
                if len(reached):
                    cand |= set(reached[np.argsort(-tot[reached])[:300]].tolist())
                sits = np.nonzero(sit)[0]
                if len(sits):
                    cand |= set(sits[np.argsort(-sit[sits])[:300]].tolist())
                cand = np.array(sorted(cand))
                np.savez_compressed(RUNS / "feat" / f"{q['id']}-m{m_}-h{h}.npz", cand=cand,
                                    s=s[cand].astype(np.float32), F=F[:, cand].astype(np.float32),
                                    sit=sit[cand].astype(np.float32))
        out[q["id"]] = rec
        if (qi + 1) % 20 == 0:
            print(f"  ranked {qi + 1}", flush=True)
    (RUNS / "rankings.json").write_text(json.dumps(out))
    print(f"rankings and features for {len(out)} queries")


# ---------------------------------------------------------------- G2 scoring


class G2:
    """score = S + lam_e * sum_t w_t * F_t + lam_s * sit, each term normalised per query over
    the candidate set (S by min-max; each F_t and sit by its maximum)."""

    def __init__(self):
        import numpy as np
        self.np = np
        self.ids = [d["id"] for d in load_docs()]
        self.cache = {}

    def load(self, qid, m_, h):
        key = (qid, m_, h)
        if key not in self.cache:
            np = self.np
            z = np.load(RUNS / "feat" / f"{qid}-m{m_}-h{h}.npz")
            s = z["s"].astype("float64")
            s = (s - s.min()) / (s.max() - s.min() or 1)
            F = z["F"].astype("float64")
            F = F / np.where(F.max(1, keepdims=True) > 0, F.max(1, keepdims=True), 1)
            sit = z["sit"].astype("float64")
            sit = sit / (sit.max() or 1)
            self.cache[key] = (z["cand"], s, F, sit)
        return self.cache[key]

    def ranked(self, qid, p, depth=TOP):
        np = self.np
        cand, s, F, sit = self.load(qid, p["m"], p["hops"])
        sc = s + p["lam_e"] * (np.asarray(p["w"]) @ F) + p["lam_s"] * sit
        o = np.lexsort((cand, -sc))[:depth]
        return [self.ids[cand[i]] for i in o]


DEFAULT = {"m": 10, "hops": 1, "lam_e": 0.5, "lam_s": 0.5, "w": [1.0] * len(EDGE_TYPES)}


# ---------------------------------------------------------------- judging

def judgments(path=None):
    j = {}
    for r in read_ndjson(path or STUDY / "judgments.ndjson"):
        if r.get("grade") is not None:
            j[(r["query_id"], r["page"])] = r
    return j


def dedupe(lst):
    seen = set()
    return [p for p in lst if not (p in seen or seen.add(p))]


def answering(fam, pid):
    k = ANSWER_KINDS[fam]
    return k is None or pid.split("/", 1)[0] in k


def systems_for_pool(rank, qs, tuned=None):
    """Every system's top-50 for every query. Round 1: K, S, G1 at each m, G2 at each (m, hops)
    with default weights. Later rounds add the tuned systems."""
    g2 = G2()
    out = defaultdict(set)
    for q in qs:
        r = rank[q["id"]]
        lists = [r["K"], r["S"]] + [r[f"G1-m{m_}"] for m_ in M_CHOICES]
        for m_ in M_CHOICES:
            for h in HOPS:
                lists.append(g2.ranked(q["id"], {**DEFAULT, "m": m_, "hops": h}))
        if tuned:
            for fam_params in tuned.values():
                lists.append(g2.ranked(q["id"], fam_params["G2"]))
                lists.append(r[f"G1-m{fam_params['G1']['m']}"])
        for lst in lists:
            if RELINKED:  # every system is scored on its kind-filtered list, so judge that list's top 50
                lst = [p for p in lst if answering(q["family"], p)]
            for pid in lst[:POOL_DEPTH]:
                if answering(q["family"], pid):
                    out[q["id"]].add(pid)
            if tuned:
                # deviation (exploratory): judge each list's top 20 of the answering kinds, so the
                # kind-filtered metric in `score` rests on judged pages
                out[q["id"]].update([p for p in lst if answering(q["family"], p)][:FILTERED_DEPTH])
    return out


def cmd_pool(a):
    rank = json.loads((RUNS / "rankings.json").read_text())
    qs = queries()
    tuned = json.loads((STUDY / "params.json").read_text()) if a.round > 1 else None
    pool = systems_for_pool(rank, qs, tuned)
    done = judgments()
    todo = sorted((qid, p) for qid, ps in pool.items() for p in ps if (qid, p) not in done)
    random.Random(SEED + a.round).shuffle(todo)
    with open(RUNS / f"pool-{a.round}.ndjson", "w") as f:
        for qid, pid in todo:
            f.write(json.dumps({"query_id": qid, "page": pid}) + "\n")
    print(f"round {a.round}: {sum(len(v) for v in pool.values())} pooled pairs, {len(todo)} to judge")


def check_grade(txt):
    d = parse_json(txt)
    if not isinstance(d, dict):
        return None
    g = d.get("grade")
    if isinstance(g, str) and g.isdigit():
        g = int(g)
    if g not in (0, 1, 2, 3):
        return None
    di = d.get("direction")
    if di not in ("supports", "contradicts", "qualifies"):
        di = None
    return {"grade": g, "direction": di}


def judge_items(items, model, out_path, workers=int(os.environ.get("JUDGE_WORKERS", "8"))):
    docs = {d["id"]: d for d in load_docs()}
    qmap = {q["id"]: q for q in queries()}
    tpl = (PROMPTS / "judge.txt").read_text()
    total = [0.0]

    def one(it):
        d = docs[it["page"]]
        q = qmap[it["query_id"]]
        body = d["text"].split("\n", 3)[-1][:BODY_CHARS]
        p = (tpl.replace("{family}", q["family"]).replace("{query}", q["query"])
             .replace("{kind}", d["type"]).replace("{title}", d["title"]).replace("{text}", body)
             .replace("{{", "{").replace("}}", "}"))
        v, c = ask_json(model, p, check_grade, 1000)
        return it, v, c

    n = 0
    with open(out_path, "a") as f:
        for it, v, c in pmap(one, items, workers):
            total[0] += c
            rec = {"query_id": it["query_id"], "page": it["page"], "judge": model,
                   "grade": v["grade"] if v else None, "direction": v["direction"] if v else None}
            f.write(json.dumps(rec) + "\n")
            n += 1
            if n % 1000 == 0:
                f.flush()
                print(f"  {n}/{len(items)} judged, ${total[0]:.2f}", flush=True)
    return n, total[0]


def cmd_judge(a):
    items = read_ndjson(RUNS / f"pool-{a.round}.ndjson")
    seen = {(r["query_id"], r["page"]) for r in read_ndjson(STUDY / "judgments.ndjson")}
    items = [i for i in items if (i["query_id"], i["page"]) not in seen]
    n, cost = judge_items(items, PRIMARY_JUDGE, STUDY / "judgments.ndjson")
    print(f"round {a.round}: {n} judged by {PRIMARY_JUDGE}, cost ${cost:.2f}")


# ---------------------------------------------------------------- metrics


def grades_by_query():
    g = defaultdict(dict)
    for (qid, pid), r in judgments().items():
        g[qid][pid] = r
    return g


def ndcg(ranked, grades, k):
    top = ranked[:k]
    dcg = sum((2 ** grades.get(p, 0) - 1) / math.log2(i + 2) for i, p in enumerate(top))
    ideal = sorted(grades.values(), reverse=True)[:k]
    idcg = sum((2 ** g - 1) / math.log2(i + 2) for i, g in enumerate(ideal))
    return dcg / idcg if idcg else None


def metric(fam, ranked, judged):
    """The family's primary metric; None when the query has no relevant page of an answering kind."""
    gr = {p: r["grade"] for p, r in judged.items() if answering(fam, p)}
    if not any(g >= 2 for g in gr.values()):
        return None
    if fam == "B":
        top = set(ranked[:50])
        sup = {p for p, r in judged.items() if answering(fam, p) and r["grade"] >= 2 and r["direction"] == "supports"}
        con = {p for p, r in judged.items() if answering(fam, p) and r["grade"] >= 2
               and r["direction"] in ("contradicts", "qualifies")}
        rel = {p for p, g in gr.items() if g >= 2}
        parts = [len(top & x) / len(x) for x in (sup, con) if x]
        if not parts:  # relevant but no direction recorded: plain recall
            return len(top & rel) / len(rel)
        return sum(parts) / len(parts)
    return ndcg(ranked, gr, 20 if fam == "C" else 10)


# ---------------------------------------------------------------- tune


def coord_ascent(score_fn, start):
    """Coordinate ascent over the pre-registered grid, from a fixed start, until no single
    coordinate change improves the tune metric. Ties keep the current value."""
    p = json.loads(json.dumps(start))
    best = score_fn(p)
    coords = ["m", "hops", "lam_e", "lam_s"] + [("w", i) for i in range(len(EDGE_TYPES))]
    choices = {"m": M_CHOICES, "hops": HOPS, "lam_e": GRID, "lam_s": GRID}
    improved = True
    while improved:
        improved = False
        for c in coords:
            vals = W_CHOICES if isinstance(c, tuple) else choices[c]
            for v in vals:
                q = json.loads(json.dumps(p))
                if isinstance(c, tuple):
                    q["w"][c[1]] = v
                else:
                    q[c] = v
                sc = score_fn(q)
                if sc > best + 1e-9:
                    best, p, improved = sc, q, True
    return p, best


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def cmd_tune(_):
    rank = json.loads((RUNS / "rankings.json").read_text())
    grades = grades_by_query()
    g2 = G2()
    qs = queries()
    routing = {r["id"]: r for r in read_ndjson(STUDY / "routing.ndjson")}

    def flt(q, lst):
        return routed_filter(q, lst, routing) if RELINKED else lst
    out = {}
    for fam in "ABCD":
        tune = [q for q in qs if q["family"] == fam and q["split"] == "tune"]
        s_score = mean(metric(fam, flt(q, rank[q["id"]]["S"]), grades[q["id"]]) for q in tune)
        g1 = {m_: mean(metric(fam, flt(q, dedupe(rank[q["id"]][f"G1-m{m_}"] + rank[q["id"]]["S"])), grades[q["id"]])
                       for q in tune) for m_ in M_CHOICES}
        best_m = max(M_CHOICES, key=lambda m_: (g1[m_] or 0, -m_))

        def f(p):
            return mean(metric(fam, flt(q, g2.ranked(q["id"], p)), grades[q["id"]]) for q in tune) or 0

        # two fixed starts; the better end point is kept
        cands = [coord_ascent(f, DEFAULT),
                 coord_ascent(f, {"m": 10, "hops": 1, "lam_e": 0.0, "lam_s": 0.0, "w": [0.5] * len(EDGE_TYPES)})]
        p, sc = max(cands, key=lambda x: x[1])
        out[fam] = {"G1": {"m": best_m, "tune": g1[best_m]}, "G2": p, "G2_tune": sc, "S_tune": s_score}
        print(fam, json.dumps(out[fam]), flush=True)
    (STUDY / "params.json").write_text(json.dumps(out, indent=1) + "\n")


# ---------------------------------------------------------------- score


def bootstrap_means(diffs, n=10000, seed=SEED):
    rng = random.Random(seed)
    k = len(diffs)
    return sorted(sum(diffs[rng.randrange(k)] for _ in range(k)) / k for _ in range(n))


def routed_filter(q, lst, routing):
    """RELINKED: keep only the kinds the query's ROUTED family asks for, as a deployed search would
    (it does not know the true family)."""
    rf = (routing.get(q["id"]) or {}).get("router_family") or "C"
    return [p for p in lst if answering(rf, p)]


def system_lists(q, rank, params, routing, g2):
    fam = q["family"]
    r = rank[q["id"]]
    rf = routing.get(q["id"], {}).get("router_family") or "C"
    out = {"K": r["K"], "S": r["S"],
           "G1": dedupe(r[f"G1-m{params[fam]['G1']['m']}"] + r["S"]),
           "G2": g2.ranked(q["id"], params[fam]["G2"]),
           "G2-route": g2.ranked(q["id"], params[rf]["G2"])}
    if RELINKED:
        out = {k: routed_filter(q, v, routing) for k, v in out.items()}
        out["S-unfiltered"] = r["S"]
    return out


def cmd_score(_):
    rank = json.loads((RUNS / "rankings.json").read_text())
    params = json.loads((STUDY / "params.json").read_text())
    routing = {r["id"]: r for r in read_ndjson(STUDY / "routing.ndjson")}
    grades = grades_by_query()
    g2 = G2()
    qs = queries()
    res = {"families": {}, "judged_pairs": len(judgments())}
    tests = []
    for fam in "ABCD":
        famres = {}
        for split in ("tune", "test"):
            sub = [q for q in qs if q["family"] == fam and q["split"] == split]
            per = defaultdict(dict)
            for q in sub:
                for name, lst in system_lists(q, rank, params, routing, g2).items():
                    v = metric(fam, lst, grades[q["id"]])
                    if v is not None:
                        per[name][q["id"]] = v
            famres[split] = {"queries_with_relevant": len(per.get("S", {})), "queries": len(sub),
                             "mean": {k: round(mean(v.values()), 4) for k, v in per.items()},
                             "by_phrasing": {ph: {k: round(mean(v[q["id"]] for q in sub
                                                               if q["phrasing"] == ph and q["id"] in v) or 0, 4)
                                                  for k, v in per.items()} for ph in ("named", "described")}}
            if split == "test":
                famres["_per"] = per
        per = famres.pop("_per")
        comps = {}
        pairs_ = [("G2-route", "S"), ("G2", "S"), ("G2", "G1"), ("G1", "S"),
                  ("S", "K"), ("G2-route", "K"), ("G2", "K")]
        if RELINKED:
            pairs_ += [("S", "S-unfiltered"), ("G2-route", "S-unfiltered")]
        for a_, b_ in pairs_:
            common = sorted(set(per[a_]) & set(per[b_]))
            d = [per[a_][x] - per[b_][x] for x in common]
            bm = bootstrap_means(d) if d else []
            comps[f"{a_} - {b_}"] = {"mean_diff": round(mean(d), 4) if d else None, "queries": len(d),
                                     "ci95": [round(bm[249], 4), round(bm[9749], 4)] if d else None,
                                     "p_one_sided": round(sum(x <= 0 for x in bm) / len(bm), 4) if d else None,
                                     "_boot": bm}
        famres["comparisons"] = comps
        if fam in ("A", "D") and not RELINKED:
            # EXPLORATORY, not pre-registered: each ranking keeps only the kinds the family asks
            # for, as a search that knows the user wants designs or patterns would. Never decides.
            fper = defaultdict(dict)
            for q in [q for q in qs if q["family"] == fam and q["split"] == "test"]:
                for name, lst in system_lists(q, rank, params, routing, g2).items():
                    v = metric(fam, [p for p in lst if answering(fam, p)], grades[q["id"]])
                    if v is not None:
                        fper[name][q["id"]] = v
            fc = {}
            for a_, b_ in (("G2-route", "S"), ("G2", "S"), ("S", "K")):
                common = sorted(set(fper[a_]) & set(fper[b_]))
                d = [fper[a_][x] - fper[b_][x] for x in common]
                bm = bootstrap_means(d) if d else []
                fc[f"{a_} - {b_}"] = {"mean_diff": round(mean(d), 4) if d else None, "queries": len(d),
                                      "ci95": [round(bm[249], 4), round(bm[9749], 4)] if d else None}
            famres["exploratory_kind_filtered"] = {
                "mean": {k: round(mean(v.values()), 4) for k, v in fper.items()}, "comparisons": fc}
        famres["testable"] = famres["test"]["queries_with_relevant"] >= 10
        res["families"][fam] = famres
        if famres["testable"]:
            tests.append(fam)
    if RELINKED:
        # the re-test's five confirmatory comparisons (its PREREGISTRATION.md), Holm across all five,
        # one-sided at 0.025; C is reported and decides nothing
        hyp = HYPOTHESES or ([(f_, "G2-route - S") for f_ in ("A", "B", "D")]
                             + [(f_, "S - S-unfiltered") for f_ in ("A", "D")])
        hyp = [h for h in hyp if h[0] in tests]
        order = sorted(hyp, key=lambda h: res["families"][h[0]]["comparisons"][h[1]]["p_one_sided"])
        still = True
        res["confirmatory"] = []
        for r_, (fam, comp) in enumerate(order):
            c = res["families"][fam]["comparisons"][comp]
            alpha = 0.025 / (len(order) - r_)
            bm = c["_boot"]
            lo = bm[max(0, int(alpha * len(bm)) - 1)]
            ok = still and lo > 0
            still = still and ok
            res["confirmatory"].append({"family": fam, "comparison": comp, "mean_diff": c["mean_diff"],
                                        "ci95": c["ci95"], "p_one_sided": c["p_one_sided"],
                                        "holm_alpha_one_sided": round(alpha, 5), "holm_lower": round(lo, 4),
                                        "decision": "supported" if ok else "not supported"})
        for fam in "ABCD":
            res["families"][fam]["decision"] = "see confirmatory" if res["families"][fam]["testable"] else "not testable"
            for c in res["families"][fam]["comparisons"].values():
                c.pop("_boot", None)
        fam_of = {q["id"]: q["family"] for q in qs}
        test_ids = [q["id"] for q in qs if q["split"] == "test"]
        res["router_accuracy_test"] = round(sum(routing[i]["router_family"] == fam_of[i] for i in test_ids)
                                            / len(test_ids), 4)
        res["params"] = params
        (STUDY / "results.json").write_text(json.dumps(res, indent=1) + "\n")
        for h in res["confirmatory"]:
            print(json.dumps(h))
        return
    # Holm across the testable families, on the confirmatory comparison, one-sided at 0.025
    # (the lower end of a two-sided 95% interval).
    order = sorted(tests, key=lambda f_: res["families"][f_]["comparisons"]["G2-route - S"]["p_one_sided"])
    m_ = len(order)
    still = True
    for r_, fam in enumerate(order):
        c = res["families"][fam]["comparisons"]["G2-route - S"]
        alpha = 0.025 / (m_ - r_)
        bm = c["_boot"]
        lo = bm[max(0, int(alpha * len(bm)) - 1)]
        c["holm_alpha_one_sided"] = round(alpha, 5)
        c["holm_lower"] = round(lo, 4)
        ok = still and lo > 0
        res["families"][fam]["decision"] = "recommended" if ok else "not recommended"
        if not ok:
            still = False
    for fam in "ABCD":
        if not res["families"][fam]["testable"]:
            res["families"][fam]["decision"] = "not testable"
        for c in res["families"][fam]["comparisons"].values():
            c.pop("_boot", None)
    fam_of = {q["id"]: q["family"] for q in qs}
    test_ids = [q["id"] for q in qs if q["split"] == "test"]
    res["router_accuracy_test"] = round(sum(routing[i]["router_family"] == fam_of[i] for i in test_ids)
                                        / len(test_ids), 4)
    res["params"] = params
    (STUDY / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    for fam in "ABCD":
        f_ = res["families"][fam]
        print(fam, f_["decision"], json.dumps(f_["test"]["mean"]),
              json.dumps(f_["comparisons"]["G2-route - S"]))


# ---------------------------------------------------------------- second judge


def found_by(q, rank, params, routing, g2):
    lists = system_lists(q, rank, params, routing, g2)
    s50 = set(lists["S"][:50])
    out = {}
    for name in ("G1", "G2", "G2-route", "K"):
        for p in lists[name][:50]:
            if p not in s50:
                out.setdefault(p, name)
    for p in s50:
        out[p] = "S"
    return out


def cmd_agree(_):
    prim = [r for r in read_ndjson(STUDY / "judgments.ndjson") if r["grade"] is not None]
    if RELINKED:  # the re-test samples only the pairs it judged, not those carried over from the first study
        old = {(r["query_id"], r["page"]) for r in read_ndjson(ROOT / CARRIED_FROM)}
        prim = [r for r in prim if (r["query_id"], r["page"]) not in old]
    rng = random.Random(SEED)
    sample = [r for r in prim if rng.random() < 0.15]
    have = {(r["query_id"], r["page"]) for r in read_ndjson(STUDY / "judgments-second.ndjson")}
    todo = [r for r in sample if (r["query_id"], r["page"]) not in have]
    n, cost = judge_items(todo, SECOND_JUDGE, STUDY / "judgments-second.ndjson")
    sec = {(r["query_id"], r["page"]): r for r in read_ndjson(STUDY / "judgments-second.ndjson")
           if r["grade"] is not None}
    p = {(r["query_id"], r["page"]): r for r in prim}
    rank = json.loads((RUNS / "rankings.json").read_text())
    params = json.loads((STUDY / "params.json").read_text())
    routing = {r["id"]: r for r in read_ndjson(STUDY / "routing.ndjson")}
    g2 = G2()
    qmap = {q["id"]: q for q in queries()}
    fb = {qid: found_by(qmap[qid], rank, params, routing, g2) for qid in qmap}
    groups = defaultdict(list)
    fams = defaultdict(list)
    for k, r in sec.items():
        if k not in p:
            continue
        pair = (p[k]["grade"], r["grade"])
        groups["all"].append(pair)
        groups[f"found by {fb[k[0]].get(k[1], 'pool only')}"].append(pair)
        fams[qmap[k[0]]["family"]].append(pair)
    out = {"second_judge": SECOND_JUDGE, "new": n, "cost_usd": round(cost, 3),
           "by_found": {g: agreement(v) for g, v in groups.items()},
           "by_family": {f_: agreement(v) for f_, v in fams.items()}}
    (STUDY / "agreement.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def agreement(pairs):
    import numpy as np
    if not pairs:
        return {}
    a = np.array(pairs)
    O = np.zeros((4, 4))
    for x, y in a:
        O[x, y] += 1
    W = np.array([[(i - j) ** 2 / 9 for j in range(4)] for i in range(4)])
    E = np.outer(O.sum(1), O.sum(0)) / O.sum()
    kappa = 1 - (W * O).sum() / (W * E).sum() if (W * E).sum() else None
    rel = ((a[:, 0] >= 2) == (a[:, 1] >= 2)).mean()
    return {"n": int(len(a)), "quadratic_weighted_kappa": round(float(kappa), 3) if kappa is not None else None,
            "exact": round(float((a[:, 0] == a[:, 1]).mean()), 3),
            "relevant_cut_agreement": round(float(rel), 3)}


# ---------------------------------------------------------------- marker check (partial check 2)


def cmd_marker_check(_):
    """For pages only G2 found (in its top 50, not in S's), the primary judge's grade by whether
    the page was reached through a marked (+/-/~ with S/M/W) claim edge or only an unmarked link."""
    import numpy as np
    import scipy.sparse as sp
    rank = json.loads((RUNS / "rankings.json").read_text())
    params = json.loads((STUDY / "params.json").read_text())
    grades = grades_by_query()
    g2 = G2()
    ids = [d["id"] for d in load_docs()]
    idx = {p: i for i, p in enumerate(ids)}
    E = np.load(RUNS / "emb.npy")
    Q = np.load(RUNS / "qemb.npy")
    marked = {}
    for t in ("cites", "cited_by", "related", "learner_var"):
        G = sp.load_npz(RUNS / f"g-{t}.npz")
        marked[t] = G
    out = defaultdict(list)
    for qi, q in enumerate(queries()):
        p = params[q["family"]]["G2"]
        s = E @ Q[qi]
        seeds = np.argsort(-s)[:p["m"]]
        s50 = set(rank[q["id"]]["S"][:50])
        for pid in g2.ranked(q["id"], p)[:50]:
            if pid in s50 or pid not in grades[q["id"]]:
                continue
            j = idx[pid]
            w = max((float(marked[t][seeds, :][:, j].max()) for t in marked), default=0.0)
            key = "marked edge" if w > UNMARKED + 1e-6 else "unmarked or other"
            out[key].append(grades[q["id"]][pid]["grade"])
    res = {k: {"n": len(v), "mean_grade": round(sum(v) / len(v), 3),
               "share_relevant": round(sum(g >= 2 for g in v) / len(v), 3)} for k, v in out.items() if v}
    (STUDY / "marker-check.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


# ---------------------------------------------------------------- answers (secondary)


def pack(lst, docs):
    out, used = [], 0
    for pid in lst:
        d = docs[pid]
        block = f"[{pid}] {d['title']} ({d['type']})\n{d['text'].split(chr(10), 3)[-1]}\n"
        cost = len(block) / CHARS_PER_TOKEN
        if used + cost > ANSWER_TOKENS:
            break
        out.append(block)
        used += cost
    return "\n".join(out), round(used)


def check_better(txt):
    d = parse_json(txt)
    if not isinstance(d, dict):
        return None
    b = d.get("better")
    if b in (1, 2, "1", "2"):
        return int(b)
    if b == "tie":
        return 0
    return None


def cmd_answers(_):
    rank = json.loads((RUNS / "rankings.json").read_text())
    params = json.loads((STUDY / "params.json").read_text())
    routing = {r["id"]: r for r in read_ndjson(STUDY / "routing.ndjson")}
    docs = {d["id"]: d for d in load_docs()}
    g2 = G2()
    atpl = (PROMPTS / "answer.txt").read_text()
    jtpl = (PROMPTS / "answer-judge.txt").read_text()
    test = [q for q in queries() if q["split"] == "test"]
    ans_path = STUDY / "answers.ndjson"
    have = {(r["query_id"], r["system"]): r for r in read_ndjson(ans_path)}
    jobs = []
    for q in test:
        lists = system_lists(q, rank, params, routing, g2)
        for name in ("S", "G2", "G2-route"):
            if (q["id"], name) not in have:
                jobs.append((q, name, lists[name]))

    def write_answer(job):
        q, name, lst = job
        ctx, toks = pack(lst, docs)
        txt, c = chat(ANSWER_MODEL, atpl.replace("{query}", q["query"]).replace("{pages}", ctx), 1500)
        return {"query_id": q["id"], "system": name, "context_tokens": toks, "answer": txt, "cost": c}

    cost = 0.0
    with open(ans_path, "a") as f:
        for r in pmap(write_answer, jobs, 6):
            f.write(json.dumps(r) + "\n")
            cost += r["cost"]
    print(f"answers written, cost ${cost:.2f}")
    answers = {(r["query_id"], r["system"]): r for r in read_ndjson(ans_path)}
    jpath = STUDY / "answer-judgments.ndjson"
    jhave = {(r["query_id"], r["pair"], r["order"]) for r in read_ndjson(jpath)}
    jobs = []
    for q in test:
        for other in ("G2", "G2-route"):
            a, b = answers.get((q["id"], "S")), answers.get((q["id"], other))
            if not a or not b or not a["answer"] or not b["answer"]:
                continue
            for order in ("S-first", "S-second"):
                if (q["id"], f"S vs {other}", order) not in jhave:
                    jobs.append((q, other, order, a["answer"], b["answer"]))

    def judge(job):
        q, other, order, sa, oa = job
        x, y = (sa, oa) if order == "S-first" else (oa, sa)
        p = (jtpl.replace("{family}", q["family"]).replace("{query}", q["query"])
             .replace("{a}", x).replace("{b}", y).replace("{{", "{").replace("}}", "}"))
        v, c = ask_json(ANSWER_JUDGE, p, check_better, 4000)
        winner = None
        if v is not None:
            winner = "tie" if v == 0 else (("S" if v == 1 else other) if order == "S-first"
                                           else (other if v == 1 else "S"))
        return {"query_id": q["id"], "pair": f"S vs {other}", "order": order, "winner": winner, "cost": c}

    with open(jpath, "a") as f:
        for r in pmap(judge, jobs, 6):
            f.write(json.dumps(r) + "\n")
    rows = read_ndjson(jpath)
    by = defaultdict(dict)
    for r in rows:
        by[(r["query_id"], r["pair"])][r["order"]] = r["winner"]
    summary = {}
    fam_of = {q["id"]: q["family"] for q in test}
    for pair in ("S vs G2", "S vs G2-route"):
        other = pair.split(" vs ")[1]
        for fam in ("all", "A", "B", "C", "D"):
            scores = []
            for (qid, pr), o in by.items():
                if pr != pair or (fam != "all" and fam_of[qid] != fam):
                    continue
                w1, w2 = o.get("S-first"), o.get("S-second")
                if w1 is None or w2 is None:
                    continue
                scores.append(1 if (w1 == w2 == other) else -1 if (w1 == w2 == "S") else 0)
            if scores:
                bm = bootstrap_means(scores)
                summary[f"{pair} / {fam}"] = {
                    "n": len(scores), "other_wins": scores.count(1), "S_wins": scores.count(-1),
                    "ties": scores.count(0), "net_win_rate": round(mean(scores), 3),
                    "ci95": [round(bm[249], 3), round(bm[9749], 3)]}
    toks = defaultdict(list)
    for (qid, name), r in answers.items():
        toks[name].append(r["context_tokens"])
    summary["mean_context_tokens"] = {k: round(sum(v) / len(v)) for k, v in toks.items()}
    (STUDY / "answers-summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


# ---------------------------------------------------------------- embed (the re-test builds its own)


def cmd_embed(_):
    """Page text exactly as study 1 builds it (search_signals.cmd_docs), every page and query embedded with
    qwen3-embedding-8b through the API, and the wiki's link state recorded in wiki-state.json."""
    import numpy as np
    sys.path.insert(0, str(ROOT / "scripts"))
    import search_signals as ss
    RUNS.mkdir(parents=True, exist_ok=True)
    ss.RUNS = RUNS
    ss.cmd_docs(None)
    docs = load_docs()
    t0 = time.time()
    v = ss.embed_api([d["text"] for d in docs])
    np.save(RUNS / "emb.npy", v.astype("float32"))
    qv = ss.embed_api([q["query"] for q in queries()], query=True)
    np.save(RUNS / "qemb.npy", np.asarray(qv, dtype="float32"))
    meta = {"model": ss.API_MODEL, "pages": len(docs), "seconds": round(time.time() - t0),
            "cost_usd": round(getattr(ss.embed_api, "cost", 0.0), 4)}
    (RUNS / "emb.json").write_text(json.dumps(meta))
    linked = 0
    for f in (ROOT / "designs").glob("*.md"):
        t = f.read_text(encoding="utf-8", errors="replace")
        if "## Patterns Used" in t and "../patterns/" in t.split("## Patterns Used", 1)[1].split("\n## ")[0]:
            linked += 1
    state = {"pages": len(docs), "patterns": sum(1 for d in docs if d["type"] == "pattern"),
             "designs": sum(1 for d in docs if d["type"] == "design"), "designs_linking_a_pattern": linked}
    (STUDY / "wiki-state.json").write_text(json.dumps(state, indent=1) + "\n")
    print(meta, state)


# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("draw", cmd_draw), ("embed", cmd_embed), ("route", cmd_route), ("graph", cmd_graph), ("rank", cmd_rank),
                     ("judge", cmd_judge), ("tune", cmd_tune), ("score", cmd_score), ("agree", cmd_agree),
                     ("marker-check", cmd_marker_check), ("answers", cmd_answers)):
        sp_ = sub.add_parser(name)
        sp_.set_defaults(fn=fn)
        if name == "judge":
            sp_.add_argument("--round", type=int, required=True)
    pp = sub.add_parser("pool")
    pp.add_argument("--round", type=int, required=True)
    pp.set_defaults(fn=cmd_pool)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
