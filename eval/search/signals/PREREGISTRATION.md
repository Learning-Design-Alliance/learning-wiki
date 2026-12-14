# Search signals study: pre-registration

Written 2026-12-13, before any ranker in this study was built or run. Git history records
that `queries.ndjson` and this file were committed before any ranking, judgment or result
file. A later change to either is a deviation: it goes in `DEVIATIONS.md` with its date and
reason, and this file is not edited.

## Question

Does a block-model signal H (the histogram estimator of a graphon fitted to the wiki's
link graph) improve search over semantic similarity S plus explicit-link relevance T?

    score(v | q) = α·S(q, v) + β·T(q, v) + γ·H(q, v)

## Queries

`queries.ndjson`: 150 designer queries written by `claude/unspecified` on 2026-12-13
without consulting any search result. Each query is tagged when written:

- `direct`: the query names the concept a good answer page is about.
- `indirect-hop`: the query describes a situation or problem. A good answer is a page about a
  concept the query does not name, so reaching it takes at least one conceptual hop.

The queries are split 77 tune / 73 test, stratified by tag and phase, with seed 20261213.
Weights, the embedding model and the number of blocks are chosen on tune only. Test is
scored once, after every choice is frozen.

The existing `designer-queries.json` set has been tuned against before, so it is not used here.

## Pages searched

Every content page in `wiki-index/` shards, of every kind, at the commit the study runs on.

## Signals

All signals are fixed now. Each is min-max normalised per query over the candidate set.

- **K (baseline, not part of the formula):** the MCP server's current `search`.
- **S:** cosine similarity between the query embedding and the page embedding. A page is
  embedded from its title, kind, description and the first 1,500 characters of its body
  after frontmatter.
- **T:** personalized PageRank on the undirected link graph between content pages.
  - Restart probability is 0.15.
  - The restart distribution is S's top 10 pages for the query, weighted by their S score.
  - Edge weights come from the link's evidence marker: S = 3, M = 2, W = 1, unmarked = 1.
    Polarity is ignored, because a contradicting claim is still relevant to the query.
- **H:** a block model fitted to the same graph.
  - Fit: regularised spectral clustering on the degree-normalised adjacency matrix, then
    k-means on the leading eigenvectors.
  - ω(a, b) = edges between blocks a and b divided by n_a·n_b. This is the histogram graphon.
  - H(q, v) = Σ over seeds s of w_s · ω(z_s, z_v), with the same seeds and weights as T.
  - The number of blocks k comes from {50, 100, 200, 400}. It is the value that maximises the
    log-likelihood of a held-out 10% of edges under the fitted ω. Queries play no part in choosing k.

Candidate set per query: the union of the top 200 pages by K, S, T and H.

## Embedding model: chosen on evidence, with the other named as rival

- **Local:** `BAAI/bge-base-en-v1.5`, sentence-transformers on CPU.
- **API:** `qwen/qwen3-embedding-8b` through OpenRouter.

The model with the higher tune-split mean nDCG@10 for S alone is chosen. If the two are
within 0.01, the local model is chosen, because it costs nothing and runs offline.
Embedding time and cost are recorded for both. The other model is the rival, and its test
numbers are reported beside the chosen model's.

## Relevance judgments

- **Pooling:** the top 20 pages from each single signal (K, S-local, S-api, T, H) for every
  query. After the weights are tuned, the top 10 from each tuned combination are pooled too,
  and any page not yet judged is judged in a second round.
- **Blinding:** the judge sees the query and the page (kind, title, description and the first
  1,500 characters of the body). It never sees which system returned the page or at what rank.
  Pages are shuffled.
- **Grades:** 0 is not relevant; 1 is related but would not help a designer with this query;
  2 is a useful answer; 3 is one of the best pages for this query.
- **Primary judge:** `openai/gpt-5.6-luna`, temperature 0.
- **Agreement check:** a second judge, `z-ai/glm-5.3-flash`, grades a seeded random 15% sample.
  Quadratic-weighted kappa and exact agreement are reported. Only the primary judge's grades
  are scored.

A page that was never judged counts as grade 0.

## Metrics

- **recall@10:** relevant pages (grade 2 or above) in the top 10, divided by all relevant
  pages judged for the query.
- **nDCG@10:** gain 2^g − 1. The ideal ranking is built from all judged pages for the query.

A query with no page graded 2 or above is dropped from both metrics. The number dropped is
reported.

## Weights

α, β and γ sit on the simplex at a step of 0.05 and are chosen to maximise tune mean nDCG@10.
The S + T model is fitted on the same grid with γ = 0. Both are fitted on tune only.

## Decision rule

The comparison is a paired bootstrap over test queries: 10,000 resamples, seed 20261213, with
a percentile 95% interval on the mean difference Δ = (S + T + H) − (S + T).

**H is kept only if the lower end of that interval is above zero for both recall@10 and
nDCG@10.** If H fails, it is not added to the wiki's search, and the result is reported as
a null.

The `direct` and `indirect-hop` subsets are reported separately, but they do not enter the
decision. K, each signal alone, S + T and K + S + T are reported for context.
