# Graph search after linking designs to patterns: report

Pre-registration: `PREREGISTRATION.md` (committed with the 80 test queries before any ranker ran on the
changed wiki). Departures: `DEVIATIONS.md`. Code: `scripts/search_graph_tasks.py` with `GRAPH_STUDY=graph-relinked`,
`GRAPH_SEED=20261215`, `RELINKED=1`. Run 2026-12-15 on 140,192 pages: 130 patterns (54 before), and 888 of 6,889
designs linking a pattern (18 before), 940 design-pattern pairs in the typed graph (`wiki-state.json`).

## Result

**Keeping only the kinds a question asks for is confirmed. Graph expansion still does not help, now that it has
links to follow.**

| # | Family | Comparison | Gain on test [95% CI] | Holm lower bound | Decision |
|---|---|---|---|---|---|
| H5 | D. Exemplars | kind filter (S − S-unfiltered), nDCG@10 | **+0.504 [0.430, 0.575]** | 0.410 | supported |
| H4 | A. Recommend | kind filter (S − S-unfiltered), nDCG@10 | **+0.099 [0.066, 0.132]** | 0.056 | supported |
| H3 | B. Evidence | graph (G2-route − S), balanced recall@50 | +0.020 [−0.000, 0.044] | −0.004 | not supported |
| H1 | A. Recommend | graph (G2-route − S), nDCG@10 | +0.012 [−0.008, 0.029] | −0.010 | not supported |
| H2 | D. Exemplars | graph (G2-route − S), nDCG@10 | −0.014 [−0.087, 0.044] | −0.087 | not supported |

Every family had 20 test queries with a relevant page. The router chose the right family for 79 of 80 test
queries (0.9875), so filtering by the routed family loses almost nothing against filtering by the true one.

## Test means (all lists filtered to the routed family's kinds, except S-unfiltered)

| Family | Metric | K (keyword) | S-unfiltered | S | G2-route |
|---|---|---|---|---|---|
| A. Recommend | nDCG@10 | 0.381 | 0.485 | 0.584 | 0.596 |
| B. Evidence | balanced recall@50 | 0.102 | 0.353 | 0.529 | 0.548 |
| C. Explain | nDCG@20 | 0.251 | 0.799 | 0.786 | 0.790 |
| D. Exemplars | nDCG@10 | 0.202 | 0.073 | 0.577 | 0.563 |

On explain questions (C, reported only) the filter keeps every kind, and the graph changes nothing (+0.004
[−0.005, 0.013]). On evidence questions the filter also helps: S-unfiltered to S is +0.176 [0.120, 0.232], because
a claims-only list of 50 holds more claims. That comparison was not pre-registered for B and decides nothing.

## Did the graph use the new links?

Yes, which is what makes this a cleaner negative than the first study's. With design-pattern edges in place,
tuning gave them full weight for exemplar questions (`params.json`: D's `patterns_used` weight 1.0, λ 0.5) and for
recommend questions through the citation and related-claim edges. On the 20 exemplar test queries, 49 of the 200
top-10 slots were pages reached through a design-pattern edge and 43 differed from S's top 10 (`edge-use.json`).
The swaps were neutral on average: the designs the graph brought in were judged no better than the ones embedding
search already ranked there.

Two things limit what more links could do:

- **Two thirds of the exemplars still link no pattern.** Of 542 designs the judge graded relevant for an exemplar
  query, 178 (33%) link a pattern. Linking is conservative by design (a second model confirms about one proposal
  in four), so most of the graph's route from a pattern to its exemplars is still missing.
- **Embedding search already finds well-described designs.** Once the list is kept to designs and products, S
  reaches 0.58 nDCG@10 on its own. A design that names its approach in its title and description is found without
  a link; the graph can only add designs that do not, and those were not better.

## Secondary checks

- **Second judge** (`agreement.json`): quadratic-weighted kappa 0.796 and 86% agreement at the relevant cut on
  1,921 of the new pairs, close to the first study's 0.815.
- **Tune split** (the first study's 160 queries): the graph's gain was small and the same sign as on test for A
  (+0.009) and B (+0.021), and positive for D (+0.033), which test did not reproduce.

## What this means for the wiki's search

1. **Ship the kind filter.** Route the question (one cheap model call, 99% accurate here) and keep only the kinds
   that answer it. It is the largest effect in both studies, it is now confirmed on fresh queries, and it needs no
   graph: exemplar search goes from 0.07 to 0.58 nDCG@10, recommendation from 0.49 to 0.58.
2. **Do not add graph expansion to ranking.** Three families in two studies, with and without the pattern links,
   and no Holm-adjusted gain. Evidence questions remain the closest (+0.02 here, +0.10 in the first study), so a
   further evidence-specific test is the only graph question left open.
3. **Keep the links for navigation and for course building, not for ranking.** A designer or agent reading a
   pattern now reaches the designs that run it, and a design reaches its pattern's phases and elements. That is
   what the spec side and LearnerSim use, whatever the ranking result.

## Limits

No person graded any pair, so nothing checks whether the text-reading judge under-rates a design relevant through
its pattern rather than its wording, the study's main limit as in the first study. The tune split's judgments
were carried over from the first study, made on page text that has since gained a `## Patterns Used` line on 888
designs. The 80 test queries were written by the agent.

## Cost

About $6.60: embeddings $0.53, routing $0.05, relevance judging $5.02, second judge $0.98.
