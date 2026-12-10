---
type: claim
title: An LSTM-based DLKT model achieves an overall prediction accuracy of 0.75 on ASSISTment 2009–2010 answering records
description: An LSTM-based DLKT model achieves an overall prediction accuracy of 0.75 on ASSISTment 2009–2010 answering records
id: lstm-dlkt-075-accuracy-assistment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2020
source_checked: 2026-12-10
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

# An LSTM-based DLKT model achieves an overall prediction accuracy of 0.75 on ASSISTment 2009–2010 answering records

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · checked against its sources 2026-12-10 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Treating knowledge tracing as a classification problem with binary correct/incorrect exercise results, the built DLKT model reaches an overall prediction accuracy of 0.75. [→ Lu et al. 2020](#lu-et-al-2020)

## Evidence

### Lu et al. 2020

Yu Lu, Deliang Wang, Qinggang Meng, Penghe Chen. (2020). Towards Interpretable Deep Learning Models for Knowledge Tracing. Artificial Intelligence in Education 12164:185–190. https://doi.org/10.1007/978-3-030-52240-7_34

`q2 · i?` · `design · r2`

Training evaluation of the built DLKT model on the ASSISTment 2009–2010 dataset, with knowledge tracing treated as binary classification of answers; the article reports that "the overall prediction accuracy achieves 0.75".

> "Considering KT as a classification problem and the exercise results as binary variables, namely 1 representing correct and 0 representing incorrect answers, the overall prediction accuracy achieves 0.75."

## Discussion


## Related Claims
- [Dlkt Correct Prediction 34311 Sequences](dlkt-correct-prediction-34311-sequences.md)
- [LRP relevance signs align with learners' answer correctness for the majority of interpreted DLKT prediction sequences, which achieve a consistent rate of 90% or above](lrp-consistent-rate-validates-dlkt-interpretation.md) — related
- [On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased](dkt-matches-oracle-simulated-data.md) — related
