---
type: claim
title: "Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48"
description: "Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48"
id: mlp-eye-metrics-concentration-90-7-accuracy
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

# Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` MLP achieved the highest classification accuracy of 90.7% compared with 68.2% for SMO and 62.9% for J48 in classifying concentration from four eye metrics. [→ Daniel 2017](#daniel-2017)

## Evidence

### Daniel 2017

Daniel, K.N. and Kamioka, E. (2017) Detection of Learner's Concentration in Distance Learning System with Multiple Biological Information. Journal of Computer and Communications, 5, 1-15. https://doi.org/10.4236/jcc.2017.54001

`q2 · i?` · `design · r2`

Classifier comparison experiment with 27 subjects whose eye movements were recorded while viewing easy and boring content; accuracies were compared across MLP, SMO and J48. The article reports "the accuracy of 90.7% when the data was tested in MLP"; no effect size is printed.

> "Figure 8 shows the accuracy of 90.7% when the data was tested in MLP, 68.2% in SMO and 62.9% in J48 decision tree. The findings show that MLP has acquired the highest classification accuracy."

## Discussion


## Related Claims
- [Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required](eye-metric-deviation-threshold-fails-machine-learning.md) — related
- [Fixation duration is the most important eye metric: excluding it drops MLP accuracy from 90.7% to 66.7%](fixation-duration-most-important-eye-metric.md) — related
- [All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%](four-eye-metrics-jointly-needed-for-accuracy.md) — related
