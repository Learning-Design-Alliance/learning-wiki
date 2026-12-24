---
type: claim
title: The interleaving benefit is not caused by spacing, and the benefit extends to delayed tests
description: The interleaving benefit is not caused by spacing, and the benefit extends to delayed tests
id: interleaving-not-spacing-persists-over-delay
status: review
generated:
  by: "process:article-ingest"
  at: 2026-11-02
evidence_strength: moderate
newest_evidence: 2021
sources:
  - id: jonathan-firth-2021
    resource: "https://doi.org/10.1002/rev3.3266"
    title: "Jonathan Firth, Ian Rivers and James Boyle. (2021). A systematic review of interleaving as a concept learning strategy. Review of Education. https://doi.org/10.1002/rev3.3266"
    author: Jonathan Firth, Ian Rivers and James Boyle
    q: 2
    i: "?"
    kind: quant-synthesis
    rigour: 2
  - id: taylor-rohrer-2010
    resource: "https://doi.org/10.1002/acp.1598"
    title: "Taylor, K., & Rohrer, D. (2010). The effects of interleaved practice. *Applied Cognitive Psychology, 24*(6), 837–848. [doi:10.1002/acp.1598](https://doi.org/10.1002/acp.1598)"
    author: "Taylor, K., & Rohrer, D."
    q: 3
    i: 3
    n: 24
    kind: causal
    rigour: 1
---

# The interleaving benefit is not caused by spacing, and the benefit extends to delayed tests

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r1`, 1 quant-synthesis `r2` · `q2`–`q3` · `i3` large · n=24
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Studies holding spacing constant across interleaved and blocked conditions found the interleaving benefit persists, and delayed-test studies found no significant interaction between schedule and immediate/delayed testing. [→ Jonathan Firth 2021](#jonathan-firth-2021)

`q3 i3` In a randomised experiment that held the gap between same-kind problems equal (filler tasks in the blocked condition), interleaved mathematics practice more than doubled fourth-graders' scores on a next-day test of new problems (77% vs. 38%, d = 1.21). [→ Taylor & Rohrer 2010](#taylor-rohrer-2010)

## Evidence

### Jonathan Firth 2021

Jonathan Firth, Ian Rivers and James Boyle. (2021). A systematic review of interleaving as a concept learning strategy. Review of Education. https://doi.org/10.1002/rev3.3266

`q2 · i?` · `quant-synthesis · r2`

Narrative synthesis of seven studies with longer retention intervals (24 hours to 10 days); Zulkiply (2013) and the Carvalho and Goldstone studies directly compared immediate versus delayed retention. The review concludes interleaving "is not an artefact of the spacing effect" and its advantages "can persist across educationally relevant timescales".

> "While performance was (unsurprisingly) somewhat worse after a delay, all three of these studies found no significant interactions between interleaving and an immediate/delayed condition."

### Taylor & Rohrer 2010

Taylor, K., & Rohrer, D. (2010). The effects of interleaved practice. *Applied Cognitive Psychology, 24*(6), 837–848. [doi:10.1002/acp.1598](https://doi.org/10.1002/acp.1598)

`q3 · randomised experiment, not pre-registered` · `i3 · large effect, d = 1.21` · `n=24` · `causal · r1`

Twenty-four fourth-graders (aged 10–11) were randomly assigned to interleaved or blocked practice of four kinds of prism problem in one session. The authors' aim was to remove the confound in earlier interleaving studies, including their own, where interleaved practice was also spaced and blocked practice massed: the blocked group did a filler task between problems so that same-kind problems were separated by the same time (on average 30 seconds in the first phase, 75 seconds in the second) under both schedules. On a test of new problems one day later the interleaved group scored 77% and the blocked group 38% (t(22) = 2.96, p < .01, d = 1.21), while during practice the blocked group was more accurate. The delay was one day only, the sample was small, and group sizes are not printed, so this entry bears on the first half of the claim (not spacing), not on longer delays.

## Studies bearing on this claim

<!-- synthesis:start -->
*Does mixing help because it spaces practice out, or because it puts different kinds side by side?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **5 distinct studies** (4 causal, 1 quant-synthesis), `q2`–`q3`, 3 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Jonathan Firth 2021](https://doi.org/10.1002/rev3.3266) | q2 · quant-synthesis · r2 | i? | this claim |
| [Taylor & Rohrer 2010](https://doi.org/10.1002/acp.1598) | q3 · causal · r1 | i3 · large effect, d = 1.21 | this claim |
| [Monica S. Birnbaum 2013](https://doi.org/10.3758/s13421-012-0272-7) | q3 · causal · r2 | i3; i2; i1 | [Inserting trivia questions between interleaved exemplars impairs inductive learning when i](interrupting-juxtaposition-impairs-inductive-learning.md) (supports); [When exemplars are already interleaved, larger temporal spacing between same-category exem](larger-spacing-better-interleaved-induction.md) (qualifies); [When trivia questions space out exemplars, spacing and interleaving are subadditive: inter](spacing-interleaving-subadditive-interaction.md) (qualifies) |
| [Kang and & Pashler 2012](https://doi.org/10.1002/acp.1801) | q3 · causal · r2 | i? | [Increasing temporal spacing between paintings while keeping a blocked-by-artist sequence p](temporal-spacing-alone-insufficient-for-induction.md) (supports) |
| [Zulkiply 2012](https://doi.org/10.3758/s13421-012-0238-9) | q3 · causal · r2 | i3 | [Interleaving, not temporal spacing, drove the spacing effect in inductive category learnin](interleaving-not-temporal-spacing-critical-induction.md) (supports) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [A greater dose of interleaved mathematics practice produces higher final-test scores than blocked practice across more than a dozen randomized controlled studies](interleaved-practice-higher-delayed-test-scores-rcts.md) — the general claim this finding bears on, with the studies behind it
- [Interleaved practice still gave higher mathematics test scores than blocked practice 30 days after a review (d = 0.79), with no significant change in the benefit from 1 day to 30 days](interleaving-benefit-persists-thirty-days.md) — a narrower finding that bears on this claim
- [Interleaving category examples improves inductive category learning for visual and mathematical materials, but not for expository texts or word categories](interleaving-improves-inductive-learning.md) — a broader claim this one bears on
- [Interleaved practice produces higher mathematics test scores than blocked practice in a classroom experiment](interleaved-practice-higher-math-test-scores.md) — a narrower finding that bears on this claim
- [Interleaved practice provided near immunity against forgetting over a 30-fold increase in test delay](interleaved-practice-near-immunity-forgetting.md) — a narrower finding that bears on this claim
- [Interleaving Improves Discrimination](interleaving-improves-discrimination.md) — related
- [At a 1-day test delay, interleaved practice yields a moderate benefit over blocked practice (d = 0.42)](interleaved-benefit-one-day-delay-d042.md) — a narrower finding that bears on this claim
- [Inserting trivia questions between interleaved exemplars impairs inductive learning when it disrupts juxtaposition of categories, with total spacing held constant](interrupting-juxtaposition-impairs-inductive-learning.md) — related
- [When trivia questions space out exemplars, spacing and interleaving are subadditive: interleaving beats blocking only with contiguous presentation, and spacing helps blocked but not interleaved study](spacing-interleaving-subadditive-interaction.md) — related
- [Interleaved practice improves delayed posttest performance compared with blocked practice](interleaved-practice-improves-posttest-performance.md) — a narrower finding that bears on this claim
- [Interleaving benefits low-skilled students more than high-skilled students when learning math problem categories](interleaving-benefit-low-skilled-students.md) — related
- [Alternating example-practice pairs produce faster and more accurate near-transfer solutions than blocked presentation of examples followed by practice](alternating-example-problem-pairs.md) — related
- [The interleaving benefit appears in three of four problem-type-by-delay comparisons; the slope-problem effect at 1 day was not statistically significant](interleaving-benefit-by-problem-type-and-delay.md) — related
- [When exemplars are already interleaved, larger temporal spacing between same-category exemplars yields better inductive learning than smaller spacing](larger-spacing-better-interleaved-induction.md) — related
- [Interleaving is more effective for materials with a low degree of discriminability](interleaving-effectiveness-low-discriminability.md) — related
- [Perceived learning is higher for blocked than interleaved practice at onset but increases over time for interleaved practice only](perceived-learning-increases-over-time-interleaved.md) — related
- [In Experiment 2, the interleaving benefit on actual test outcomes was not statistically significant, unlike in Experiment 1](interleaving-outcome-benefit-nonsignificant-exp2.md) — a narrower finding that bears on this claim
- [Interleaved practice yields lasting learning effects at delayed posttests in spelling and second-language grammar](interleaving-lasting-learning-delayed-posttests.md) — a narrower finding that bears on this claim
- [Students given interleaved and blocked physics homework reported similar study time, so more studying is an unlikely explanation for the interleaving advantage on surprise tests](interleaving-benefit-not-study-time.md) — related
- [The interleaving effect on delayed test scores remained significant in a multilevel model controlling for teacher effects, with no teacher-by-condition interaction](interleaving-significant-hlm-teacher-controlled.md) — related
- [Interleaved mathematics practice nearly doubled delayed test scores compared with blocked practice in a grade 7 classroom experiment using superficially dissimilar problems](interleaved-practice-doubled-delayed-test-scores-grade7.md) — related
- [The interleaving benefit appeared for each of the four problem kinds, with larger effect sizes for kinds introduced later in the practice phase](interleaving-benefit-all-four-problem-kinds-later-larger.md) — related
- [The interleaving effect persists when spacing is controlled, indicating it is not merely a spacing effect](interleaving-effect-persists-when-spacing-controlled.md) — a narrower finding that bears on this claim
- [The effect of presentation style on inductive learning interacted with category discriminability in Experiment 2](discriminability-presentation-style-interaction-induction.md) — related
- [Increasing practice (blocked followed by interleaved) did not significantly outperform blocking or interleaving alone on delayed posttest](increasing-practice-no-advantage.md) — related
- [Interleaved students used the standard written algorithm more adaptively than blocked students](interleaved-improves-standard-algorithm-adaptivity.md) — related
- [Standard interleaving of similar volume problems produced no greater final test performance than remote interleaving with dissimilar filler problems](no-advantage-standard-over-remote-interleaving.md) — related
- [Adding temporal spacing to interleaved schedules marginally decreased classification performance (Experiment 2)](spacing-harms-interleaved-classification.md) — related
- [Interleaved practice produces much greater retention than massed practice in problem-solving domains, though benefits do not extend to all disciplines](interleaved-practice-improves-retention-mixed-domains.md) — related
