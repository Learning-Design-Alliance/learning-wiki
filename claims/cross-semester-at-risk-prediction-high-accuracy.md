---
type: claim
title: "At-risk prediction models trained on one semester of a course did significantly worse on the next semester (AUC 0.72 and 0.78) than models trained within it, and caught fewer than half of the students who failed"
description: "At-risk prediction models trained on one semester of a course did significantly worse on the next semester (AUC 0.72 and 0.78) than models trained within it, and caught fewer than half of the students who failed"
id: cross-semester-at-risk-prediction-high-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wei-dai-2025
    resource: "https://doi.org/10.18608/jla.2025.8735"
    title: "Wei Dai, Jionghao Lin, Flora Ji-Yoon Jin, Yi-Shan Tsai, Namrata Srivastava, Pierre Le Bodic, Dragan Gašević, and Guanliang Chen. (2025). Learning Analytics for Early Identification of At-Risk Students and Feedback Intervention. Journal of Learning Analytics, 12(3), 102–125. https://doi.org/10.18608/jla.2025.8735"
    author: Wei Dai, Jionghao Lin, Flora Ji-Yoon Jin, Yi-Shan Tsai, Namrata Srivastava, Pierre Le Bodic, Dragan Gašević, and Guanliang Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# At-risk prediction models trained on one semester of a course did significantly worse on the next semester (AUC 0.72 and 0.78) than models trained within it, and caught fewer than half of the students who failed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Random-forest models trained on a prior semester's trace and academic data reached AUC 0.72 (weeks 0–4) and 0.78 (weeks 0–7) on a new cohort, against 0.96 for models trained within that semester, and correctly flagged 35% and 45% of the students who failed. [→ Wei Dai 2025](#wei-dai-2025)

## Evidence

### Wei Dai 2025

Wei Dai, Jionghao Lin, Flora Ji-Yoon Jin, Yi-Shan Tsai, Namrata Srivastava, Pierre Le Bodic, Dragan Gašević, and Guanliang Chen. (2025). Learning Analytics for Early Identification of At-Risk Students and Feedback Intervention. Journal of Learning Analytics, 12(3), 102–125. https://doi.org/10.18608/jla.2025.8735

`q2 · i?` · `design · r2`

Post-hoc evaluation of random-forest models trained on week 0–4 and week 0–7 data from the 2022 source semester and applied without retraining to the 2023 target semester of the same course. The abstract reports AUC scores above 0.8 on the new cohort, but the results text says above 0.7 and Tables 3 and 4 print 0.72 and 0.78, with accuracy 0.82 and 0.84 and a true negative rate (the share of failing students identified as at risk) of 0.35 and 0.45. Same-semester models were significantly better on every metric.

> "our predictive models demonstrated a high prediction accuracy (with AUC scores above 0.8) when applied to a new cohort of students"

## Discussion
Problems in the article itself, found on checking this page against it: The abstract says cross-semester AUC scores were above 0.8, but Tables 3 and 4 print 0.72 and 0.78 and the results text says above 0.7; the models identified only 35% and 45% of failing students.

## Related Claims

- [Attendance, behavior, and course performance (the ABC indicators) reliably predict which secondary students are at risk of dropping out](abc-early-warning-indicators-predict-dropout.md) — the general claim this finding bears on, with the studies behind it
- [Random-forest models trained on a prior semester showed significantly lower AUC when tested on a new semester's data without retraining](cross-semester-auc-decline-without-retraining.md) — reports the opposite
- [Students not on track for college enrollment and persistence can be classified with about 90 percent accuracy using a small set of predictors](college-offtrack-classified-90-percent-accuracy.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — related
- [A CatBoost classifier using only pre-enrollment achievement measures predicts dropout with an AUC of 0.774 and average precision of 0.847 on a held-out 2017 cohort.](catboost-preenrollment-dropout-prediction-auc-0774.md) — related
- [Integrating LECTOR topic preferences into at-risk prediction shows a tendency to improve performance, with significant AUC gains only in some cases](topic-preferences-at-risk-prediction-mixed.md) — related
