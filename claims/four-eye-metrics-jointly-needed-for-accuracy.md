---
type: claim
title: "All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%"
description: "All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%"
id: four-eye-metrics-jointly-needed-for-accuracy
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
    kind: design
    rigour: 2
---

# All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When any one of the four eye metrics was excluded from MLP training, accuracy drastically decreased to less than 80%, supporting the suitability of the four-metric set. [→ Daniel 2017](#daniel-2017)

## Evidence

### Daniel 2017

Daniel, K.N. and Kamioka, E. (2017) Detection of Learner's Concentration in Distance Learning System with Multiple Biological Information. Journal of Computer and Communications, 5, 1-15. https://doi.org/10.4236/jcc.2017.54001

`q2 · i?` · `design · r2`

Ablation scenarios in the 27-subject experiment (Table 2) where fixation rate, fixation duration, fixation count, or average saccade length was excluded from MLP training. The article reports accuracy "decreased to less than 80%" in each case; no effect size is printed.

> "However, when any one metric was excluded in the training process, the accuracy in MLP drastically decreased to less than 80%. This result reveals that the proposed four eye metrics are suitable for detecting learners' concentration condition in distance learning systems."

## Discussion


## Related Claims
- [Fixation duration is the most important eye metric: excluding it drops MLP accuracy from 90.7% to 66.7%](fixation-duration-most-important-eye-metric.md) — a narrower finding that bears on this claim
- [Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48](mlp-eye-metrics-concentration-90-7-accuracy.md) — related
- [Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required](eye-metric-deviation-threshold-fails-machine-learning.md) — related
