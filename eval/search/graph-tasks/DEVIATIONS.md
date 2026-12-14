# Deviations from the pre-registration

`PREREGISTRATION.md` was frozen in PR #704 (merged 3ee5fe98a9f) before any ranker ran. Everything
below departs from it or fills a gap it left. None changes the queries, the split, the judge
prompts, the primary metrics or the decision rule.

## Token caps and empty replies (implementation fault, repaired)

The pre-registration says a reply that fails to parse is retried once and a second failure is
recorded as missing. Three times a token cap the code set, not the model, caused the "failures":

1. **Routing and tag extraction.** The router model sometimes returned empty content; `chat()`
   treated that as an HTTP failure and slept through six retries, stalling the run. Empty content is
   now returned as a reply, so the parse check decides and retries once. Router and tag calls use
   `max_tokens` 1000.
2. **Relevance judging, round 1.** The judge reasons before it answers. At the 120-token cap the code
   set, it spent the whole budget reasoning on 8,103 of 14,698 pairs and returned nothing. Tested on
   one such pair: empty at 120 tokens, a grade at 1,000. The cap was raised to 1,000, the 8,103 empty
   records were removed (the raw file is kept outside the repo), and only those pairs were judged
   again with the same model, prompt and temperature. Recording 55% of the pool as missing would have
   made every metric meaningless.
3. **Answer judging.** On prompts holding two full answers the answer judge's reasoning sometimes ran
   past 1,000 tokens. 186 of 320 judgments were empty after the first run and 107 after a second; the
   cap was raised to 4,000 and the empties judged again, leaving 76 of 80 queries judged per
   comparison. The answers themselves were never regenerated.

The second judge's agreement sample has the same shadow: 1,918 of the 2,505 pairs it was given
returned a grade. Agreement is reported on those.

## Tuning by coordinate ascent

The pre-registration fixes the grid (m, hops, λ in steps of 0.1, edge weights in {0, 0.5, 1}) but
not the search over it, which is too large to enumerate. Tuning runs coordinate ascent over the grid
from two fixed starts (the default parameters and all-zero graph weights) and keeps the better tune
score. Ties go to the simpler setting, so a family where the graph never helps lands on λ = 0, which
is G2 = S.

## Readings the pre-registration left open

- **G1, literally.** G1 is S's top m plus their one-hop neighbours, ranked by S, then filled from S.
  Ranking the neighbours by S means a neighbour only moves up if its S score beats S's own list, so
  G1's top 10 equals S's top 10 wherever S's top 200 already holds the high scorers. G1 differs from S
  only at depth (recall@50 in family B). This is the system as written; it is reported, not repaired.
- **`patterns_used` is traversed in both directions**, design → pattern and pattern → design, like
  every other edge type.
- **The hop-2 term** adds 0.5 × the edge-type features of pages reached through hop-1 pages, weighted
  by the hop-1 pages' S scores.
- **Candidate caps.** G2 scores S's top 200, the top 300 pages by expansion score and the top 300
  situation rows; nothing outside those is ranked.
- **Pooling is restricted to the answering kinds** of each family, and the expansion candidates are
  capped as above, so the pool cannot grow without bound.
- **Family B with no direction.** Where a query's relevant claims carry no direction from the judge,
  balanced recall falls back to plain recall@50 over the relevant claims.

## Exploratory metric added after round 1 (never decides)

Searches return mostly claims. Under the frozen metrics a claim in an exemplar query's top 10 scores
as a miss, so every system scored near zero on family D (S 0.038) and the family could not
discriminate. An exploratory variant keeps only the kinds each family asks for (A: patterns,
strategies, designs, principles; D: designs, products) before scoring. Round 2 also pooled each
system's top 20 pages of those kinds so the variant rests on judged pages. It is reported beside the
confirmatory result and plays no part in the decision.

## Study 1 dropped every strategy-sourced edge

Found while building this study's graph: study 1's (`eval/search/signals/`) folder-to-kind map had no
entry for `strategies`, so all 61,038 edges whose source is a strategy page were missing from its T
and H graph. This study's map includes them. Study 1's conclusion on H (tuned weight 0) was drawn on
the incomplete graph; its S result does not depend on the graph.
