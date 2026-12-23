---
type: claim
title: Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models
description: Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models
id: mmla-k8-random-forest-best-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: weak
newest_evidence: 2025
source_checked: 2026-11-05
recheck_by: 2028
sources:
  - id: caskurlu-2025
    resource: "https://doi.org/10.18608/jla.2025.8505"
    title: "Caskurlu, S., Ocak, C., & Dai, C.-P. (2025). The Scope of Multimodal Learning Analytics in K–8: A Systematic Review. Journal of Learning Analytics, 12(2), 224–236. https://doi.org/10.18608/jla.2025.8505"
    author: "Caskurlu, S., Ocak, C., & Dai, C.-P."
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-11-05 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In studies comparing classifiers, random forest was chosen for best performance, including detecting guessing behaviours with motion features. [→ Caskurlu 2025](#caskurlu-2025)

## Evidence

### Caskurlu 2025

Caskurlu, S., Ocak, C., & Dai, C.-P. (2025). The Scope of Multimodal Learning Analytics in K–8: A Systematic Review. Journal of Learning Analytics, 12(2), 224–236. https://doi.org/10.18608/jla.2025.8505

`q2 · i?` · `review · r2`

The review reports that Shin et al. (2020) compared logistic regression, support vector machine, decision tree, and random forests with baseline classifiers using synthetic minority over-sampling. Similarly, in Moon et al. (2022), after testing kNN, random forest, decision tree, and logistic regression, "random forest was chosen as a classification model because it resulted in the best performance."

> "Their results showed th at random for est yielded the best performance in detecting guessing behavio urs with motion features."

## Discussion


## Related Claims
- [A support vector machine classifier outperformed decision tree and random forest models in predicting cognitive engagement levels of online discussion posts](svm-outperforms-dt-rf-cognitive-engagement-prediction.md) — reports the opposite
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — a narrower finding that bears on this claim
- Random Forest is the most commonly used NLP-supporting algorithm in LA, while deep learning models (LSTM, BERT) have been widely adopted since 2021 — related
- [CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)](catboost-best-performing-risk-classifier.md) — reports the opposite
- [All three trained classifiers outperformed the zero-rule baseline (28.4% accuracy) for classifying cognitive engagement in discussion posts](classifiers-beat-zero-rule-baseline-engagement.md) — related
- [SVM and random forest classifiers showed consistent performance in classifying ethnic bias, with F1-scores of 0.71 and 0.70 on the test set](svm-rf-consistent-bias-classification.md) — related
- Simple classifiers (Logistic Regression, Naive Bayes) outperformed tree-based models on this small dataset — reports the opposite
- [On the TU/e CS overlap dataset, supervised NLP classifiers (Random Forest, XGBoost) outperform thresholding and zero-shot LLM baselines at detecting course overlap](rf-xgboost-beat-thresholds-and-llms-on-course-overlap.md) — a narrower finding that bears on this claim
- A Random Forest classifier reached 89.09% test accuracy with 0.89 macro F1 across three stress-severity levels, exceeding an SVM comparison (88.48%) and a reported Random Forest benchmark (87.93%) on similar data — a narrower finding that bears on this claim
- [On the CASED challenge test set, all participating engagement-prediction methods converge near random-chance performance, with the best F1 Macro at 0.52](cased-challenge-methods-near-random-chance.md) — related
- In a student project on laser-drilled hole diameter detection, GPR significantly outperformed MLP in detection accuracy and training speed — related
- [Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)](dt-competitive-with-black-box-classifiers.md) — reports the opposite
- [Decision tree classifiers trained on slide interaction features predict end-of-module outcomes with high accuracy across four K-12 programming courses](dt-slide-interaction-features-predict-module-outcomes.md) — related
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — a broader claim this one bears on
- [A stacking ensemble of LG, SVM, NB, KNN and XGB achieved the best fine-tuning F1-score (0.88), outperforming individual models such as SVM (0.86)](stacking-ensemble-best-finetuning-f1.md) — related
- [Predictive models trained on one semester's offering of a course identified at-risk students in the subsequent semester with high prediction accuracy](cross-semester-at-risk-prediction-high-accuracy.md) — related
- An LSTM-based strategy temporal analytics framework outperforms random forest, SVM, and majority-class baselines for stealth assessment predictive accuracy — reports the opposite
- [Students not on track for college enrollment and persistence can be classified with about 90 percent accuracy using a small set of predictors](college-offtrack-classified-90-percent-accuracy.md) — related
- [Random Forest reaches CV F1 = 0.924 on the psychographic survey dataset, but the article presents this only as a localized exploratory pilot](random-forest-survey-pilot-f1-0924.md) — a narrower finding that bears on this claim
- [Random-forest models trained on a prior semester showed significantly lower AUC when tested on a new semester's data without retraining](cross-semester-auc-decline-without-retraining.md) — related
- [Adding student attributes and autoregression improves prediction accuracy, with GP-α (τ = 1) reaching 0.711 accuracy and 0.757 F1.](attributes-autoregression-improve-response-prediction.md) — related
- [Machine-learning classifiers predict full student response to teacher communication in autism classrooms above random and major-class baselines.](ml-predicts-student-response-autism-communication.md) — related
- [Unsupervised time-series clustering identifies low performers more accurately than SVM or decision-tree classifiers trained on two temporal statistics](unsupervised-clustering-beats-feature-classifiers.md) — related
- [On one graphical differentiation item, eye tracking data predicted students' specific difficulties as a multiclass classification problem](gaze-prediction-specific-math-difficulties-multiclass.md) — related
- [Random Forest performed slightly better overall than SVM and Complement Naive Bayes for classifying short exam answers, with an average F-score of 0.82](random-forest-slightly-better-for-answer-classification.md) — related
- [A Decision Tree classifier distinguishes high- from low-quality Wikipedia-based explanations with an F1 score of 80.32% on the validation set](decision-tree-explanation-quality-f1-80.md) — related
- [The discourse personalization hint-selection model achieves the highest cross-validated accuracy (86.71%) and F1 (84.81%), significantly above all other models](discourse-personalization-hint-selection-best-cv.md) — a narrower finding that bears on this claim
- [SVM with RoBERTa sentence embeddings was the most accurate automatic scoring method (κ = .82) among the four tested combinations](roberta-svm-most-accurate-scoring-pisa.md) — related
- [Eye movement features collected during a VR computational thinking lesson are discriminative for gender classification, with all five ML models performing above the 50% chance level.](eye-movements-discriminative-gender-classification-vr-ct.md) — related
- [CatBoost is the best-performing algorithm for predicting programme non-completion, with F1-measure of 94.5±0.6, slightly better than Random Forest](catboost-best-f1-programme-completion.md) — reports the opposite
- [A learning analytics student model discriminates between trained and untrained students in VR lineworker training maneuvers](la-student-model-discriminates-trained-untrained-vr-lineworkers.md) — related
- [Random Forest is the best classifier for discriminating trained from untrained VR trainees](random-forest-best-classifier-vrts-student-model.md) — related
- [Random Forest most accurately predicts novices' visual behavior levels from CV-DL-extracted metrics, with fixation rates on objects and tool speed as key predictors](random-forest-predicts-visual-behavior-levels.md) — a narrower finding that bears on this claim
- [Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87](random-forest-best-classifier-ap.md) — related
- [Ensemble learning models (XGB, RF, Stacking) achieve higher cross-validated accuracy than individual learners (SVM, DT, LR, LDA) in predicting primary school students' academic achievement](ensemble-outperforms-individual-learners-training-accuracy.md) — related
- [Model results are robust to varying training fraction and number of trees, but the highest-physics-degree factor is only marginally meaningful](hyperparameter-robustness-variable-importance.md) — related
- [Random forest and support vector machine models also failed to beat chance when predicting laboratory performance, supporting the null result](rf-svm-also-fail-beat-chance-lab-performance.md) — related
- [TF-IDF encoded text with a random forest classifier outperformed several strong baselines including LSTM, HAN, CNN and RCNN](tfidf-random-forest-beats-strong-baselines.md) — a narrower finding that bears on this claim
- [A random forest model trained on U.S. PISA data identifies top-decile U.S. science achievers with 71.6% accuracy](us-trained-model-71-6-accuracy-top-decile.md) — related
- [ClickTree with the CatBoost classifier achieved higher validation AUC than Random Forest, Decision Tree and Logistic Regression on the same features.](catboost-outperformed-rf-dt-lr-validation-auc.md) — related
- [Extracting a decision tree from a random forest outperformed traditional DT, RFC, and RFR classifiers on this prediction task](dt-from-rfc-outperforms-standard-classifiers.md) — reports the opposite
- [Bagging ensembles sometimes achieved lower F1 than a single base bi-LSTM model despite higher accuracy on unbalanced learner-state datasets](bagging-lowers-minority-f1-learner-state.md) — related
- [Supervised classifiers can predict whether an LLM's Talk Moves annotation is correct using only the LLM's accompanying reasoning text, with a Random Forest reaching F1 = 0.83](llm-reasoning-predicts-annotation-correctness.md) — a narrower finding that bears on this claim
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — reports the opposite
- [Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required](eye-metric-deviation-threshold-fails-machine-learning.md) — related
- [Eye-tracking data analysis employs classification, regression and clustering ML paradigms that are interpretable and computationally efficient for educational real-time use but require manual feature engineering](ml-paradigms-for-et-in-education.md) — related
- [A Random Forest model trained on baseline cognitive profiles classified AIT improvers with validation AUC 0.889 and was selected as the optimal model.](random-forest-classified-ait-improvers-auc-0889.md) — a narrower finding that bears on this claim
- [Random Forest achieved the best classification performance among three supervised models, with macro-averaged accuracy of 0.823 and F1-score of 0.819 under 5-fold cross-validation](rf-best-classifier-italian-gesture-recognition.md) — a narrower finding that bears on this claim
