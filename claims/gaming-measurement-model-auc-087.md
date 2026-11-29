---
type: claim
title: The measurement submodel predicted gaming with an adequate AUC of 0.87 on held-out testing data
description: The measurement submodel predicted gaming with an adequate AUC of 0.87 on held-out testing data
id: gaming-measurement-model-auc-087
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: vanacore-2024
    resource: "https://osf.io/r3nf2/"
    title: "Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/"
    author: "Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The measurement submodel predicted gaming with an adequate AUC of 0.87 on held-out testing data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The final measurement submodel, validated on a 20% testing split, achieved an AUC of 0.87. [→ Vanacore 2024](#vanacore-2024)

## Evidence

### Vanacore 2024

Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/

`q2 · i?` · `causal · r2`

Model-building step in Section 5.2.1: covariate combinations were tested and the model validated on randomly split training (80%) and testing (20%) data. The article states "Our final model produced an adequate AUC of 0.87 on the testing data set." AUC is a discrimination metric, not an effect size.

> "Our final model produced an adequate AUC of 0.87 on the testing data set."

## Discussion


## Related Claims
- [CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)](catboost-best-performing-risk-classifier.md) — related
- [Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87](random-forest-best-classifier-ap.md) — related
