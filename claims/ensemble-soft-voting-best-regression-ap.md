---
type: claim
title: "Ensemble (Soft Voting) is the best regression model for predicting postgraduate public health students' CGPA, with the lowest MAE (0.3383), lowest RMSE (0.4316) and highest R² (0.3832)"
description: "Ensemble (Soft Voting) is the best regression model for predicting postgraduate public health students' CGPA, with the lowest MAE (0.3383), lowest RMSE (0.4316) and highest R² (0.3832)"
id: ensemble-soft-voting-best-regression-ap
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: sayed-2025
    resource: "https://doi.org/10.1038/s41598-025-31023-z"
    title: "Sayed, A. F. A., Arafa, M. A., El-Nimr, N. A., Banawan, K. A. S., & Abdou, M. S. (2025). Comparison of machine learning classification and regression models for prediction of academic performance among postgraduate public health students. Scientific Reports, 15, 44056. [doi:10.1038/s41598-025-31023-z](https://doi.org/10.1038/s41598-025-31023-z)"
    author: "Sayed, A. F. A., Arafa, M. A., El-Nimr, N. A., Banawan, K. A. S., & Abdou, M. S."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Ensemble (Soft Voting) is the best regression model for predicting postgraduate public health students' CGPA, with the lowest MAE (0.3383), lowest RMSE (0.4316) and highest R² (0.3832)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Among the tested regression algorithms, Ensemble (Soft Voting) achieved the highest accuracy (74.25%) and the lowest MAE (0.3383) and RMSE (0.4316), with an R² of 0.3832. [→ Sayed 2025](#sayed-2025)

## Evidence

### Sayed 2025

Sayed, A. F. A., Arafa, M. A., El-Nimr, N. A., Banawan, K. A. S., & Abdou, M. S. (2025). Comparison of machine learning classification and regression models for prediction of academic performance among postgraduate public health students. Scientific Reports, 15, 44056. [doi:10.1038/s41598-025-31023-z](https://doi.org/10.1038/s41598-025-31023-z)

`q2 · i?` · `associational · r2`

Results of the regression model comparison (Table 3) on the same 922-student dataset. Ensemble (Soft Voting) led all tested regression algorithms; its R² of 0.3832 is described by the authors as explaining approximately 38% of the variance in the target variable.

> "Ensemble (Soft Voting) showed the least MAE and RMSE values and the highest R2 value among all tested regression algorithms, indicating that Ensemble (Soft Voting) on average had an absolute difference between its predictions and the actual values of 0.3383 units"

## Discussion


## Related Claims
- [Regression models outperform classification models for predicting postgraduate public health students' academic performance, with Ensemble (Soft Voting) reaching 74.25% accuracy versus Random Forest's 71.43%](regression-outperforms-classification-ap-prediction.md) — related
- [Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87](random-forest-best-classifier-ap.md) — related
- [DMO-GRU attains the lowest MAE and RMSE and the highest R2 score among the compared regression models for forecasting student success](dmo-gru-lowest-regression-error-highest-r2.md) — related
- [The number of failed courses is the strongest correlate of postgraduate public health students' CGPA, with a negative correlation of r = −0.37](failed-courses-strongest-negative-correlate-cgpa.md) — related
- [The variable-based linear regression classifier produced the best-performing student performance model, yielding the least MAE, RMSE, RAE and RRSE among the four trained models](variable-based-lrc-best-error-metrics-programming-spm.md) — related
- [Option-level majority voting reached 89% X-type accuracy versus 87% for the best single model, a paired margin not distinguishable from zero, while the 96% oracle bound indicates substantial error complementarity](option-level-majority-voting-no-detectable-gain.md) — related
