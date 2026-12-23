---
type: claim
title: "CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)"
description: "CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)"
id: catboost-best-performing-risk-classifier
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: gomathy-ramaswami-2023
    resource: "https://doi.org/10.18608/jla.2023.7935"
    title: "Gomathy Ramaswami, Teo Susnjak and Anuradha Mathrani. (2023). Effectiveness of a Learning Analytics Dashboard for Increasing Student Engagement Levels. Journal of Learning Analytics, 10(3). https://doi.org/10.18608/jla.2023.7935"
    author: Gomathy Ramaswami, Teo Susnjak and Anuradha Mathrani
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` CatBoost outperformed k-nearest neighbours, Naïve Bayes, logistic regression, and random forest on F-measure, accuracy, and AUC in a modified 10-fold cross-validation across seven courses. [→ Gomathy Ramaswami 2023](#gomathy-ramaswami-2023)

## Evidence

### Gomathy Ramaswami 2023

Gomathy Ramaswami, Teo Susnjak and Anuradha Mathrani. (2023). Effectiveness of a Learning Analytics Dashboard for Increasing Student Engagement Levels. Journal of Learning Analytics, 10(3). https://doi.org/10.18608/jla.2023.7935

`q2 · i?` · `causal · r1`

Model evaluation using a modified k-fold cross-validation training on nine course deliveries and testing on the hold-out course, repeated 10 times. CatBoost scored F-measure .77±.02, accuracy 78±2.1%, AUC .87±.02, the highest among the five algorithms compared in Table 2.

> "Given that CatBoost achieved the highest scores, the models from this algorithm were selected to identify the at-risk students and to display its outputs on the dashboard."

## Discussion


## Related Claims
- DynEmb outperforms BMF and DKT baselines in future response prediction across five tutoring datasets, with AUC improvement up to 5.43% in the New User setting — related
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — related
- Random Forest is the most commonly used NLP-supporting algorithm in LA, while deep learning models (LSTM, BERT) have been widely adopted since 2021 — related
- [Baseline LR and XGBoost models achieve comparable predictive performance on OULAD, with XGBoost slightly higher AUC-ROC](baseline-model-performance-oulad-lr-xgboost.md) — related
- Gradient boosting and extreme gradient boosting are the highest-performing classifiers for predicting enrollment, with balanced accuracy 0.91, F-score 0.88 and AUC 0.96 — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — reports the opposite
- Simple classifiers (Logistic Regression, Naive Bayes) outperformed tree-based models on this small dataset — reports the opposite
- [Question and observed-coverage features retrospectively predict high-divergence questions with AUC 0.774, but the model is not validated for new-query routing](retrospective-prediction-high-divergence-questions-auc-077.md) — related
- [k-nearest neighbours achieves the highest recall of the tested models, making it better suited when identifying which students know a topic matters](knn-highest-recall-for-identifying-students.md) — related
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — a broader claim this one bears on
- [Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)](dt-competitive-with-black-box-classifiers.md) — related
- [Boosting models (XGBoost) achieved the highest predictive accuracy among the compared ML models, while logistic regression showed the lowest](boosting-highest-accuracy-logistic-lowest.md) — related
- [The ensemble learner attains the highest classification accuracy and AUC for predicting a non-repeatable grade (C or better)](ensemble-highest-classification-nonrepeatable-grade.md) — reports the opposite
- [A CatBoost classifier using only pre-enrollment achievement measures predicts dropout with an AUC of 0.774 and average precision of 0.847 on a held-out 2017 cohort.](catboost-preenrollment-dropout-prediction-auc-0774.md) — related
- [CatBoost is the best-performing algorithm for predicting programme non-completion, with F1-measure of 94.5±0.6, slightly better than Random Forest](catboost-best-f1-programme-completion.md) — related
- [A Random Forest Classifier embedded in the MLADs achieved an F1-score of 0.82 and AUC of 0.89 for course-completion-risk alerts under five-fold cross-validation](random-forest-early-alert-f1-082-auc-089.md) — reports the opposite
- [Random Forest is the best classifier for discriminating trained from untrained VR trainees](random-forest-best-classifier-vrts-student-model.md) — reports the opposite
- [Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87](random-forest-best-classifier-ap.md) — related
- [Most learners were repeat users: 77.1% completed more than one module and learners revisited modules an average of 2.84 to 3.82 times](gen-equip-repeat-usage-keeners.md) — related
- [A logistic regression model using SNA indicators classifies high versus low achievers with 93.3% accuracy (AUC 0.92) in the study dataset](logistic-regression-classifies-achievement-93-percent.md) — related
- [Lower question completion, PGY3 class and non-daily play predicted longitudinal attrition in a gamified knowledge competition.](attrition-predictors-completion-class-play-style.md) — related
- [Gradient boosted trees (xgboost) outperform maximum-likelihood logistic regression at predicting graduating semester by out-of-sample F1-score, except in semesters 15-16](xgboost-outperforms-mle-time-to-graduation.md) — related
- [ClickTree with the CatBoost classifier achieved higher validation AUC than Random Forest, Decision Tree and Logistic Regression on the same features.](catboost-outperformed-rf-dt-lr-validation-auc.md) — related
- [Modified SANN outperforms baseline models in predicting program correctness](sann-outperforms-baselines-correctness-prediction.md) — related
- [Visual diagnostics show CatBoost predictions align tightly with actual scores, with regression-to-the-mean errors at the score extremes, while ANN predictions show greater scatter](catboost-hexbin-tight-alignment-tail-errors.md) — related
- [Non-linear ML models (RF, CatBoost, ANN) consistently outperform multiple linear regression in predicting PISA 2018 math scores across ten countries](nonlinear-ml-outperforms-mlr-pisa-math.md) — related
- [Elastic net logistic regression performs comparably to random forest and gradient boosting in predicting first-round Physics Olympiad success and is selected as the final model](elastic-net-comparable-performance-olympiad-success.md) — related
- [The measurement submodel predicted gaming with an adequate AUC of 0.87 on held-out testing data](gaming-measurement-model-auc-087.md) — related
- [Worse time 1 error disclosure performance was associated with increased likelihood of dropping out before time 2](worse-time1-performance-predicts-dropout.md) — related
- [Random Forest achieved the best classification performance among three supervised models, with macro-averaged accuracy of 0.823 and F1-score of 0.819 under 5-fold cross-validation](rf-best-classifier-italian-gesture-recognition.md) — related
