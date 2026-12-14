# Search signals study: does a block-model (graphon) term improve wiki search?

Run 2026-12-13 by `claude/unspecified`, following [PREREGISTRATION.md](PREREGISTRATION.md)
(committed before any ranking). The one deviation is in [DEVIATIONS.md](DEVIATIONS.md). Numbers
are in `results.json`, `weights.json`, `embedding-choice.json` and `agreement.json`.
`scripts/search_signals.py` reproduces everything.

## Result

**H is not kept. The block-model term adds nothing to S + T.**

- On the tune split, weight tuning gave H a weight of 0 for both embedding models, so on the
  test split S + T + H is the same ranking as S + T.
- The paired bootstrap difference on the 73 test queries is 0.000, with 95% interval
  [0.000, 0.000], for both recall@10 and nDCG@10. The pre-registered rule needs a lower end
  above zero, so H fails.
- Forcing H a small weight lowers tune nDCG@10 every time (exploratory; `exploratory-forced-gamma.json`):

| model | γ = 0 | γ = 0.05 | γ = 0.10 | γ = 0.20 |
|---|---|---|---|---|
| qwen3-embedding-8b (chosen) | 0.861 | 0.848 | 0.841 | 0.820 |
| bge-base-en-v1.5 (rival) | 0.730 | 0.729 | 0.727 | 0.711 |

T adds nothing either, once the stronger embedding is used: tuning gave it weight 0. With the
rival embedding, T gets 0.1 and does not change the test result (S + T nDCG@10 0.729 against
S alone 0.733).

**What does help is semantic similarity.** S + T beats today's keyword search on the test split:

- nDCG@10: +0.235, 95% interval [0.187, 0.286]
- recall@10: +0.076, 95% interval [0.049, 0.106]

The gain is largest on the indirect-hop queries, where nDCG@10 rises from 0.44 to 0.76.

## Test split (73 queries; none dropped for lack of a relevant page)

nDCG@10, with recall@10 in brackets.

| system | all | direct (37) | indirect-hop (36) |
|---|---|---|---|
| K: keyword search today | 0.593 (0.145) | 0.740 (0.163) | 0.441 (0.127) |
| S: qwen3-embedding-8b | **0.827** (0.221) | **0.895** (0.187) | **0.758** (0.257) |
| T: PageRank seeded by S | 0.753 (0.209) | 0.831 (0.181) | 0.673 (0.238) |
| H: block model seeded by S | 0.039 (0.009) | 0.044 (0.010) | 0.035 (0.008) |
| S + T and S + T + H, tuned (both = S) | 0.827 (0.221) | 0.895 (0.187) | 0.758 (0.257) |
| rival S: bge-base-en-v1.5 | 0.733 (0.183) | 0.846 (0.175) | 0.616 (0.192) |
| rival K + S + T, tuned | 0.746 (0.185) | 0.853 (0.177) | 0.635 (0.193) |

Recall@10 looks low because it is measured against every page judged relevant. A query
averages 48 relevant pages (2 to 100), so ten results can reach at most a fraction of them.
nDCG@10 is the measure to read for "is the first screen good".

## Why the block model fails here

- **Block size.** Held-out edge likelihood chose 400 blocks, the largest pre-registered value,
  and it was still rising, so the best k may lie above the range. The blocks are very uneven:
  2 to 29,600 pages, median 226.
- **Density favours tiny blocks.** The histogram graphon scores a block pair by edge density,
  and density is highest for small, tightly linked blocks. So H's top pages come from small
  dense clusters, not from the blocks holding the seed pages.
- **Coarseness.** H is constant within a block, so it can only reorder pages block by block,
  and S already orders pages within a block better.
- **Graph shape.** The graph is sparse (354,025 links over 139,366 pages, 2.5 per page) and
  typed. A graphon is a model for dense graphs with one kind of node.

A larger k, degree correction in the score, or block co-membership in place of density might
do better. None of them was pre-registered, so none is claimed here. Each would be a new study
with its own queries.

## Embedding choice

- **Chosen:** `qwen/qwen3-embedding-8b`, through OpenRouter. Tune nDCG@10 for S alone 0.861.
  Embedding all 139,366 pages took 44 minutes and cost about $0.54.
- **Rival:** `BAAI/bge-base-en-v1.5`. Tune nDCG@10 for S alone 0.730. It is free and offline,
  but takes about 9.8 hours on this container's 4 CPU cores. Its vectors were computed by a
  hosted copy of the same weights, checked equal to the CPU run (cosine at least 0.99994;
  see DEVIATIONS.md).

The gap, 0.13 on tune and 0.09 on test, is well beyond the pre-registered 0.01 tie margin.

## Judging

- **Pool:** the top 20 from each single signal: K, S, T and H for each embedding model.
  That came to 12,328 query–page pairs. The tuned combinations' top 10 added 4 more.
- **Primary judge:** `openai/gpt-5.6-luna`. It graded every pair 0–3, blind to system and rank,
  for $1.52. The grades were 0: 1,363; 1: 3,769; 2: 3,324; 3: 3,872.
- **Agreement:** a second judge, `z-ai/glm-5.3-flash`, graded a seeded 15% sample. On the 1,632 pairs both judges graded, quadratic-weighted kappa was 0.744, exact agreement 0.60, and agreement on relevant versus not (grade 2 or above) 0.81 (`agreement.json`). Kappa near 0.74 is substantial, not perfect: absolute scores carry judge noise, but the comparisons are paired over the same judgments, so the noise falls on every system alike.

## Limits

- **One judge's grades.** The relevance labels come from a single model, and the agreement
  check measures consistency, not correctness. No person has graded these pairs.
- **One author wrote the queries.** `claude/unspecified` wrote them before any ranking. They
  are a designer's questions as a model imagines them, not ones logged from designers.
- **Pool bias.** A page that no system put in its top 20 counts as not relevant. Every system
  contributed to the pool equally, so this favours none of them, but absolute recall is
  overstated.
- **T and H are seeded by S's top 10.** They test whether graph structure re-ranks around a
  semantic start. They do not test the graph as a retriever on its own.

## What this means for the wiki

The finding worth acting on is S: semantic retrieval beats today's keyword search clearly, and
by most on the situational questions designers ask. Two ways to act on it:

- **The MCP `search` tool:** wiring in S needs precomputed page vectors kept current with each
  batch, about $0.54 for a full re-embed with the chosen model, or a few cents for the pages a
  batch adds. It also needs a query-embedding call at search time.
- **The static site:** S cannot run on GitHub Pages without shipping a model to the browser,
  which the local rival could do and the API model cannot.

Neither change is made here. It is the maintainer's call.
