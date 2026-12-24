#!/usr/bin/env python3
"""
graph_links.py — which topic page an unused claim belongs on, predicted from the wiki's own links.

    python3 scripts/graph_links.py --test                 # hide known links and see how often each method finds them
    python3 scripts/graph_links.py --out cands.json       # candidates for every claim no page outside claims/ cites
    python3 scripts/link_pages.py --orphan-claims --candidates cands.json --verify --apply

A third of the claims are cited by no topic page. `link_pages.py --orphan-claims` offers each the pages whose words are
most like it, and most got no home. The wiki is also a graph: a claim links to related claims, shares its article with
others, and those sit on pages. This scores a claim against every canonical page by both, and learns how to weigh them from
links that exist.

Tested 2026-12-24 by hiding every page link of 2,500 claims: the right page was among the first three for 54% of them by text
alone and 73% with the links added (in a paired test of the same method, +17 points, 95% interval 15 to 18). A small graph neural network added one more point and is left
out. This does not reopen the search question: following links did NOT improve search (three pre-registered tests,
eval/search/), where a query has no links of its own.

It only proposes. Two models must still agree a claim is evidence about the page before a link is written, and a predicted link is
never evidence itself. Needs numpy, scipy, scikit-learn and lightgbm (not in requirements.txt: nothing in CI uses it).
"""
import argparse
import collections
import json
import re
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parent.parent
FEATURES = ("text_title", "text_centroid", "text_knn", "pop", "graph_1hop", "graph_2hop", "graph_source", "graph_walk")


def load() -> dict:
    strip = lambda t: re.sub(r"<!--.*?-->", "", t, flags=re.S)  # noqa: E731
    field = lambda t, k: (re.search(rf"^{k}: *(.*)$", t, re.M) or [0, ""])[1].strip().strip('"')  # noqa: E731
    g = collections.defaultdict(list)
    for p in sorted((WIKI_ROOT / "claims").glob("*.md")):
        if p.stem == "index":
            continue
        t = p.read_text(encoding="utf-8")
        b = strip(t)
        ev = re.search(r"^## Evidence\n(.*?)(?=^## |\Z)", b, re.S | re.M)
        prose = " ".join(x for x in (ev.group(1) if ev else "").split("\n") if x and not x.startswith(("#", "`", ">")) and "doi.org" not in x)
        g["claims"].append(p.stem)
        g["text"].append(f"{field(t, 'title')}. {field(t, 'description')} {prose[:500]}")
        rel = b.split("\n## Related Claims")
        g["related"].append(re.findall(r"\]\(<?([^/)>\s]+)\.md", rel[1]) if len(rel) > 1 else [])
    ids = {s: i for i, s in enumerate(g["claims"])}
    g["related"] = [[ids[x] for x in r if x in ids] for r in g["related"]]
    g["used"] = set()
    for k in ("principles", "patterns", "elements", "theories", "strategies", "designs", "products", "processes", "methods",
              "research-methods", "learner-variables"):
        for p in sorted((WIKI_ROOT / k).glob("*.md")):
            if p.stem == "index":
                continue
            t = p.read_text(encoding="utf-8")
            cites = sorted({ids[a] for a in re.findall(r"\.\./claims/([^)>\s]+)\.md", strip(t)) if a in ids})
            g["used"].update(cites)
            canon = k in ("principles", "patterns") or (k in ("elements", "theories") and re.search(r"^canonical: true", t, re.M))
            if canon and field(t, "status") != "deprecated":
                g["pages"].append(f"{k}/{p.stem}")
                g["page_text"].append(f"{field(t, 'title')}. {field(t, 'description')}")
                g["cites"].append(cites)
    by = collections.defaultdict(set)
    for line in (WIKI_ROOT / "sources" / "manifest.ndjson").read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        by[d["id"]].update(ids[Path(q).stem] for q in d.get("pages") or [] if str(q).startswith("claims/") and Path(q).stem in ids)
    g["source"] = [sorted(v) for v in by.values() if len(v) > 1]
    return g


class Scorer:
    def __init__(self, g: dict):
        import numpy as np
        import scipy.sparse as sp
        from sklearn.decomposition import TruncatedSVD
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.preprocessing import normalize
        self.np, self.sp, self.normalize = np, sp, normalize
        n, m = len(g["claims"]), len(g["pages"])
        v = TfidfVectorizer(sublinear_tf=True, min_df=3, max_df=.2, stop_words="english", ngram_range=(1, 2), max_features=120000, dtype=np.float32)
        z = normalize(TruncatedSVD(384, n_iter=3, random_state=0).fit_transform(v.fit_transform(g["text"] + g["page_text"] * 3))).astype("f4")
        self.C, self.P, self.n, self.m = z[:n], z[n:n + m], n, m
        one = lambda r, c, shape: sp.csr_matrix((np.ones(len(r), "f4"), (r, c)), shape)  # noqa: E731
        self.Y = one([c for cs in g["cites"] for c in cs], [j for j, cs in enumerate(g["cites"]) for _ in cs], (n, m))
        cc = one([i for i, r in enumerate(g["related"]) for _ in r], [x for r in g["related"] for x in r], (n, n))
        cc = ((cc + cc.T) > 0).astype("f4").tolil()
        cc.setdiag(0)
        s = one([c for x in g["source"] for c in x], [k for k, x in enumerate(g["source"]) for _ in x], (n, len(g["source"])))
        ss = (s @ s.T).tolil()
        ss.setdiag(0)
        ss = (ss.tocsr() > 0).astype("f4")
        self.cc, self.ss = normalize(cc.tocsr(), "l1"), normalize(ss, "l1")

    def hide(self, claims):
        d = self.np.ones(self.n, "f4")
        d[claims] = 0
        y = (self.sp.diags(d) @ self.Y).tocsr()
        y.eliminate_zeros()
        return y

    def features(self, q, y):
        """(candidate mask, features) of claims `q` against every page, given the links `y`."""
        np, sp = self.np, self.sp
        f = {"text_title": self.C[q] @ self.P.T, "text_centroid": self.C[q] @ self.normalize(np.asarray(y.T @ self.C) + 1e-6).T}
        has = np.where(np.asarray(y.sum(1)).ravel() > 0)[0]
        knn = np.zeros((len(q), self.m), "f4")
        for a in range(0, len(q), 500):
            sim = self.C[q[a:a + 500]] @ self.C[has].T
            near = np.argpartition(-sim, 40, 1)[:, :40]
            for b in range(len(sim)):
                knn[a + b] = (sp.csr_matrix(sim[b, near[b]] ** 4) @ y[has[near[b]]]).toarray().ravel()
        f["text_knn"] = knn
        size = np.asarray(y.sum(0)).ravel()
        f["pop"] = np.tile(np.log1p(size), (len(q), 1)).astype("f4")
        f["graph_1hop"] = (self.cc[q] @ y).toarray()
        f["graph_2hop"] = ((self.cc[q] @ self.cc) @ y).toarray()
        f["graph_source"] = (self.ss[q] @ y).toarray()
        # a walk that keeps returning to the claim: over related claims, its article's other claims, and pages
        yr, yc = self.normalize(y, "l1"), self.normalize(y.T.tocsr(), "l1")
        x = np.zeros((len(q), self.n), "f4")
        x[np.arange(len(q)), q] = 1
        start, acc = x.copy(), np.zeros((len(q), self.m), "f4")
        for _ in range(4):
            on = (yr.T @ x.T).T
            acc += on
            x = .85 * (.5 * (self.cc.T @ x.T).T + .2 * (self.ss.T @ x.T).T + .3 * (yc.T @ on.T).T) + .15 * start
        f["graph_walk"] = acc / np.sqrt(size + 5)
        mask = np.zeros((len(q), self.m), bool)
        for k in FEATURES:
            if k != "pop":
                np.put_along_axis(mask, np.argpartition(-f[k], 30, 1)[:, :30], True, 1)
        return mask, np.stack([f[k] for k in FEATURES], 2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--min", type=float, default=.2, help="least probability of the best page (default 0.2)")
    args = ap.parse_args()
    if not args.test and not args.out:
        ap.error("--test or --out")
    import lightgbm as lgb
    import numpy as np
    g = load()
    s = Scorer(g)
    deg, rng = np.asarray(s.Y.sum(1)).ravel(), np.random.default_rng(7)
    known = np.where((deg >= 1) & (deg <= 3))[0]
    rng.shuffle(known)
    test, val = known[:2500], known[2500:5000]
    y = s.hide(np.r_[test, val])
    mask, a = s.features(val, y)
    truth = s.Y[val].toarray() > 0
    fit = lambda cols: lgb.LGBMClassifier(n_estimators=250, num_leaves=15, learning_rate=.04, min_child_samples=60, n_jobs=3,  # noqa: E731
                                          verbose=-1).fit(a[mask][:, cols], truth[mask].astype(int))
    if args.test:
        tm, ta = s.features(test, y)
        hit = s.Y[test].toarray() > 0
        for name, cols in (("text only", [0, 1, 2, 3]), ("links only", [3, 4, 5, 6, 7]), ("both", list(range(8)))):
            p = np.full(tm.shape, -1.0)
            p[tm] = fit(cols).predict_proba(ta[tm][:, cols])[:, 1]
            top = np.take_along_axis(hit, np.argsort(-p, 1)[:, :5], 1)
            print(f"{name:10} first {top[:, 0].mean():.3f}  in three {top[:, :3].any(1).mean():.3f}  in five {top.any(1).mean():.3f}")
    if args.out:
        model, out = fit(list(range(8))), {}
        free = np.array([i for i in range(len(g["claims"])) if i not in g["used"]])
        for i in range(0, len(free), 2500):
            q = free[i:i + 2500]
            mk, f = s.features(q, s.Y)
            p = np.zeros(mk.shape)
            p[mk] = model.predict_proba(f[mk])[:, 1]
            for r, c in enumerate(q):
                best = np.argsort(-p[r])[:4]
                if p[r, best[0]] >= args.min:
                    out["claims/" + g["claims"][c]] = [g["pages"][j] for j in best if p[r, j] >= args.min / 2]
        args.out.write_text(json.dumps(out, indent=0) + "\n", encoding="utf-8")
        print(f"{len(free)} claims no topic page uses; {len(out)} with a likely page -> {args.out}")


if __name__ == "__main__":
    main()
