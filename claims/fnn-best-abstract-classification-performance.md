---
type: claim
title: A feedforward neural network achieved the best test-set performance for abstract eligibility classification, with recall of 0.8 and precision of 0.72
description: A feedforward neural network achieved the best test-set performance for abstract eligibility classification, with recall of 0.8 and precision of 0.72
id: fnn-best-abstract-classification-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: chernikova-et-al-2024
    resource: "https://doi.org/10.1016/j.chb.2024.108215"
    title: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215"
    author: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer"
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A feedforward neural network achieved the best test-set performance for abstract eligibility classification, with recall of 0.8 and precision of 0.72

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On a 10% held-out test set, the feedforward neural network outperformed the other trained models in precision (0.72) with recall of 0.8, yielding an F score of 0.76. [→ Chernikova et al. 2024](#chernikova-et-al-2024)

## Evidence

### Chernikova et al. 2024

Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215

`q2 · i?` · `design · r2`

Numerical testing result on the 10% test dataset (319 abstracts, 25 eligible) from the simulation-based learning meta-analysis corpus. The article reports the FNN achieved "the best performance (F score = 0.76)" with recall 0.8 and precision 0.72, exceeding all other models in precision.

> "This model demonstrated the best performance (F score = 0.76). The recall was 0.8, while the precision was 0.72. This precision was significantly better than that of any of the other models, while the recall was slightly worse than the recall of the SVM."

## Discussion


## Related Claims
- [Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting](rlr-test-performance-abstract-screening.md) — related
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — related
