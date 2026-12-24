---
type: claim
title: "A meta-analysis finds integration helps more with high than low element interactivity materials, but one classroom experiment found a benefit only for low interactivity tasks"
description: "A meta-analysis finds integration helps more with high than low element interactivity materials, but one classroom experiment found a benefit only for low interactivity tasks"
id: element-interactivity-moderates-contiguity-effect
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: ginns-2006
    resource: "https://doi.org/10.1016/j.learninstruc.2006.10.001"
    title: "Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. Learning and Instruction, 16(6), 511-525. https://doi.org/10.1016/j.learninstruc.2006.10.001"
    author: Ginns, P.
    q: 3
    i: 2
    kind: quant-synthesis
    rigour: 2
  - id: guzmán-zambrano-2024
    resource: "https://doi.org/10.3390/educsci14091035"
    title: "Guzmán, J., & Zambrano R., J. (2024). Effects of Split-Attention and Task Complexity on Individual and Collaborative Learning. *Education Sciences, 14*(9), 1035. [https://doi.org/10.3390/educsci14091035](https://doi.org/10.3390/educsci14091035)"
    author: "Guzmán, J., & Zambrano R., J."
    q: 3
    i: 1
    n: 192 high school students, 64 alone and 128 in pairs
    kind: causal
    rigour: 2
---

# A meta-analysis finds integration helps more with high than low element interactivity materials, but one classroom experiment found a benefit only for low interactivity tasks

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 quant-synthesis `r2` · `q3` · `i1`–`i2` · n=192 high school students, 64 alone and 128 in pairs
> **Currency** · newest study 2024 · 1 of 2 entries checked against their sources (automated) · not reviewed by a person

## Subclaims
`q3 i2` Meta-analytic moderation testing shows effects coded as high element interactivity materials (d = 0.78) significantly exceed those for low element interactivity materials (d = 0.28), zcontrast = 3.09, p = 0.002. [→ Ginns 2006](#ginns-2006)
`q3 i1` For high school students learning complex numbers, integrated material helped later performance with low, not high, element interactivity tasks. [→ Guzmán & Zambrano 2024](#guzman-zambrano-2024)

## Evidence

### Ginns 2006

Ginns, P. (2006). Integrating information: A meta-analysis of the spatial contiguity and temporal contiguity effects. Learning and Instruction, 16(6), 511-525. https://doi.org/10.1016/j.learninstruc.2006.10.001

`q3 · i2` · `quant-synthesis · r2`

Moderator analysis within the meta-analysis of 50 effects, using the article's dichotomous coding of element interactivity (43 high vs 7 low element interactivity studies). The article reports "zcontrast = 3.09, p = 0.002" for the high-versus-low contrast.

> "The mean weighted effect size was significantly larger for effects coded as using high element interactivity materials ( d = 0.78, 95% confidence interval 0.69 – 0.87) than for low element interactivity materials (d = 0.28, 95% confidence interval –0.03 – 0.58), zcontrast = 3.09, p = 0.002."

### Guzmán & Zambrano 2024

Guzmán, J., & Zambrano R., J. (2024). Effects of Split-Attention and Task Complexity on Individual and Collaborative Learning. *Education Sciences, 14*(9), 1035. [https://doi.org/10.3390/educsci14091035](https://doi.org/10.3390/educsci14091035)

`q3 · randomised classroom experiment` · `i1 · small effect of integration with low interactivity tasks at the delayed test, partial eta squared = 0.05` · `n=192 high school students, 64 alone and 128 in pairs` · `causal · r2`

High school students in Ecuador (192, of whom 128 worked in pairs) studied complex numbers with integrated or separated materials. Practice tasks were partly worked (low element interactivity) or conventional problems (high). At a test 8 days later, integrated material helped with low interactivity tasks (M = 7.91 against 5.70, partial eta squared = 0.05) but made no reliable difference with high interactivity tasks (p = 0.52). The immediate test showed no main effect of format. Complexity was varied through the amount of worked guidance, which is not the same as varying the content.

> "However, for high element interactivity, both types of material are equally effective ( p = 0.52)."

## Studies bearing on this claim

<!-- synthesis:start -->
*For which material, media and testing conditions is integration worth most?* This table gathers the studies behind this claim and the 7 narrower claims that bear on it: **7 distinct studies** (3 causal, 3 review, 1 quant-synthesis), `q2`–`q3`, 2 of 7 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Ginns 2006](https://doi.org/10.1016/j.learninstruc.2006.10.001) | q2 / q3 · quant-synthesis · r2 | i2; i?; i3 | this claim; [Contiguity effects show no statistically reliable difference between static and dynamic pr](static-dynamic-presentation-no-moderation.md) (qualifies); [Contiguity effects are larger under one-on-one testing (d = .89) than under group testing ](testing-format-moderates-contiguity-effect.md) (qualifies); [Reviews report that the split-attention benefit for novices reverses into a redundancy eff](expertise-reversal-split-attention-redundancy-review.md) (qualifies) |
| [Guzmán & Zambrano 2024](https://doi.org/10.3390/educsci14091035) | q3 · causal · r2 | i1 · small effect of integration with low interactivity tasks at the delayed test, partial eta squared = 0.05; i1 · small effect of integrated format for partly worked examples on the delayed test, partial eta squared 0.05 | this claim; [Split-attention worked examples lose their advantage over conventional practice, while int](split-attention-effect-in-worked-examples.md) (supports) |
| [Atkinson 2000](https://doi.org/10.3102/00346543070002181) | q2 · review · r3 | i? | [Split-attention worked examples lose their advantage over conventional practice, while int](split-attention-effect-in-worked-examples.md) (supports) |
| [Gregorio Orlando 2026](https://doi.org/10.48550/arxiv.2609.38737) | q2 · causal · r1 | i? | [The authors of one robot-projection study interpret co-located AI guidance as most useful ](spatial-colocation-benefit-task-dependent.md) (qualifies) |
| [Kalyuga 2003](https://doi.org/10.1207/s15326985ep3801_4) | q2 · review · r2 | i? | [Reviews report that the split-attention benefit for novices reverses into a redundancy eff](expertise-reversal-split-attention-redundancy-review.md) (qualifies) |
| [Ouhao Chen · Fred Paas · John Sweller 2023](https://doi.org/10.1007/s10648-023-09782-w) | q3 · review · r2 | i? | [Split-attention and redundancy effects occur for high element interactivity material but d](load-effects-vanish-low-element-interactivity.md) (supports) |
| [Chandler 1991](https://doi.org/10.1207/s1532690xci0804_2) | q3 · causal · r2 | i? | [Physical integration of text and diagrams yields no benefit when the sources of informatio](integration-no-benefit-redundant-sources-exp2.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

The meta-analysis compared 43 effects from complex materials with only 7 from simple ones, across different studies. A later experiment that varied both factors at once found the reverse at a delayed test: integration helped with partly worked tasks and not with conventional problems (Guzmán & Zambrano 2024). It changed complexity through the amount of worked guidance and included students working in pairs, so it does not test complex against simple content as the meta-analysis does. The question remains open. Other studies on this question were found but could not be read in full, so they are not weighed here: Florax & Ploetzner (2010); Martin (2012).

## Related Claims

- [Multimedia design principles improve learning by g = 0.38 on average across the 11 largest reviews, an effect the authors call moderate, with large differences between principles](multimedia-design-principles-improve-learning-overall.md) — the general claim this finding bears on, with the studies behind it

- [Split Attention Effect Degrades Learning](split-attention-effect-degrades-learning.md) — the general claim this finding bears on, with the studies behind it

- [Design principle effects are larger in system-paced and in complex media, and learner prior knowledge was not a significant moderator (p = 0.14)](design-principle-effects-moderated-by-pacing-and-complexity.md) — the general claim this finding bears on, with the studies behind it
- [Cognitive Overload Degrades Learning](cognitive-overload-degrades-learning.md) — related
- [Cognitive Load Reduction Improves Learning](cognitive-load-reduction-improves-learning.md) — related
- [Integrating spatially or temporally separated but related elements of instructional information produces a large average learning benefit for novices](integration-of-related-elements-large-mean-effect.md) — a broader claim this one bears on
- [Split-attention and redundancy effects occur for high element interactivity material but disappear for low element interactivity material](load-effects-vanish-low-element-interactivity.md) — a narrower finding that bears on this claim
- [The authors of one robot-projection study interpret co-located AI guidance as most useful when instructions and task share a spatial frame, as in drawing](spatial-colocation-benefit-task-dependent.md) — related
- [Contiguity effects are larger under one-on-one testing (d = .89) than under group testing (d = .65), but remain educationally significant in both](testing-format-moderates-contiguity-effect.md) — related
- [Spatial and temporal contiguity effects do not differ significantly in mean magnitude](spatial-temporal-contiguity-equivalent-magnitudes.md) — related
- [Contiguity effects show no statistically reliable difference between static and dynamic presentation of visual information](static-dynamic-presentation-no-moderation.md) — related
- [Moderate levels of interactivity tend to be most beneficial for learning, with benefits depending on task integration and assessment format](moderate-interactivity-benefits-learning.md) — related
- [Expertise produced large main effects on test scores and interacted with element interactivity, with the expertise advantage much larger for high element interactivity material](expertise-main-effect-and-element-interactivity-interaction.md) — related
- [STC associative interactions occur across intervals of hours, extending the temporal contiguity needed for association well beyond the tens of milliseconds typical of Hebbian associativity](stc-associative-interactions-extend-temporal-contiguity.md) — related
- [The expertise reversal effect extends beyond the redundancy principle to other cognitive-load design principles, with direction depending on the principle](expertise-reversal-generalizes-across-principles.md) — related
- [Adherence to the Redundancy and Spatial Contiguity principles shows small negative effects on quiz performance in this physics seminar context](redundancy-spatial-contiguity-negative-effects.md) — following the contiguity principle went with worse answers in a physics seminar
