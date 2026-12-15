# Graph search for evidence questions: pre-registration

Written 2026-12-15, after the wiki changes below were committed and before any ranker was run on them. This
file, `subjects.ndjson` and `queries.ndjson` are committed together before any ranking, judgment or result
file. After that a change goes in `DEVIATIONS.md` with its date and reason, and this file is not edited.

## Why a third test

Two studies have asked whether typed graph expansion helps search. For evidence questions (family B: "what is
the evidence for and against X"), both leaned the same way and neither was large enough to decide:

| Study | Test queries | G2-route − S, balanced recall@50 [95% CI] | Decision |
|---|---|---|---|
| `graph-tasks` (2026-12-14) | 40 | +0.095 [0.020, 0.162] | missed the Holm threshold |
| `graph-relinked` (2026-12-15) | 20 | +0.020 [−0.000, 0.044] | not supported |

Families A and D are settled for now (no gain, and the kind filter is what helps), so this test spends its whole
error budget on B, with three times the test queries of the last study.

Since the last study the wiki has changed in ways that add edges the expansion can follow:

- strategies linked to the patterns whose phases they carry out (`scripts/link_design_patterns.py --strategies`,
  two models agreeing, written to the strategy's `## Related Patterns`);
- 29 new element pages for phases the mined patterns named but the wiki lacked
  (`scripts/write_gap_elements.py`), each citing the claims behind it, and the patterns relinked to them;
- phases and elements on 51 of the 54 original patterns (`scripts/sequence_designs.py --patterns`);
- 239 design-pattern links that only a third model had settled, removed.

The counts at the study's commit are recorded in `wiki-state.json` when the graph is built.

## Question

For evidence questions, with every list kept to claims (the kinds family B asks for, as the deployed search now
does), does typed graph expansion find more of the relevant claims in the top 50 than embedding search alone?

## Systems

The re-test's code and systems (`scripts/search_graph_tasks.py` with `GRAPH_STUDY=graph-evidence`,
`GRAPH_SEED=20261216`, `RELINKED=1`, `GRAPH_DRAW_FAMILIES=B`, `GRAPH_ID_PREFIX=e`,
`GRAPH_CARRIED_FROM=eval/search/graph-relinked/judgments.ndjson`, `GRAPH_HYPOTHESES="B:G2-route - S"`). Every
list is filtered to the kinds of the query's routed family, as in the re-test.

- **S:** embedding similarity, top 200, filtered.
- **G2-route:** typed graph expansion with the routed family's tuned weights, filtered.
- **S-unfiltered, G1, G2, K:** reported only.

The page text, embedding model (`qwen/qwen3-embedding-8b`), edge types and hyperparameter grid are the re-test's.
Every page is re-embedded at this study's commit and the typed graph rebuilt from its `reverse-index.json`.

## Queries

**Tune: the re-test's 240 queries**, all four families, with its relevance judgments carried over. Its 80 test
queries were scored once and are spent, so they are used only for tuning here. Tuning every family, not only B,
is needed because G2-route uses the routed family's weights, and the router can send an evidence question to
another family. Pages changed since the re-test keep their judgments: the changes add links and sections, and a
page's relevance to a question turns on what it says about the subject. New pages in a pool are judged fresh.

**Test: 60 new family-B queries**, written by the agent (`written_by: claude/unspecified`) from a seeded draw
(seed 20261216) of canonical principles, patterns and elements at this commit, before any ranker is run and
without consulting any search result. Half are `named`, half `described`, in the re-test's wording rules.

`queries.ndjson` holds the 240 tune queries (marked `split: tune`, `from_study: graph-relinked`) and then the 60
test queries (`split: test`).

## Judging

The re-test's judge, prompt, rubric and model (`openai/gpt-5.6-luna`) for every new query-page pair. The pool is
the union of each system's top 50 filtered list, plus the expansion candidates. A second judge
(`z-ai/glm-5.3-flash`) grades a seeded 15% sample of the new pairs; kappa is reported. No person grades.

## Decision rule

One confirmatory comparison: **G2-route − S on balanced recall@50, family B, test queries.** Paired bootstrap
over test queries (10,000 resamples, seed 20261216), one-sided at 0.025. It is **supported** when the lower end
of the bootstrap distribution at 0.025 is above zero. If fewer than 30 test queries have any relevant page, the
comparison is not testable and the report says so.

**Interpretation fixed now.**

- Supported: the recommendation is to offer graph expansion for evidence questions only (the MCP server's
  `intent: evidence`), and to leave every other intent as it is.
- Not supported, with a point estimate below +0.02: graph expansion is dropped from the search roadmap, and the
  proposal in CLAUDE.md is closed.
- Not supported, with a point estimate at or above +0.02: the report says the effect, if there is one, is too
  small to find with 60 queries, and recommends no further test.
- In every case the report gives how many edges of each type the tuned expansion traversed for the test
  queries, and how many of the pages those edges reached were added or relinked since the re-test.

## Cost

Relevance judging of the new pairs, about 10,000 to 15,000, $2 to $4; re-embedding every page, about $0.55;
router and second judge under $1.
