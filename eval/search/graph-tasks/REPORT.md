# Graph-task search study: report

Pre-registration: `PREREGISTRATION.md` (PR #704). Departures from it: `DEVIATIONS.md`. Code:
`scripts/search_graph_tasks.py`. Run 2026-12-14 at one fixed commit, 140,116 pages.

## Result

**Typed graph expansion (G2-route) is not recommended for any family under the pre-registered rule.**
It comes closest on family B, evidence for and against X: +0.095 balanced recall@50 over embedding
search, 95% CI [0.020, 0.162], one-sided p 0.008, short of the Holm threshold of 0.00625 that the
first-ranked family had to clear (Holm lower bound −0.004). On recommend (A) and exemplar (D) queries
tuning set every graph weight to zero, so G2 is S there. On explain (C) the graph neither helps nor
hurts.

## Test split (80 queries, 20 per family; every one had a relevant page)

| Family | Metric | K (keyword, today) | S (embedding) | G1 | G2 / G2-route | G2-route − S [95% CI] | Decision |
|---|---|---|---|---|---|---|---|
| A. Recommend | nDCG@10 | 0.303 | 0.442 | 0.442 | 0.442 | 0.000 [0, 0] | not recommended |
| B. Evidence | balanced recall@50 | 0.010 | 0.396 | 0.407 | 0.491 | **+0.095 [0.020, 0.162]** | not recommended (Holm) |
| C. Explain | nDCG@20 | 0.356 | 0.828 | 0.835 | 0.823 | −0.005 [−0.022, 0.011] | not recommended |
| D. Exemplars | nDCG@10 | 0.001 | 0.038 | 0.038 | 0.038 | 0.000 [0, 0] | not recommended |

S beats today's keyword search in every family (A +0.140 [0.037, 0.242]; B +0.386; C +0.472;
D +0.037), as in study 1. The router chose the right family for 96% of test queries (77 of 80).

**Where B's gain comes from.** The tuned settings follow citation and related-claim edges two hops
out. The gain is largest when a query describes its subject without the page's title words: S 0.311,
G2 0.455 (named queries: S 0.481, G2 0.527). Those are the contradicting and qualifying claims the
pre-registration expected embedding search to miss, because they are worded differently from the
question. G2 also beats G1 by +0.084 [0.049, 0.120]: typed, weighted expansion does what plain
neighbour expansion does not.

## Exploratory: keep only the kinds the question asks for

Not pre-registered; it decides nothing (`DEVIATIONS.md`).

| Family | K | S | G2 / G2-route | S − K [95% CI] |
|---|---|---|---|---|
| A. Recommend (patterns, strategies, designs, principles) | 0.357 | 0.577 | 0.577 | +0.220 [0.126, 0.315] |
| D. Exemplars (designs, products) | 0.237 | 0.531 | 0.531 | +0.294 [0.192, 0.403] |

Filtering by kind takes exemplar search from 0.04 to 0.53 and recommendation from 0.44 to 0.58. It is
the largest effect in the study and needs no graph.

## Why the graph does nothing for recommend and exemplar queries

From a pattern, the graph should reach the designs that use it and, through them, their evidence.
That edge barely exists: **18 of 6,889 designs link a pattern under `## Patterns Used`** (54 pattern ↔
design pairs in the typed graph, against 96,693 citation edges), and the wiki has 54 patterns. With
nothing to traverse, tuning correctly turns the graph off. This is a property of the wiki's links,
not evidence that graph search cannot help these questions.

## Secondary outcome: answers within a token budget

A fixed model answered each test query from each system's pages (mean context ≈ 11,800 tokens for
every system); a second model compared the answers in both orders, a win counting only when both
orders agreed.

| Comparison | Queries | Graph wins | S wins | Ties | Net win rate [95% CI] |
|---|---|---|---|---|---|
| S vs G2 | 76 | 28 | 23 | 25 | +0.066 [−0.118, 0.250] |
| S vs G2-route | 76 | 26 | 25 | 25 | +0.013 [−0.171, 0.197] |

No difference. On A and D the two systems hand the answering model identical pages, yet the judge
still split them (A: 7–4, D: 5–7), so swings of that size are this method's noise floor.

## Judging

- **Primary judge:** 16,509 query–page pairs over two rounds (14,698 in round 1, 1,811 in round 2).
- **Second judge** on a stratified sample: quadratic-weighted kappa 0.815, exact agreement 0.72,
  agreement on the relevant cut (grade ≥ 2) 0.86, on 1,918 pairs. Lowest on pages only G2 found
  (kappa 0.669, n 87), the pages the graph claim rests on, but still substantial.
- **Markers.** Pages G2 reached through a marked claim citation were no more often relevant than
  pages reached otherwise (share relevant 0.615 vs 0.652): the `[±~][SMW]` marker weights add nothing
  as a retrieval signal here.

## Cost

About $12.8: page embeddings $0.54, routing $0.04, relevance judging $9.73 (of which $2.97 was the
re-judge of round 1's empty replies), second judge $1.10, answers $0.74, answer judging $0.62.

## Limits

- 20 test queries per family. B's interval excludes zero but the Holm correction across four families
  does not clear it; a confirmatory test of B alone needs only fresh queries.
- All queries were written by the agent and all grades are model grades, by the maintainer's choice;
  no human relevance judgment checks either.
- The frozen metrics score every kind a system returns, which floors family D. The kind filter that
  fixes it is exploratory.
- The run is one commit of a wiki that changes with every batch.

## What this means for the wiki

1. **Filter search by the kind the question asks for.** The cheapest and largest gain measured, for
   recommend and exemplar questions. Needs a confirmatory test on fresh queries.
2. **Link designs to patterns, and grow the pattern set.** With 54 patterns and 18 linked designs, the
   graph cannot help the questions designers most often ask. Pattern mining
   (`scripts/mine_patterns.py`) and a design → pattern linking pass come before any re-run.
3. **Typed graph expansion is promising for evidence questions.** Re-test family B alone, on fresh
   pre-registered queries, alongside the kind filter and, once the links exist, families A and D.
4. Semantic search (study 1, CLAUDE.md proposal 10) stands; nothing here weakens it.
