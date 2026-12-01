---
type: claim
title: Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting
description: Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting
id: rlr-test-performance-abstract-screening
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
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

# Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The regularized logistic regression model, with the eligible class weighted 13 times higher, achieved recall 0.71, precision 0.17, and F score 0.27 on the held-out test data. [→ Chernikova et al. 2024](#chernikova-et-al-2024)

## Evidence

### Chernikova et al. 2024

Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215

`q2 · i?` · `design · r2`

Numerical testing result on the 10% test dataset for the LASSO-regularized logistic regression (regularization coefficient 0.94 chosen by 10-fold cross-validation; eligible class weighted 13 times higher). The article reports "a recall of 0.71, with a precision of 0.17 (F score = 0.27)".

> "For the rest 10% of data (test dataset) the model achieved a recall of 0.71, with a precision of 0.17 (F score = 0.27)."

## Discussion


## Related Claims
- [A feedforward neural network achieved the best test-set performance for abstract eligibility classification, with recall of 0.8 and precision of 0.72](fnn-best-abstract-classification-performance.md) — related
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](ml-screening-reduces-workload-follow-up.md) — related
- [The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression](svm-highest-recall-test-set.md) — related
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — related
