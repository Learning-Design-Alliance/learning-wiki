# Graph search for evidence questions: report

Run 2026-12-15 under `PREREGISTRATION.md`, frozen at commit `28d10d706ed` before any ranker ran. Two deviations, both
mechanical, are in `DEVIATIONS.md`.

## Result

**Not supported.** On 60 new evidence questions ("what is the evidence for and against X"), typed graph expansion
found no more relevant claims in the top 50 than embedding search alone.

| System (claims only) | Balanced recall@50, test (60) | Named (30) | Described (30) |
|---|---:|---:|---:|
| K, keyword | 0.100 | 0.134 | 0.067 |
| S, embedding | **0.498** | 0.524 | 0.473 |
| G1, one-hop expansion | 0.485 | 0.504 | 0.466 |
| G2-route, typed expansion, tuned | **0.498** | 0.512 | 0.484 |
| S, unfiltered by kind | 0.273 | 0.355 | 0.191 |

**G2-route − S: −0.001 [−0.012, +0.009]**, one-sided p = 0.54. All 60 test queries had at least one relevant
claim, so the comparison was testable. Every one of the three studies has now pointed the same way: the first
found +0.095 on 40 queries without reaching its threshold, the re-test +0.020 on 20, and this one −0.001 on 60.

The pre-registered reading for a non-supported result with an estimate below +0.02 applies: **graph expansion is
dropped from the search roadmap, and the proposal in `CLAUDE.md` is closed.**

Two secondary numbers, not tested, repeat what the earlier studies found. Keeping only claims matters far more than
any graph term (S filtered − S unfiltered: +0.225 [0.198, 0.253]). Embeddings beat keywords by about 0.40.

## Why the graph adds nothing here

Tuning chose a light expansion for evidence questions (two hops, edge weight 0.3, cites, cited-by, related claims and
design-pattern edges at 0.5, learner-variable edges off). It gained +0.010 on the 60 tune questions and lost 0.001
on the 60 test questions.

Edge use on the test questions (`edge-use.json`): of the 3,000 top-50 slots, related-claim edges reached 1,925 and
citation edges 1,307. Cited-by, learner-variable and design-pattern edges reached none, because those edges end on
principles, patterns, strategies and designs, and the list keeps only claims. The expansion swapped 443 pages into
the top 50 and 444 out of it; 433 of those swapped in were relevant and 430 of those swapped out were. So it
replaces relevant claims with other relevant claims. None of the pages it reached had changed since the re-test:
the strategy, pattern and element links added since then all end on non-claim pages, so for a claims-only
question they can matter only as a step between two claims, and at this weight they did not.

For evidence questions the embedding already finds a dense neighbourhood of relevant claims, so a related-claim link
mostly points to a claim the embedding has ranked nearby anyway.

## Judging

The re-test's judge and rubric graded 14,078 new query-page pairs ($4.53), on top of the 33,546 judgments carried
from the re-test. A second judge (`z-ai/glm-5.3-flash`) graded a seeded 15% of the new pairs (2,078 pairs, 1,652 with a
usable grade from both judges): quadratic-weighted kappa 0.78, exact agreement 0.71, agreement on the relevant
cut 0.87 (`agreement.json`). The router sent all 60 test questions to the evidence family (accuracy 1.00).

## Cost

$4.53 judging, $0.89 second judge, $0.07 routing; the re-embedding of 140,222 pages cost under a cent on the API's
reported price. About $5.50 in all.

## Files

`queries.ndjson`, `subjects.ndjson` (frozen); `routing.ndjson`, `params.json`, `results.json`, `judgments.ndjson`,
`judgments-second.ndjson`, `agreement.json`, `wiki-state.json`, `edge-use.json` with `edge_use.py` and
`changed-since-retest.txt`. Rankings and embeddings are in the ignored `eval/runs/search-graph-evidence/`.
