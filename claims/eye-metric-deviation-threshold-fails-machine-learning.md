---
type: claim
title: Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required
description: Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required
id: eye-metric-deviation-threshold-fails-machine-learning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
evidence_strength: moderate
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: daniel-2017
    title: Daniel 2017
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Average eye metrics confirmed the hypotheses across 27 subjects, but per-subject deviation was large and not every metric followed the hypothesis, so threshold-based discrimination cannot work. [→ Daniel 2017](#daniel-2017)

## Evidence

### Daniel 2017

Daniel, K.N. and Kamioka, E. (2017) Detection of Learner's Concentration in Distance Learning System with Multiple Biological Information. Journal of Computer and Communications, 5, 1-15. https://doi.org/10.4236/jcc.2017.54001

`q2 · i?` · `causal · r1`

Descriptive comparison of average fixation counts, fixation rate, fixation duration and average saccade length for easy versus boring content across 27 subjects (Figures 4-7). The article states "all the hypotheses have been confirmed on average" but "the deviation is quite large"; no test statistics are printed.

> "From these four figures, it seems that all the hypotheses have been confirmed on average. However, it is difficult to decide each subject's concentration condition using these four eye metrics since the deviation is quite large."

## Discussion


## Related Claims
- [For a learner whose questionnaire did not indicate boredom, eye metrics in the out-of-learning area differed significantly between contents, with longer and more frequent fixations in OLA for the content judged boring](ttest-user04-ola-boredom.md) — related
- [Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48](mlp-eye-metrics-concentration-90-7-accuracy.md) — related
- [Fixation duration ratio, number of fixation ratio, and pupil diameter ratio are negatively correlated with learner boredom](eye-metrics-negatively-correlated-boredom.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — related
- [Number of fixations in the out-of-learning area is negatively correlated with learner interest](fixations-out-of-learning-area-negative-interest.md) — related
- [All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%](four-eye-metrics-jointly-needed-for-accuracy.md) — related
