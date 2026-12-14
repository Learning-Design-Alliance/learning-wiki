# Graph-task search study: pre-registration

Written 2026-12-14, before any ranker in this study was built or run. This file and
`queries.ndjson` are committed together before any ranking, judgment or result file. After that
a change goes in `DEVIATIONS.md` with its date and reason, and this file is not edited.

## Why a second study

The first study (`eval/search/signals/`) scored one list of 10 pages per query. On that task,
explicit links (T) and the block model (H) added nothing over a strong embedding (S). Three
features of that design limited what it could find:

1. **It tested one task.** Designers ask for a recommendation that fits a situation, for every
   piece of evidence on a question, or for exemplars. None of those is one ranked list of 10
   pages.
2. **It ignored link types.** T treated every link alike. The links carry most of the wiki's
   structure: which claims a page cites, whether each one supports or contradicts it, which
   learner variable a claim speaks to, and which situation row a claim backs.
3. **It used the graph only to score pages.** Graph-based systems typically use the graph to
   decide what to fetch next, not to add a score.

This study tests the graph where it should matter: four task families taken from how people
use the wiki, typed graph expansion as a retrieval step, and answer quality per token as well
as ranking.

## Question

For each of four task families, does semantic retrieval followed by typed graph expansion
(system G) find better material than semantic retrieval alone (system S)?

## The four task families

Each family has its own answer shape and its own primary metric.

| Family | Typical question | Kinds that answer it | Primary metric |
|---|---|---|---|
| **A. Recommend** | "What is the most effective strategy, pattern or design for these learners, in this context, for these goals?" | patterns, strategies, designs, principles | nDCG@10 on graded fit (below) |
| **B. Evidence** | "What is all the evidence for or against X?" | claims | balanced recall@50: the mean of recall for supporting claims and recall for contradicting or qualifying claims |
| **C. Explain** | "What do we know about theory or principle Y?" | the page on Y, the claims it rests on, the theories and principles beside it | nDCG@20 |
| **D. Exemplars** | "What are effective examples of Z I could use as exemplars?" | designs and products, with their evidence | nDCG@10 on graded exemplar quality |

Family B scores recall of supporting and contradicting claims separately and averages them, so
a system cannot score well by finding only the claims that use the question's own wording. The
contradicting ones are usually phrased differently.

## Queries

40 queries per family, 160 in all. Each records `family`, `phrasing`, `written_by`,
`written_at` and the seeded draw it came from.

To keep the query writer from choosing topics that suit one system, every query's subject is
drawn at random, with seed 20261214, before it is written:

- **A:** a learner combination (age or population band, expertise), a setting and a goal type,
  drawn from the tags in `evidence-dimensions.json`. Combinations no situation row uses are
  kept: a real designer asks about them too.
- **B:** X is drawn from the canonical principles, patterns and elements (54 + 175 + 364 pages).
- **C:** Y is drawn from the canonical theories and principles (208 + 175).
- **D:** Z is drawn from the canonical patterns, elements and principles, as the approach the
  exemplar should use.

Within each family, half the queries name the subject by its page title (`named`). The other
half describe it without the title words (`described`), so that matching words cannot carry
the result.

**All 160 are written by the agent** (`written_by: claude/unspecified`), the maintainer's choice
on 2026-12-14. Each is written from its drawn subject alone, before any ranker exists, and no
search result is consulted while writing.

The split is half tune and half test, stratified by family and phrasing, seed 20261214. Every
choice is made on tune. Test is scored once.

## Systems

All systems search every content page at one fixed commit. S uses qwen3-embedding-8b, the
model the first study chose.

- **K:** the current MCP keyword search. Reported for reference only; no decision rests on it.
- **S:** embedding similarity, top 200.
- **G1, untyped expansion:** S's top *m* pages, plus their one-hop neighbours, re-scored by
  embedding similarity. G1 separates the value of following links from the value of the
  link types.
- **G2, typed expansion (the system under test):** S's top *m* pages, then edges chosen by
  type:
  - From a principle, pattern, element, theory or strategy: the claims it cites, carrying
    their marker (`+`, `~`, `-`; S, M, W).
  - From a claim: the pages that cite it (reverse index), its `## Related Claims`, and its
    learner-variable links.
  - From a design: its `## Patterns Used` and the claims it cites.
  - From the situation index: rows whose tags match tags extracted from the query, and the
    claims and pages behind those rows.

  Candidates are scored by
  score = S + λ_edge · (edge-type weight) · (marker strength) + λ_sit · (situation-tag match),
  fitted on tune.
- **G2-route:** G2, but each query is first classified into a family by one fixed prompt, and
  the edge-type weights fitted for that family are used. This is the deployable version,
  because a live search does not know the family. The router's accuracy on test is reported.

Hyperparameters fitted on tune, per family:
- *m* ∈ {5, 10, 20}
- hops ∈ {1, 2}
- λ_edge and λ_sit on a grid of step 0.1 from 0 to 1
- edge-type weights from {0, 0.5, 1}

Tag extraction for the situation index is one fixed prompt, written into `prompts/` before
freezing.

H is not tested again in the confirmatory analysis. A mixed-membership block model (a page may
belong to several communities) may be run as an exploratory arm, labelled exploratory.

## Relevance judging

- **Pooling:** the union of each system's top 50 for every query, plus every page G1 and G2
  expanded to.
- **Judge:** one fixed model grades each query–page pair 0–3 against a rubric for the family:
  - **A:** grade 3 if the page recommends an approach and its evidence speaks to these learners,
    this setting and this goal. Grade 2 if two of the three fit. Grade 1 if it is on topic only.
  - **B:** whether the claim bears on X, and its direction: supports, contradicts or qualifies.
    A claim the judge marks as bearing on X counts as relevant, whatever its direction.
  - **C:** centrality to what is known about Y.
  - **D:** whether the page is a concrete design or product using Z, with evidence about its
    effect (grade 3) or without it (grade 2).
- **What the judge sees:** the page's own text (title, kind, description, body up to a limit),
  never the link that brought it in or which system found it.
- **Second judge:** a different model grades a seeded 15% sample. Quadratic-weighted kappa,
  plus agreement at the cut each family uses, are reported.
- **No person grades any pair** (the maintainer's choice, 2026-12-14). So nothing checks
  whether a text-reading model judge under-rates pages that are relevant through a link rather
  than through wording. The report states this as the study's main limit. Two partial checks
  are run instead, and both are reported:
  - Agreement of the second judge, broken down by which system first found the page (S alone,
    or G1 or G2 only).
  - For pages only G2 found, the judge's grade compared between pages reached through a
    `+` or `-` marked claim edge and pages reached through an unmarked link.

## Secondary outcome: answers within a token budget

For each test query and each of S, G2 and G2-route, a fixed answering model writes an answer
from that system's retrieved pages only, within a fixed context budget of 12,000 tokens. A
judge model compares the answers in pairs, with order randomised and the systems hidden. It
judges on a rubric for the family:
- the answer is correct as far as the pages show;
- it cites claims;
- it states contradicting evidence (B and C);
- it fits the stated learners and context (A);
- it gives concrete exemplars (D).

Win rates are reported with bootstrap intervals, alongside tokens used. This tests the claim
that graph retrieval gives better synthesis at lower cost. No keep or drop decision rests on it.

## Decision rule

Per family, on test, a paired bootstrap over queries (10,000 resamples, seed 20261214):

- **Confirmatory:** G2-route against S on the family's primary metric. Graph expansion is
  recommended for a family only if the lower end of the 95% interval of the gain is above zero.
  The interval is Holm-adjusted across the four families.
- **Reported:** G2 against S (the ceiling with a perfect router), G2 against G1 (do the types
  matter), and every system against K.

The result per family is one of:
- recommended;
- not recommended;
- not testable, if fewer than 10 test queries in the family have any relevant page.

Interpretation fixed now: family D depends on links from designs to patterns. Only 51 of the
6,890 design pages link a pattern. If D fails, the report says whether the edges G2 needed were
missing. That would point at a gap in the wiki's links, not a weakness of graph retrieval.

## Models, prompts and the draw (fixed now)

- **Subjects:** `subjects.ndjson`, drawn by `scripts/search_graph_tasks.py draw` with seed 20261214. The
  canonical pools held 175 principles, 54 patterns, 364 elements and 208 theories (hypothesis pages
  excluded). In family A, `named` queries use the tag vocabulary ("novice", "online self-paced");
  `described` queries state the same situation in plain words.
- **Prompts:** `prompts/router.txt`, `prompts/situation-tags.txt`, `prompts/judge.txt`, `prompts/answer.txt`,
  `prompts/answer-judge.txt`. They are fixed now. A prompt that fails to parse is retried once, and a second
  failure is recorded as missing, never filled in.
- **Models**, all through OpenRouter at temperature 0:
  - router and tag extraction: `z-ai/glm-5.3-flash`
  - primary relevance judge: `openai/gpt-5.6-luna`
  - second relevance judge: `z-ai/glm-5.3-flash`
  - answering model: `openai/gpt-5.6-luna`
  - answer judge: `z-ai/glm-5.3-flash`, run on each pair in both orders. A pair counts as a win only
    when both orders agree; otherwise it is a tie.
- **Embedding:** `qwen/qwen3-embedding-8b`, with page text built exactly as in study 1.

## Cost and size

The figures below are estimates from study 1's rates.
- **Relevance judging:** about 25,000–35,000 pairs, $3–5.
- **Second judge:** about $0.50.
- **Answers and pairwise judging:** about 80 test queries × 3 systems, roughly $5–10.
- **Embeddings:** the vectors from study 1 are reused if the commit's pages are unchanged, and
  re-embedding changed pages costs under $1.
- **Total:** under $20, and about a day of running.

## Files

All files go in `eval/search/graph-tasks/`:
- `PREREGISTRATION.md`
- `subjects.ndjson` and `queries.ndjson`
- `prompts/` (router, tag extraction, judge rubrics, answer prompt)
- `DEVIATIONS.md`
- `judgments*.ndjson`
- `results.json`
- `REPORT.md`

The code is `scripts/search_graph_tasks.py`. Large intermediates go to
`eval/runs/search-graph-tasks/`, which is ignored.
