---
type: claim
title: "Fixation duration is the most important eye metric: excluding it drops MLP accuracy from 90.7% to 66.7%"
description: "Fixation duration is the most important eye metric: excluding it drops MLP accuracy from 90.7% to 66.7%"
id: fixation-duration-most-important-eye-metric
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

# Fixation duration is the most important eye metric: excluding it drops MLP accuracy from 90.7% to 66.7%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When fixation duration was excluded from training, MLP classification accuracy decreased from 90.7% to 66.7%, the smallest accuracy observed. [→ Daniel 2017](#daniel-2017)

## Evidence

### Daniel 2017

Daniel, K.N. and Kamioka, E. (2017) Detection of Learner's Concentration in Distance Learning System with Multiple Biological Information. Journal of Computer and Communications, 5, 1-15. https://doi.org/10.4236/jcc.2017.54001

`q2 · i?` · `causal · r1`

Ablation analysis of the 27-subject eye-tracking experiment, in which individual metrics were excluded from MLP training (Table 2 scenarios). The article reports accuracy "decreases from 90.7% to 66.7%" when fixation duration was excluded; no effect size is printed.

> "Moreover, Fixation duration metric is considered as the most significant metric since once it was excluded in the training process, the classification accuracy decreases from 90.7% to 66.7% which is the smallest accuracy in MLP."

## Discussion


## Related Claims
- [All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%](four-eye-metrics-jointly-needed-for-accuracy.md) — a broader claim this one bears on
- [Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48](mlp-eye-metrics-concentration-90-7-accuracy.md) — related
