---
type: claim
title: "Retention interval moderates the testing effect: effects are larger after a day or more than at shorter intervals, where individual studies vary from reliable to null or reversed"
description: "Retention interval moderates the testing effect: effects are larger after a day or more than at shorter intervals, where individual studies vary from reliable to null or reversed"
id: retention-interval-moderates-testing-effect
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-13
evidence_strength: weak
newest_evidence: 2014
source_checked: 2026-10-20
sources:
  - id: rowland-2014
    resource: "https://doi.org/10.1037/a0037559"
    title: "Rowland, C. A. (2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. *Psychological Bulletin, 140*(6), 1432–1463. [doi:10.1037/a0037559](https://doi.org/10.1037/a0037559)"
    author: Rowland, C. A.
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: 3
  - id: toppino-cohen-2009
    resource: "https://doi.org/10.1027/1618-3169.56.4.252"
    title: "Toppino, T. C., & Cohen, M. S. (2009). The testing effect and the retention interval. *Experimental Psychology, 56*(4), 252-257. [doi:10.1027/1618-3169.56.4.252](https://doi.org/10.1027/1618-3169.56.4.252)"
    author: "Toppino, T. C., & Cohen, M. S."
    q: 3
    i: "?"
    n: not given in the abstract
    kind: causal
    rigour: "?"
---

# Retention interval moderates the testing effect: effects are larger after a day or more than at shorter intervals, where individual studies vary from reliable to null or reversed

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r?`, 1 quant-synthesis `r3` · `q3` · n=not given in the abstract
> **Currency** · newest study 2014 · checked against its sources 2026-10-20 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i?` In Rowland's meta-analysis, testing effects were larger with retention intervals of at least 1 day (g = 0.69) than under 1 day (g = 0.41), but still reliable at short intervals; individual studies at intervals of minutes range from reliable effects to null or reversed ones. [→ Rowland 2014](#rowland-2014)
`q3 i?` Two experiments that removed or reduced differences between the study and test conditions of earlier work still found that testing beats further study only after a longer interval. [→ Toppino & Cohen 2009](#toppino-cohen-2009)

## Evidence

### Rowland 2014

Rowland, C. A. (2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. *Psychological Bulletin, 140*(6), 1432–1463. [doi:10.1037/a0037559](https://doi.org/10.1037/a0037559)

`q3 · i?` · `quant-synthesis · r3`

Meta-analytic review of testing versus restudy (159 effect sizes from 61 studies). Its introduction summarises the literature: there is substantial agreement that testing effects emerge after days or weeks, many researchers have seen smaller, null or reversed effects at intervals of minutes, and numerous other studies show reliable effects at those intervals, so the form of the interaction "has not been firmly established". The meta-analysis's own categorical moderator analysis found larger effects at intervals of at least 1 day (g = 0.69, CI [0.56, 0.81]) than under 1 day (g = 0.41, CI [0.31, 0.51]), and the authors conclude that "testing reliably benefits retention compared with restudy even at short intervals." No single magnitude for the moderation itself is printed, so `i?`.

> "many researchers have observed that testing effects are of lesser magnitude, null, or even reverse to restudy advantages, at short retention intervals on the order of minutes"

### Toppino & Cohen 2009

Toppino, T. C., & Cohen, M. S. (2009). The testing effect and the retention interval. *Experimental Psychology, 56*(4), 252-257. [doi:10.1027/1618-3169.56.4.252](https://doi.org/10.1027/1618-3169.56.4.252)

`q3 · two laboratory experiments` · `i? · no effect size reported` · `n=not given in the abstract` · `causal · r?`

Read from the published abstract, not the full text. The authors argued that earlier reports of the pattern could be explained by other differences between the study and test conditions. They “eliminated or minimized” these and still found the interaction with retention interval. The abstract gives no figures or intervals.

> "In two experiments, we eliminated or minimized the confounds that rendered the previous findings equivocal and still obtained the critical interaction."

## Studies bearing on this claim

<!-- synthesis:start -->
*How does the benefit depend on the delay before the final test?* This table gathers the studies behind this claim and the 15 narrower claims that bear on it: **10 distinct studies** (4 causal, 3 review, 2 quant-synthesis, 1 theoretical), `q2`–`q4`, 4 of 10 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Rowland 2014](https://doi.org/10.1037/a0037559) | q3 · quant-synthesis · r3 | i? | this claim |
| [Adesope 2017](https://doi.org/10.3102/0034654316689306) | q4 · quant-synthesis · r2 | i2 | [The testing effect is largest at a retention interval of 1–6 days (g = 0.82) and robust ac](retention-interval-one-to-six-days-largest.md) (qualifies) |
| [Karpicke 2017](https://doi.org/10.1016/b978-0-12-809324-5.21055-9) | q2 / q3 · review · r3 | i2 · medium effect, g = 0.69; i2 · medium effect, g = 0.41; i? | [Retrieval practice effects are larger at retention intervals greater than 1 day (g = 0.69)](retrieval-practice-effects-larger-at-retention-intervals-over-one-day.md) (qualifies); [Retrieval practice produces reliable positive effects at short delays, although some forge](retrieval-practice-effects-occur-at-short-delays-when-final-tests-avoid-ceiling.md) (qualifies); [Benefits of retrieval practice have persisted for 6 months in medical students and 9 month](retrieval-practice-benefits-persist-six-to-nine-months.md) (supports); [Repeated retrieval practice alters the rate at which learned items are forgotten, accordin](repeated-retrieval-alters-the-rate-of-forgetting.md) (supports); [Repeatedly recalling a text without feedback or rereading produces the best one-week reten](repeated-recall-without-feedback-beats-repeated-study-at-one-week-but-not-five-minutes.md) (supports) |
| [Carpenter 2022](https://doi.org/10.1038/s44159-022-00089-1) | q2 · review · r? | i? | [Spaced retrieval practice (successive relearning) produced multi-year retention of foreign](spaced-retrieval-multiyear-vocabulary-retention.md) (supports) |
| [Nero 2021](https://doi.org/10.24191/ajue.v17i4.16222) | q3 · causal · r2 | i? | [Final-test reading comprehension after retrieval practice does not differ significantly be](retrieval-practice-reading-comprehension-no-significant-retention-interval-difference.md) (qualifies); [The effect of retrieval practice format on reading comprehension does not differ significa](retrieval-format-by-retention-interval-interaction-not-significant.md) (qualifies) |
| [Soderstrom 2015](https://doi.org/10.1177/1745691615569000) | q2 · review · r3 | i? | [Retrieval practice (testing) often appears no better than restudying in the short term but](testing-effect-learning-performance-dissociation.md) (supports) |
| [Carpenter et al. 2008](https://doi.org/10.3758/mc.36.2.438) | q3 · causal · r2 | i2; i? | [Testing reduces the rate of forgetting more than restudying according to power-function fi](testing-reduces-forgetting-rate-mixed-methods.md) (qualifies) |
| [de Jonge 2015](https://doi.org/10.1007/s10648-015-9300-z) | q3 · causal · r2 | i2; i3; i? | [For incoherent text presented as a list of facts, testing slows the rate of forgetting com](incoherent-material-testing-slows-forgetting.md) (supports); [For a highly coherent text, taking a fill-in-the-blank practice test yields no retention b](coherent-text-no-testing-benefit-fill-in-blank.md) (counts against) |
| [Katharina Scheiter 2026](https://doi.org/10.1016/j.learninstruc.2026.102417) | q2 · theoretical · r3 | i? | [Retrieval practice improves delayed but not immediate performance, consistent with a desir](retrieval-practice-delayed-not-immediate-benefit.md) (supports) |
| [Carrier 1992](https://doi.org/10.3758/bf03202713) | q3 · causal · r2 | i? | [The retrieval (TTST) advantage appeared at both short (5 min) and long (24 h) retention de](ttst-advantage-not-different-at-5min-24h.md) (counts against) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Several candidate moderators show no reliable effects: retention interval, test type, presentation mode, and publication status](interleaving-null-moderators-retention-test-presentation.md) — related
- [The pretesting effect on text memory grows with retention interval, being largest at one week](pretesting-effect-grows-with-retention-interval.md) — a narrower finding that bears on this claim
- [Retrieval practice improves long-term retention](retrieval-practice-improves-retention.md) — related
- [Retrieval practice effects are larger at retention intervals greater than 1 day (g = 0.69) than at intervals less than 1 day (g = 0.41) in Rowland's (2014) meta-analysis](retrieval-practice-effects-larger-at-retention-intervals-over-one-day.md) — related
- [The testing effect is largest at a retention interval of 1–6 days (g = 0.82) and robust across all intervals](retention-interval-one-to-six-days-largest.md) — related
- [The retrieval (TTST) advantage appeared at both short (5 min) and long (24 h) retention delays, with no reliable evidence that it differed between them](ttst-advantage-not-different-at-5min-24h.md) — reports the opposite
- [Retrieval practice produces reliable positive effects at short delays, although some forgetting must set in so that the final test is not at ceiling](retrieval-practice-effects-occur-at-short-delays-when-final-tests-avoid-ceiling.md) — related
- [Learning-technique effects do not shrink across test delays from the same day to six months](learning-technique-effects-stable-over-test-delays-up-to-six-months.md) — reports the opposite
- [Retrieval practice produces better retention than restudying, with meta-analytic reviews reporting people 2.5 times as likely to remember tested information and medium-to-large classroom effects](retrieval-practice-beats-restudying.md) — related
- [The effect of retrieval practice format on reading comprehension does not differ significantly between an immediate and a three-week-delayed final test](retrieval-format-by-retention-interval-interaction-not-significant.md) — related
- [Repeated retrieval practice alters the rate at which learned items are forgotten, according to learn-to-criterion studies and forgetting-curve analyses the chapter reviews](repeated-retrieval-alters-the-rate-of-forgetting.md) — related
- [Testing benefits retention over a conservative restudy control, establishing the testing effect as robust](testing-effect-robust-versus-restudy-control.md) — related
- [Testing effect disappears for a coherent complex text but reappears, as reduced forgetting, when the same sentences are scrambled](testing-effect-disappears-coherent-text-reappears-scrambled.md) — related
- [Shorter retention intervals predict higher quiz grades, and the positive association between spacing and quiz grades did not vary significantly with retention interval](retention-interval-no-spacing-interaction.md) — related
- [Final test scores were significantly lower than practice test scores over retention intervals of three to six weeks in a single-group pre-test/post-test study with no comparison group](final-test-lower-than-practice-scores.md) — related
- [Overall forgetting rates are similar for item and associative recognition over retention intervals up to 7 days](item-associative-similar-long-term-forgetting.md) — related
- [Classroom retrieval practice benefits are larger at shorter delays (1-3 days) than end-of-semester delays, opposite to laboratory findings](classroom-delay-shorter-larger-benefit.md) — reports the opposite
- [No evidence of forgetting was found over the 10-day retention interval compared with the 10-min interval](ci-no-forgetting-ten-day-interval.md) — related
- [Environmental context effects are larger after retention intervals of one day to one week than after shorter intervals](long-retention-interval-larger-context-effects.md) — related
- [Full text shows no retention advantage over summaries, and by 6 to 12 months the summary advantage is no longer significant](no-text-retention-advantage-over-summaries.md) — related
- [Story-to-test interval does not significantly moderate word comprehension](story-test-interval-not-a-moderator.md) — related
