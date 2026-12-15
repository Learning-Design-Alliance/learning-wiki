# Graph search after linking designs to patterns: pre-registration

Written 2026-12-15, after the wiki changes below were made and before any ranker was run on the changed
wiki. This file, `subjects.ndjson` and `queries.ndjson` are committed together before any ranking,
judgment or result file. After that a change goes in `DEVIATIONS.md` with its date and reason, and this
file is not edited.

## Why a re-test

The graph-task study (`eval/search/graph-tasks/`, 2026-12-14) found that typed graph expansion did nothing
for recommend (A) and exemplar (D) questions, because the edge it needed barely existed: 18 of 6,889
designs linked one of 54 patterns. Its one sizeable effect was exploratory: keeping only the kinds a
question asks for took exemplar search from 0.04 to 0.53 nDCG@10 and recommendation from 0.44 to 0.58.
The maintainer's order (2026-12-14): mine patterns from designs and strategies and link designs to them
before any re-run. That is now done:

- patterns mined from the designs and strategies (`scripts/mine_patterns.py --mine`, `--join`) and written
  as pages (`scripts/write_mined_patterns.py`);
- every design judged against its nearest patterns by two models, and the links both agree on written to
  its `## Patterns Used` and the pattern's `## Examples` (`scripts/link_design_patterns.py --all`).

The counts at the commit this study runs on are recorded in `wiki-state.json` when the graph is built.

## Question

On the changed wiki, and with every system's list kept to the kinds the question asks for:

- does typed graph expansion now beat embedding search for recommend, evidence and exemplar questions;
- and does keeping to the asked-for kinds beat the unfiltered list, as the first study's exploratory
  result suggests?

## Systems

The first study's systems and code (`scripts/search_graph_tasks.py`, run with `GRAPH_STUDY=graph-relinked`,
`GRAPH_SEED=20261215`, `RELINKED=1`), with one change: **each list is filtered to the kinds that answer the
query's routed family** (A: patterns, strategies, designs, principles; B: claims; C: any kind; D: designs and
products). The router is the first study's fixed prompt and model, so the filter is what a deployed search
could do. Filtering by the routed family, not the true one, is deliberate: a live search does not know the
family.

- **S-unfiltered:** embedding similarity, top 200, every kind (the first study's S).
- **S:** S-unfiltered, filtered.
- **G2-route:** typed graph expansion with the family's tuned weights, chosen by the router, filtered.
- **G1, G2, K:** as in the first study, filtered; reported only.

The page text, the embedding model (`qwen/qwen3-embedding-8b`), the edge types and the hyperparameter grid
are the first study's. Every page is re-embedded at this study's commit, and the typed graph is rebuilt from
its `reverse-index.json`.

## Queries

**Tune: the first study's 160 queries**, all of them, with their relevance judgments carried over (the
pages' text changed only by an added `## Patterns Used` line on linked designs, and by the new pattern
pages, which are judged fresh). The first study's test queries were scored once and are now spent, so they
are used only for tuning here. `queries.ndjson` holds all 240 queries: the 160 marked `split: tune` and
`from_study: graph-tasks`, then the 80 new ones marked `split: test`. `judgments.ndjson` starts as a copy of
the first study's 16,509 judgments; every pair judged here is appended to it.

**Test: 80 new queries, 20 per family**, written by the agent (`written_by: claude/unspecified`) from a new
seeded draw (seed 20261215), before any ranker is run on the changed wiki and without consulting any search
result. The draw follows the first study's rules: family A draws a learner, setting and goal combination from
the `evidence-dimensions.json` tags; B, C and D draw their subject from the canonical principles, patterns,
elements and theories at this commit, so the new patterns can be drawn. Half of each family is `named`, half
`described`.

## Judging

The first study's judge prompt, rubric and model (`openai/gpt-5.6-luna`) for every new query-page pair. Pooling
is the union of each system's top 50 **filtered** list, plus the expansion candidates, as before. A second judge
(`z-ai/glm-5.3-flash`) grades a seeded 15% sample of the new pairs; kappa is reported. No person grades.

## Decision rule

Paired bootstrap over test queries (10,000 resamples, seed 20261215), one-sided, Holm across these five
confirmatory comparisons at family-wise 0.025:

| # | Family | Comparison | Metric |
|---|---|---|---|
| H1 | A. Recommend | G2-route − S | nDCG@10 |
| H2 | D. Exemplars | G2-route − S | nDCG@10 |
| H3 | B. Evidence | G2-route − S | balanced recall@50 |
| H4 | A. Recommend | S − S-unfiltered | nDCG@10 |
| H5 | D. Exemplars | S − S-unfiltered | nDCG@10 |

A comparison is **supported** when its Holm-adjusted lower bound is above zero. Family C is scored and
reported (G2-route − S, nDCG@20) and decides nothing. A family with fewer than 10 test queries having any
relevant page is not testable, and its comparisons drop out of the Holm set.

**Interpretation fixed now.** If H1 or H2 fails, the report says how many design-pattern edges the tuned
expansion actually traversed for the test queries, so a failure for lack of edges is not read as a failure of
graph retrieval. If H4 and H5 succeed and H1 and H2 do not, the recommendation is to ship the kind filter
without the graph for those families.

## Not repeated

The secondary answer-quality outcome is not run: in the first study it could not separate systems whose lists
were nearly identical, and no decision rests on it.

## Cost

Relevance judging of the new pairs, about 15,000 to 25,000, $3 to $5; re-embedding every page, $0.55; router
and second judge under $1.
