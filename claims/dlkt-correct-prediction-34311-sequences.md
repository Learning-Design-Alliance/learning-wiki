---
type: claim
title: The DLKT model correctly predicted the last question for 34,311 interpreted test sequences, comprising 25,005 positive and 9,306 negative results
description: The DLKT model correctly predicted the last question for 34,311 interpreted test sequences, comprising 25,005 positive and 9,306 negative results
id: dlkt-correct-prediction-34311-sequences
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: lu-et-al-2020
    resource: "https://doi.org/10.1007/978-3-030-52240-7_34"
    title: "Yu Lu, Deliang Wang, Qinggang Meng, Penghe Chen. (2020). Towards Interpretable Deep Learning Models for Knowledge Tracing. Artificial Intelligence in Education 12164:185–190. https://doi.org/10.1007/978-3-030-52240-7_34"
    author: Yu Lu, Deliang Wang, Qinggang Meng, Penghe Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The DLKT model correctly predicted the last question for 34,311 interpreted test sequences, comprising 25,005 positive and 9,306 negative results

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the interpreting task, where the first questions of each sequence were input and the prediction on the final question validated, the model correctly predicted the last question for 34,311 sequences, with 25,005 positive and 9,306 negative results. [→ Lu et al. 2020](#lu-et-al-2020)

## Evidence

### Lu et al. 2020

Yu Lu, Deliang Wang, Qinggang Meng, Penghe Chen. (2020). Towards Interpretable Deep Learning Models for Knowledge Tracing. Artificial Intelligence in Education 12164:185–190. https://doi.org/10.1007/978-3-030-52240-7_34

`q2 · i?` · `design · r2`

Prediction audit on the interpreting test dataset, where each sequence's earlier questions were input and the prediction on the last question validated: "the DKLT model correctly predicts the last question for 34,311 sequences", with 25,005 positive and 9,306 negative results.

> "As the result, the DKLT model correctly predicts the last question for 34,311 sequences, where the positive and negative results are 25,005 and 9,306 respectively."

## Discussion


## Related Claims
- [Lstm Dlkt 075 Accuracy Assistment](lstm-dlkt-075-accuracy-assistment.md)
- [LRP relevance signs align with learners' answer correctness for the majority of interpreted DLKT prediction sequences, which achieve a consistent rate of 90% or above](lrp-consistent-rate-validates-dlkt-interpretation.md) — related
- [The authors assert that the lack of interpretability of DLKT models has painfully impeded their practical applications](dlkt-interpretability-impedes-practical-application.md) — related
