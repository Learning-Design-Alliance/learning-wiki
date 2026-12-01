---
type: claim
title: "Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87"
description: "Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87"
id: random-forest-best-classifier-ap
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

# Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Among the tested classification algorithms, Random Forest achieved the highest accuracy (71.43%), precision (0.81), recall (0.53), AUC (0.87), F1 (0.68) and MCC (0.52) for predicting the three CGPA categories. [→ Sayed 2025](#sayed-2025)

## Evidence

### Sayed 2025

Sayed, A. F. A., Arafa, M. A., El-Nimr, N. A., Banawan, K. A. S., & Abdou, M. S. (2025). Comparison of machine learning classification and regression models for prediction of academic performance among postgraduate public health students. Scientific Reports, 15, 44056. [doi:10.1038/s41598-025-31023-z](https://doi.org/10.1038/s41598-025-31023-z)

`q2 · i?` · `associational · r2`

Results of the classification model comparison (Table 2) on the 922-student record dataset, with stratified 75/25 splitting and 5-fold cross-validation. Random Forest led on all printed metrics; the article reports the statistics shown, no standardized effect size.

> "Random forest (RF) was the best classifier algorithm for the target value in terms of accuracy (71.43%), precision (0.81), recall (0.53), and AUC (0.87), followed by ensemble with an AUC of 0.86, and logistic regression with an AUC of 0.86."

## Discussion


## Related Claims
- [Ensemble (Soft Voting) is the best regression model for predicting postgraduate public health students' CGPA, with the lowest MAE (0.3383), lowest RMSE (0.4316) and highest R² (0.3832)](ensemble-soft-voting-best-regression-ap.md) — related
- [Regression models outperform classification models for predicting postgraduate public health students' academic performance, with Ensemble (Soft Voting) reaching 74.25% accuracy versus Random Forest's 71.43%](regression-outperforms-classification-ap-prediction.md) — related
- [CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)](catboost-best-performing-risk-classifier.md) — related
- An LSTM-based strategy temporal analytics framework outperforms random forest, SVM, and majority-class baselines for stealth assessment predictive accuracy — related
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — related
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — related
- [A logistic regression model using SNA indicators classifies high versus low achievers with 93.3% accuracy (AUC 0.92) in the study dataset](logistic-regression-classifies-achievement-93-percent.md) — related
- [ClickTree with the CatBoost classifier achieved higher validation AUC than Random Forest, Decision Tree and Logistic Regression on the same features.](catboost-outperformed-rf-dt-lr-validation-auc.md) — related
- [Modified SANN outperforms baseline models in predicting program correctness](sann-outperforms-baselines-correctness-prediction.md) — related
- [The measurement submodel predicted gaming with an adequate AUC of 0.87 on held-out testing data](gaming-measurement-model-auc-087.md) — related
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — reports the opposite
