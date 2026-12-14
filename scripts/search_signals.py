#!/usr/bin/env python3
"""
search_signals.py: does a block-model (graphon) term improve wiki search over S + T?

This runs the study pre-registered in eval/search/signals/PREREGISTRATION.md. It
tests the formula score(v|q) = a*S + b*T + g*H on the wiki's own pages:

    S  cosine similarity of query and page embeddings
    T  personalized PageRank over marker-weighted links, seeded by S's top 10
    H  the histogram graphon of a block model fitted to the link graph, from the same seeds
    K  the MCP server's current keyword search, as the baseline

The large intermediate files (page texts, embeddings, graph, block fit, rankings) go to
eval/runs/search-signals/, which git ignores. The committed record is in
eval/search/signals/: the queries, the pre-registration, the judgments, the run
configuration and the results.

    python3 scripts/search_signals.py docs                 # page texts
    python3 scripts/search_signals.py embed --model local  # or --model api
    python3 scripts/search_signals.py graph                # link graph + block fit (k by held-out edges)
    python3 scripts/search_signals.py rank                 # every signal's top pages per query
    python3 scripts/search_signals.py pool --round 1       # pages to judge, shuffled, no system named
    python3 scripts/search_signals.py judge --round 1      # graded 0-3 by the primary judge
    python3 scripts/search_signals.py agree                # second judge on a seeded 15% sample
    python3 scripts/search_signals.py choose-embedding     # local vs api on tune, S alone
    python3 scripts/search_signals.py tune                 # weights on tune
    python3 scripts/search_signals.py score                # test split, paired bootstrap, decision

Needs numpy, scipy and scikit-learn. The local embedding also needs sentence-transformers.
Use a virtualenv: the rest of the repo needs none of them.
"""
import argparse
import hashlib
import json
import os
import random
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDY = ROOT / "eval" / "search" / "signals"
RUNS = ROOT / "eval" / "runs" / "search-signals"
QUERIES = STUDY / "queries.ndjson"
SEED = 20261213

LOCAL_MODEL = "BAAI/bge-base-en-v1.5"
API_MODEL = "qwen/qwen3-embedding-8b"
PRIMARY_JUDGE = "openai/gpt-5.6-luna"
SECOND_JUDGE = "z-ai/glm-5.3-flash"
MARKER_WEIGHT = {"S": 3.0, "M": 2.0, "W": 1.0}
RESTART = 0.15
SEEDS = 10
TOP = 200
POOL_DEPTH = 20
K_CHOICES = (50, 100, 200, 400)
BODY_CHARS = 1500


def queries():
    return [json.loads(l) for l in QUERIES.read_text().splitlines() if l.strip()]


def read_ndjson(p):
    p = Path(p)
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


# ---------------------------------------------------------------- docs

FM = re.compile(r"^---\n.*?\n---\n", re.S)


def page_body(path):
    text = (ROOT / path).read_text(encoding="utf-8", errors="replace")
    text = FM.sub("", text, count=1)
    lines = [l for l in text.splitlines() if not l.startswith("# ") and not l.startswith(">")
             and not l.strip().startswith("<!--")]
    body = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", "\n".join(lines))
    body = re.sub(r"\s+", " ", body).strip()
    return body[:BODY_CHARS]


def cmd_docs(_):
    RUNS.mkdir(parents=True, exist_ok=True)
    out = []
    for shard in sorted((ROOT / "wiki-index").glob("*/*.ndjson")):
        for r in read_ndjson(shard):
            pid = f"{r['type']}/{r['id']}"
            body = page_body(r["path"])
            text = f"{r.get('title') or r['id']}\n{r['type']}\n{r.get('description') or ''}\n{body}"
            out.append({"id": pid, "path": r["path"], "title": r.get("title") or r["id"],
                        "type": r["type"], "description": r.get("description") or "", "text": text})
    out.sort(key=lambda r: r["id"])
    with open(RUNS / "docs.ndjson", "w") as f:
        for r in out:
            f.write(json.dumps(r) + "\n")
    print(f"{len(out)} pages -> {RUNS / 'docs.ndjson'}")


def load_docs():
    return read_ndjson(RUNS / "docs.ndjson")


# ---------------------------------------------------------------- embeddings

def hosted(model, texts, workers=6, batch=32):
    """Embed through OpenRouter's embeddings endpoint, in parallel batches, in order."""
    import numpy as np
    import requests
    from concurrent.futures import ThreadPoolExecutor
    key = os.environ["OPENROUTER_API_KEY"]
    chunks = [texts[i:i + batch] for i in range(0, len(texts), batch)]
    cost = [0.0]
    done = [0]

    holder = {}

    def one(ci):
        chunk = chunks[ci]
        r = None
        for attempt in range(8):
            try:
                r = requests.post("https://openrouter.ai/api/v1/embeddings",
                                  headers={"Authorization": f"Bearer {key}"},
                                  json={"model": model, "input": chunk}, timeout=180)
                if r.status_code == 200:
                    d = r.json()
                    if "data" in d and len(d["data"]) == len(chunk):
                        rows = np.asarray([e["embedding"] for e in sorted(d["data"], key=lambda e: e["index"])],
                                          dtype="float32")
                        if "v" not in holder:
                            holder["v"] = np.zeros((len(texts), rows.shape[1]), dtype="float32")
                        holder["v"][ci * batch: ci * batch + len(chunk)] = rows
                        cost[0] += float((d.get("usage") or {}).get("cost") or 0)
                        done[0] += 1
                        if done[0] % 200 == 0:
                            print(f"  {done[0]}/{len(chunks)} batches, ${cost[0]:.4f}", flush=True)
                        return
            except Exception:
                pass
            time.sleep(5 * (attempt + 1))
        raise SystemExit(f"embedding API failed: {r.status_code if r is not None else '-'} "
                         f"{r.text[:300] if r is not None else ''}")

    import threading
    first = threading.Lock()
    with first:
        one(0)  # sizes the array before the threads start writing into it
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, range(1, len(chunks))))
    v = holder["v"]
    v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-12
    return v, cost[0]


BGE_QUERY = "Represent this sentence for searching relevant passages: "
QWEN_QUERY = "Instruct: Given a learning-design question, retrieve wiki pages that answer it\nQuery: "


def bge_truncate(texts, limit=510):
    """What sentence-transformers does at max_seq_length 512: keep the first 510 word
    pieces (plus [CLS] and [SEP]). The hosted copy refuses longer input instead."""
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(LOCAL_MODEL)
    out = []
    for i in range(0, len(texts), 2000):
        ids = tok(texts[i:i + 2000], add_special_tokens=False, truncation=True, max_length=limit)["input_ids"]
        out += [tok.decode(x) for x in ids]
    return out


def embed_local(texts, query=False):
    """bge-base-en-v1.5 on this container's CPU."""
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(LOCAL_MODEL, device="cpu")
    m.max_seq_length = 512
    if query:
        texts = [BGE_QUERY + t for t in texts]
    embed_local.cost = 0.0
    return m.encode(texts, batch_size=32, normalize_embeddings=True, show_progress_bar=not query)


def embed_local_hosted(texts, query=False):
    """The same bge-base-en-v1.5 weights, served by OpenRouter, after the same 512-token
    truncation. Checked against embed_local before use (DEVIATIONS.md)."""
    if query:
        texts = [BGE_QUERY + t for t in texts]
    v, embed_local_hosted.cost = hosted("baai/bge-base-en-v1.5", bge_truncate(texts))
    return v


def embed_api(texts, query=False):
    if query:
        texts = [QWEN_QUERY + t for t in texts]
    v, embed_api.cost = hosted(API_MODEL, texts, batch=32)
    return v


def cmd_embed(a):
    import numpy as np
    docs = load_docs()
    fn = {"local": embed_local_hosted if a.hosted else embed_local, "api": embed_api}[a.model]
    t0 = time.time()
    v = fn([d["text"] for d in docs])
    secs = time.time() - t0
    doc_cost = getattr(fn, "cost", 0.0)
    np.save(RUNS / f"emb-{a.model}.npy", v.astype("float32"))
    qv = fn([q["query"] for q in queries()], query=True)
    np.save(RUNS / f"qemb-{a.model}.npy", np.asarray(qv, dtype="float32"))
    meta = {"model": LOCAL_MODEL if a.model == "local" else API_MODEL, "pages": len(docs),
            "seconds": round(secs), "cost_usd": round(doc_cost, 4),
            "where": ("OpenRouter-hosted copy of the same weights" if a.hosted else "4-core CPU, this container")
                     if a.model == "local" else "OpenRouter API"}
    (RUNS / f"emb-{a.model}.json").write_text(json.dumps(meta, indent=1))
    print(meta)


# ---------------------------------------------------------------- graph and block model

def cmd_graph(_):
    import numpy as np
    import scipy.sparse as sp
    from scipy.sparse.linalg import eigsh
    from sklearn.cluster import KMeans
    docs = load_docs()
    idx = {d["id"]: i for i, d in enumerate(docs)}
    folder_kind = json.loads((ROOT / "reverse-index.json").read_text())
    kinds, edges = folder_kind["kinds"], folder_kind["edges"]
    w = defaultdict(float)
    for tf, targets in edges.items():
        for ts, srcs in targets.items():
            t = idx.get(f"{kinds[tf]}/{ts}")
            if t is None:
                continue
            for sf, lst in srcs.items():
                for e in lst:
                    s = idx.get(f"{kinds.get(sf, sf)}/{e['slug']}")
                    if s is None or s == t:
                        continue
                    key = (min(s, t), max(s, t))
                    w[key] = max(w[key], MARKER_WEIGHT.get(e.get("strength"), 1.0))
    n = len(docs)
    pairs = np.array(list(w.keys()), dtype=np.int64)
    vals = np.array(list(w.values()), dtype=np.float32)
    np.savez(RUNS / "graph.npz", pairs=pairs, vals=vals, n=n)
    print(f"graph: {n} pages, {len(pairs)} undirected edges")

    # Block model: hold out 10% of edges, fit on the rest, choose k by held-out log-likelihood.
    rng = np.random.default_rng(SEED)
    hold = rng.random(len(pairs)) < 0.10
    train = pairs[~hold]

    def spectral(edge_pairs, kmax):
        A = sp.coo_matrix((np.ones(len(edge_pairs)), (edge_pairs[:, 0], edge_pairs[:, 1])), shape=(n, n))
        A = (A + A.T).tocsr()
        deg = np.asarray(A.sum(1)).ravel()
        tau = deg.mean()  # regularised spectral clustering (Qin & Rohe 2013)
        d = 1.0 / np.sqrt(deg + tau)
        L = sp.diags(d) @ A @ sp.diags(d)
        vals_, vecs = eigsh(L, k=kmax, which="LA")
        X = vecs[:, np.argsort(-vals_)]
        X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-12
        return X

    def fit_blocks(X, k, edge_pairs):
        z = KMeans(n_clusters=k, n_init=3, random_state=SEED).fit_predict(X[:, :k])
        sizes = np.bincount(z, minlength=k).astype(float)
        E = np.zeros((k, k))
        np.add.at(E, (z[edge_pairs[:, 0]], z[edge_pairs[:, 1]]), 1)
        E = E + E.T - np.diag(np.diag(E))
        denom = np.outer(sizes, sizes) - np.diag(sizes)  # pairs within a block: n(n-1)
        denom[denom <= 0] = 1
        omega = E / denom
        return z, omega

    X = spectral(train, max(K_CHOICES))
    held_neg = rng.integers(0, n, size=(len(pairs[hold]), 2))  # equal number of random non-pairs
    report = {}
    for k in K_CHOICES:
        z, om = fit_blocks(X, k, train)
        eps = 1e-9
        pos = om[z[pairs[hold][:, 0]], z[pairs[hold][:, 1]]].clip(eps, 1 - eps)
        neg = om[z[held_neg[:, 0]], z[held_neg[:, 1]]].clip(eps, 1 - eps)
        ll = float(np.log(pos).sum() + np.log(1 - neg).sum())
        report[k] = ll
        print(f"  k={k}: held-out log-likelihood {ll:,.0f}")
    best = max(report, key=report.get)
    Xf = spectral(pairs, max(K_CHOICES))
    z, om = fit_blocks(Xf, best, pairs)
    np.savez(RUNS / "blocks.npz", z=z, omega=om, k=best)
    (RUNS / "blocks.json").write_text(json.dumps({"k_choices": {str(k): v for k, v in report.items()},
                                                   "chosen_k": best, "edges": int(len(pairs)),
                                                   "pages": n, "held_out_fraction": 0.10}, indent=1))
    print(f"chosen k = {best}")


# ---------------------------------------------------------------- rank

def ppr(adj, seed_vec, iters=40):
    import numpy as np
    x = seed_vec.copy()
    for _ in range(iters):
        x = (1 - RESTART) * (adj @ x) + RESTART * seed_vec
    return x


def keyword_top(wiki, m, q, limit=TOP):
    terms = [t for t in m._tokens(q) if len(t) > 1]
    r = m._search_indexed(wiki, q, terms, " ".join(terms), None, limit)
    if r is None:
        r = m.tool_search(wiki, q, limit=50)
    return [(x["id"], float(len(r["results"]) - i)) for i, x in enumerate(r["results"])]


def cmd_rank(a):
    import numpy as np
    import scipy.sparse as sp
    docs = load_docs()
    ids = [d["id"] for d in docs]
    idx = {p: i for i, p in enumerate(ids)}
    n = len(ids)
    g = np.load(RUNS / "graph.npz")
    pairs, vals = g["pairs"], g["vals"]
    A = sp.coo_matrix((vals, (pairs[:, 0], pairs[:, 1])), shape=(n, n))
    A = (A + A.T).tocsr()
    deg = np.asarray(A.sum(0)).ravel()
    P = A @ sp.diags(1.0 / np.where(deg > 0, deg, 1))  # column-stochastic
    b = np.load(RUNS / "blocks.npz")
    z, om = b["z"], b["omega"]

    sys.path.insert(0, str(ROOT / "scripts"))
    import mcp_server as m
    wiki = m.Wiki(ROOT)

    qs = queries()
    out = {}
    for model in a.models:
        E = np.load(RUNS / f"emb-{model}.npy")
        Q = np.load(RUNS / f"qemb-{model}.npy")
        for qi, q in enumerate(qs):
            s = E @ Q[qi]
            top_s = np.argsort(-s)[:TOP]
            seeds = top_s[:SEEDS]
            sw = np.clip(s[seeds], 0, None)
            sw = sw / sw.sum() if sw.sum() > 0 else np.full(len(seeds), 1 / len(seeds))
            seed_vec = np.zeros(n)
            seed_vec[seeds] = sw
            t = ppr(P, seed_vec)
            t[seeds] = t[seeds]  # seeds keep their own mass; T is not zeroed at seeds
            h_block = (sw[:, None] * om[z[seeds]]).sum(0)  # per block
            h = h_block[z]
            rec = out.setdefault(q["id"], {})
            rec[f"S-{model}"] = [(ids[i], float(s[i])) for i in top_s]
            ti = np.argsort(-t)[:TOP]
            rec[f"T-{model}"] = [(ids[i], float(t[i])) for i in ti if t[i] > 0]
            # H is constant within a block; ties are broken by S so its top list is not arbitrary.
            hi = np.lexsort((-s, -h))[:TOP]
            rec[f"H-{model}"] = [(ids[i], float(h[i])) for i in hi]
            # Full score vectors on the candidate set are recomputed at tune time from these files.
            np.save(RUNS / f"vec-{model}-{q['id']}.npy",
                    np.stack([s, t, h]).astype("float32"))
    for q in qs:
        out[q["id"]]["K"] = keyword_top(wiki, m, q["query"])
    (RUNS / "rankings.json").write_text(json.dumps(out))
    print(f"rankings for {len(qs)} queries, models {a.models} -> {RUNS / 'rankings.json'}")


# ---------------------------------------------------------------- pooling and judging

def judgments():
    j = {}
    for r in read_ndjson(STUDY / "judgments.ndjson"):
        j[(r["query_id"], r["page"])] = r["grade"]
    return j


def cmd_pool(a):
    rank = json.loads((RUNS / "rankings.json").read_text())
    done = judgments()
    pool = set()
    if a.round == 1:
        for qid, systems in rank.items():
            for name in ("K", "S-local", "S-api", "T-local", "T-api", "H-local", "H-api"):
                for pid, _ in systems.get(name, [])[:POOL_DEPTH]:
                    pool.add((qid, pid))
    else:
        for r in read_ndjson(RUNS / "combo-top10.ndjson"):
            for pid in r["top10"]:
                pool.add((r["query_id"], pid))
    todo = sorted(p for p in pool if p not in done)
    random.Random(SEED + a.round).shuffle(todo)
    with open(RUNS / f"pool-{a.round}.ndjson", "w") as f:
        for qid, pid in todo:
            f.write(json.dumps({"query_id": qid, "page": pid}) + "\n")
    print(f"round {a.round}: {len(pool)} pooled pairs, {len(todo)} not yet judged")


JUDGE_PROMPT = """You judge search results for a learning-design wiki. A designer typed the query below.
Grade how useful the page is as an answer to it.

3 = one of the best pages for this query
2 = a useful answer
1 = related to the query's topic, but would not help a designer with this query
0 = not relevant

Query: {query}

Page kind: {kind}
Page title: {title}
Page description: {description}
Page text (start): {body}

Answer with only a JSON object: {{"grade": <0-3>}}"""


def ask(model, prompt):
    import requests
    key = os.environ["OPENROUTER_API_KEY"]
    for attempt in range(6):
        try:
            r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                              headers={"Authorization": f"Bearer {key}"},
                              json={"model": model, "temperature": 0, "max_tokens": 400,
                                    "messages": [{"role": "user", "content": prompt}]},
                              timeout=120)
            if r.status_code == 200:
                d = r.json()
                txt = d["choices"][0]["message"].get("content") or ""
                mm = re.search(r'"grade"\s*:\s*([0-3])', txt) or re.search(r"\b([0-3])\b", txt)
                if mm:
                    return int(mm.group(1)), float((d.get("usage") or {}).get("cost") or 0)
        except Exception:
            pass
        time.sleep(4 * (attempt + 1))
    return None, 0.0


def judge_items(items, model, out_path, workers=8):
    from concurrent.futures import ThreadPoolExecutor
    docs = {d["id"]: d for d in load_docs()}
    qtext = {q["id"]: q["query"] for q in queries()}
    total = [0.0]
    def one(it):
        d = docs[it["page"]]
        body = d["text"].split("\n", 3)[-1][:BODY_CHARS]
        p = JUDGE_PROMPT.format(query=qtext[it["query_id"]], kind=d["type"], title=d["title"],
                                description=d["description"], body=body)
        g, c = ask(model, p)
        return it, g, c
    n = 0
    with ThreadPoolExecutor(workers) as ex, open(out_path, "a") as f:
        for it, g, c in ex.map(one, items):
            total[0] += c
            if g is None:
                continue
            f.write(json.dumps({"query_id": it["query_id"], "page": it["page"], "grade": g,
                                "judge": model}) + "\n")
            n += 1
            if n % 500 == 0:
                f.flush()
                print(f"  {n}/{len(items)} judged, ${total[0]:.2f}", flush=True)
    return n, total[0]


def cmd_judge(a):
    items = read_ndjson(RUNS / f"pool-{a.round}.ndjson")
    done = judgments()
    items = [i for i in items if (i["query_id"], i["page"]) not in done]
    n, cost = judge_items(items, PRIMARY_JUDGE, STUDY / "judgments.ndjson")
    print(f"round {a.round}: {n} judged by {PRIMARY_JUDGE}, cost ${cost:.2f}")


def cmd_agree(_):
    prim = read_ndjson(STUDY / "judgments.ndjson")
    rng = random.Random(SEED)
    sample = [r for r in prim if rng.random() < 0.15]
    have = {(r["query_id"], r["page"]) for r in read_ndjson(STUDY / "judgments-second.ndjson")}
    todo = [r for r in sample if (r["query_id"], r["page"]) not in have]
    n, cost = judge_items(todo, SECOND_JUDGE, STUDY / "judgments-second.ndjson")
    sec = {(r["query_id"], r["page"]): r["grade"] for r in read_ndjson(STUDY / "judgments-second.ndjson")}
    p = {(r["query_id"], r["page"]): r["grade"] for r in prim}
    both = [(p[k], sec[k]) for k in sec if k in p]
    print(f"second judge: {n} new, cost ${cost:.2f}; agreement on {len(both)} pairs:",
          json.dumps(agreement(both)))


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
    kappa = 1 - (W * O).sum() / (W * E).sum()
    rel = ((a[:, 0] >= 2) == (a[:, 1] >= 2)).mean()
    return {"n": len(a), "quadratic_weighted_kappa": round(float(kappa), 3),
            "exact": round(float((a[:, 0] == a[:, 1]).mean()), 3),
            "relevant_cut_agreement": round(float(rel), 3)}


# ---------------------------------------------------------------- metrics, tuning, scoring

def metrics(ranked, grades):
    import math
    rel = {p for p, g in grades.items() if g >= 2}
    if not rel:
        return None
    top = ranked[:10]
    rec = len([p for p in top if p in rel]) / len(rel)
    dcg = sum((2 ** grades.get(p, 0) - 1) / math.log2(i + 2) for i, p in enumerate(top))
    ideal = sorted(grades.values(), reverse=True)[:10]
    idcg = sum((2 ** g - 1) / math.log2(i + 2) for i, g in enumerate(ideal))
    return {"recall@10": rec, "ndcg@10": dcg / idcg if idcg else 0.0}


def query_grades():
    g = defaultdict(dict)
    for (qid, pid), v in judgments().items():
        g[qid][pid] = v
    return g


class Scorer:
    """Combines normalised S, T, H over each query's candidate set."""

    def __init__(self, model):
        import numpy as np
        self.np = np
        self.model = model
        self.rank = json.loads((RUNS / "rankings.json").read_text())
        self.ids = [d["id"] for d in load_docs()]
        self.idx = {p: i for i, p in enumerate(self.ids)}
        self.cache = {}

    def cand(self, qid):
        if qid in self.cache:
            return self.cache[qid]
        np = self.np
        r = self.rank[qid]
        pids = set()
        for name in ("K", f"S-{self.model}", f"T-{self.model}", f"H-{self.model}"):
            pids |= {p for p, _ in r.get(name, [])[:TOP]}
        pids = sorted(pids)
        ix = np.array([self.idx[p] for p in pids])
        v = np.load(RUNS / f"vec-{self.model}-{qid}.npy")[:, ix].astype("float64")
        k = np.zeros(len(pids))
        kpos = {p: s for p, s in r.get("K", [])}
        for j, p in enumerate(pids):
            k[j] = kpos.get(p, 0.0)
        M = np.vstack([v, k[None, :]])  # rows: S, T, H, K
        lo, hi = M.min(1, keepdims=True), M.max(1, keepdims=True)
        M = (M - lo) / np.where(hi > lo, hi - lo, 1)
        self.cache[qid] = (pids, M)
        return self.cache[qid]

    def ranked(self, qid, w):
        """w = (wS, wT, wH, wK)."""
        pids, M = self.cand(qid)
        sc = self.np.asarray(w) @ M
        order = self.np.lexsort((self.np.arange(len(pids)), -sc))
        return [pids[i] for i in order]


def simplex(dims, step=0.05):
    n = round(1 / step)
    def rec(d, left):
        if d == 1:
            yield (left,)
            return
        for i in range(left + 1):
            for rest in rec(d - 1, left - i):
                yield (i,) + rest
    for c in rec(dims, n):
        yield tuple(x / n for x in c)


def mean_metric(scorer, qs, w, grades, key="ndcg@10"):
    vals = [metrics(scorer.ranked(q["id"], w), grades[q["id"]]) for q in qs]
    vals = [v[key] for v in vals if v]
    return sum(vals) / len(vals) if vals else 0.0


def cmd_choose_embedding(_):
    grades = query_grades()
    tune = [q for q in queries() if q["split"] == "tune"]
    res = {}
    for model in ("local", "api"):
        sc = Scorer(model)
        res[model] = mean_metric(sc, tune, (1, 0, 0, 0), grades)
    meta = {m: json.loads((RUNS / f"emb-{m}.json").read_text()) for m in ("local", "api")}
    if abs(res["local"] - res["api"]) <= 0.01:
        chosen, why = "local", "within 0.01 on tune nDCG@10; local costs nothing and runs offline"
    else:
        chosen = max(res, key=res.get)
        why = "higher tune nDCG@10 for S alone"
    rival = "api" if chosen == "local" else "local"
    rec = {"tune_ndcg@10_S_alone": {k: round(v, 4) for k, v in res.items()}, "embedding_runs": meta,
           "chosen": chosen, "chosen_model": meta[chosen]["model"], "rival": rival,
           "rival_model": meta[rival]["model"], "reason": why}
    (STUDY / "embedding-choice.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))


def cmd_tune(_):
    grades = query_grades()
    tune = [q for q in queries() if q["split"] == "tune"]
    choice = json.loads((STUDY / "embedding-choice.json").read_text())
    out = {}
    for model in (choice["chosen"], choice["rival"]):
        sc = Scorer(model)
        best = {}
        for name, dims, embed in (("S+T", 2, lambda c: (c[0], c[1], 0, 0)),
                                  ("S+T+H", 3, lambda c: (c[0], c[1], c[2], 0)),
                                  ("K+S+T", 3, lambda c: (c[1], c[2], 0, c[0]))):
            top = max(((mean_metric(sc, tune, embed(c), grades), embed(c)) for c in simplex(dims)),
                      key=lambda x: x[0])
            best[name] = {"weights_S_T_H_K": top[1], "tune_ndcg@10": round(top[0], 4)}
        out[model] = best
        print(model, json.dumps(best))
    (STUDY / "weights.json").write_text(json.dumps(out, indent=1) + "\n")
    # Round-2 pool: top 10 of every tuned combination, on every query.
    with open(RUNS / "combo-top10.ndjson", "w") as f:
        for model, best in out.items():
            sc = Scorer(model)
            for q in queries():
                for name, b in best.items():
                    f.write(json.dumps({"query_id": q["id"], "system": f"{name}-{model}",
                                        "top10": sc.ranked(q["id"], b["weights_S_T_H_K"])[:10]}) + "\n")


def bootstrap(diffs, n=10000):
    rng = random.Random(SEED)
    k = len(diffs)
    means = sorted(sum(diffs[rng.randrange(k)] for _ in range(k)) / k for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n) - 1]


def cmd_score(_):
    grades = query_grades()
    qs = queries()
    choice = json.loads((STUDY / "embedding-choice.json").read_text())
    weights = json.loads((STUDY / "weights.json").read_text())
    report = {"judged_pairs": len(judgments()), "embedding": choice, "weights": weights, "models": {}}
    for model in (choice["chosen"], choice["rival"]):
        sc = Scorer(model)
        systems = {"K": (0, 0, 0, 1), "S": (1, 0, 0, 0), "T": (0, 1, 0, 0), "H": (0, 0, 1, 0)}
        for name, b in weights[model].items():
            systems[name] = tuple(b["weights_S_T_H_K"])
        per = {}
        for split in ("tune", "test"):
            for hop in ("all", "direct", "indirect-hop"):
                sub = [q for q in qs if q["split"] == split and (hop == "all" or q["hop"] == hop)]
                rows = {}
                for name, w in systems.items():
                    m = {q["id"]: metrics(sc.ranked(q["id"], w), grades[q["id"]]) for q in sub}
                    m = {k: v for k, v in m.items() if v}
                    rows[name] = {key: round(sum(v[key] for v in m.values()) / len(m), 4) if m else None
                                  for key in ("recall@10", "ndcg@10")}
                    rows[name]["queries"] = len(m)
                    rows[name]["_per"] = m
                rows["_dropped_no_relevant"] = len(sub) - rows["S"]["queries"]
                per[f"{split}/{hop}"] = rows
        # The decision: paired bootstrap on test, all queries.
        dec = {}
        for key in ("recall@10", "ndcg@10"):
            a_ = per["test/all"]["S+T+H"]["_per"]
            b_ = per["test/all"]["S+T"]["_per"]
            common = sorted(set(a_) & set(b_))
            diffs = [a_[q][key] - b_[q][key] for q in common]
            lo, hi = bootstrap(diffs)
            dec[key] = {"mean_diff": round(sum(diffs) / len(diffs), 4), "ci95": [round(lo, 4), round(hi, 4)],
                        "queries": len(common)}
            for other in ("K",):
                c_ = per["test/all"]["S+T"]["_per"]
                o_ = per["test/all"][other]["_per"]
                cm = sorted(set(c_) & set(o_))
                d2 = [c_[q][key] - o_[q][key] for q in cm]
                l2, h2 = bootstrap(d2)
                dec[f"{key}: S+T vs {other}"] = {"mean_diff": round(sum(d2) / len(d2), 4),
                                                  "ci95": [round(l2, 4), round(h2, 4)]}
        dec["keep_H"] = all(dec[k]["ci95"][0] > 0 for k in ("recall@10", "ndcg@10"))
        for v in per.values():
            for r in v.values():
                if isinstance(r, dict):
                    r.pop("_per", None)
        report["models"][model] = {"results": per, "decision": dec}
    (STUDY / "results.json").write_text(json.dumps(report, indent=1) + "\n")
    c = report["models"][choice["chosen"]]["decision"]
    print(json.dumps(c, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("docs")
    e = sub.add_parser("embed"); e.add_argument("--model", choices=("local", "api"), required=True)
    e.add_argument("--hosted", action="store_true", help="local model's weights served by OpenRouter")
    sub.add_parser("graph")
    r = sub.add_parser("rank"); r.add_argument("--models", nargs="+", default=["local", "api"])
    p = sub.add_parser("pool"); p.add_argument("--round", type=int, choices=(1, 2), required=True)
    j = sub.add_parser("judge"); j.add_argument("--round", type=int, choices=(1, 2), required=True)
    sub.add_parser("agree")
    sub.add_parser("choose-embedding")
    sub.add_parser("tune")
    sub.add_parser("score")
    a = ap.parse_args()
    {"docs": cmd_docs, "embed": cmd_embed, "graph": cmd_graph, "rank": cmd_rank, "pool": cmd_pool,
     "judge": cmd_judge, "agree": cmd_agree, "choose-embedding": cmd_choose_embedding,
     "tune": cmd_tune, "score": cmd_score}[a.cmd.replace("_", "-")](a)


if __name__ == "__main__":
    main()
