---
type: claim
title: Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)
description: Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)
id: dt-competitive-with-black-box-classifiers
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-22
recheck_by: 2028
sources:
  - id: vincent-zhang-2025
    resource: "https://doi.org/10.1007/s40593-025-00510-9"
    title: "Vincent Zhang, Bryn Jeffries, Irena Koprinska. (2025). A Machine Learning Approach for Predicting Student Progress in Online Programming Education. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-025-00510-9"
    author: Vincent Zhang, Bryn Jeffries, Irena Koprinska
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-22 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` LR, RF and SVM scored slightly higher accuracy than DTs in three of the four courses (in Novice Blockly the DT's 85.3% was above LR 83.8%, RF 83.3% and SVM 83.9%); the authors name SVM the best performer, at 83.9-94.4% accuracy, though RF and LR reached 94.5% in single courses; but SVM and RF are black-box and SVM and LR were slow to train. [→ Vincent Zhang 2025](#vincent-zhang-2025)

## Evidence

### Vincent Zhang 2025

Vincent Zhang, Bryn Jeffries, Irena Koprinska. (2025). A Machine Learning Approach for Predicting Student Progress in Online Programming Education. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-025-00510-9

`q2 · i?` · `associational · r2`

Comparison reported in the Results section across the same four-course module-level evaluation: DTs versus Logistic Regression, Random Forest and Support Vector Machine, all with Weka default settings. The article reports SVM "achieved 83.9-94.4 accuracy" while noting the interpretability and training-speed trade-off. Its Table 6 qualifies the prose summary: the comparison methods were more accurate than DTs in Beginners Blockly, Beginners Python and Intermediate Python, but in Novice Blockly the DT (85.3%) was more accurate than LR (83.8%), RF (83.3%) and SVM (83.9%), and RF and LR, not SVM, had the highest accuracy in Beginners Blockly (RF 94.5%) and Beginners Python (LR 94.5%).

> "The machine learning methods used for comparison - LR, RF and SVM, performed slightly better than DTs, e.g. the best performing method SVM achieved 83.9-94.4 accuracy, 0.84-0.94 precision, 0.84-0.94 recall and 0.87-0.94 F1 score. These methods however lack interpretability, and SVM and LR were also slow to train which limits their applicability for our case study."

## Discussion


## Related Claims
- [A support vector machine classifier outperformed decision tree and random forest models in predicting cognitive engagement levels of online discussion posts](svm-outperforms-dt-rf-cognitive-engagement-prediction.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — reports the opposite
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — reports the opposite
- Simple classifiers (Logistic Regression, Naive Bayes) outperformed tree-based models on this small dataset — related
- [All three trained classifiers outperformed the zero-rule baseline (28.4% accuracy) for classifying cognitive engagement in discussion posts](classifiers-beat-zero-rule-baseline-engagement.md) — related
- [Decision tree classifiers trained on slide interaction features predict end-of-module outcomes with high accuracy across four K-12 programming courses](dt-slide-interaction-features-predict-module-outcomes.md) — related
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — reports the opposite
- [Logistic regression performs poorly (mean accuracy 0.4243) and SVM moderately (0.7374) on physiological exam-outcome prediction](logistic-regression-poor-svm-moderate-physiological-exam-prediction.md) — related
- [Shallow machine learning with SMOTE oversampling and Qwen3 embeddings achieves the best overall reflection-classification performance (0.7176) on Hungarian essays](shallow-ml-best-overall-hungarian-reflection.md) — related
- [Baseline LR and XGBoost models achieve comparable predictive performance on OULAD, with XGBoost slightly higher AUC-ROC](baseline-model-performance-oulad-lr-xgboost.md) — related
- [AI systems relying on black-box models should not be used for high-stakes applications](black-box-ai-not-for-high-stakes-applications.md) — related
- An LSTM-based strategy temporal analytics framework outperforms random forest, SVM, and majority-class baselines for stealth assessment predictive accuracy — reports the opposite
- [SVM-based regressors outperformed other regressors in the ETF price-delta forecasting benchmark](svm-regressors-outperformed-other-regressors.md) — related
- [CFS and GR feature selection shrink decision trees to 3.2-4.7 leaf nodes without degrading predictive performance](feature-selection-reduces-tree-size-maintains-accuracy.md) — related
- [CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)](catboost-best-performing-risk-classifier.md) — related
- [Boosting models (XGBoost) achieved the highest predictive accuracy among the compared ML models, while logistic regression showed the lowest](boosting-highest-accuracy-logistic-lowest.md) — reports the opposite
- [Machine learning models classify the three learning stages from EEG features with over 80% test accuracy, SVM highest at 82.6%](eeg-stage-classification-over-80.md) — related
- [Subcortical but not cortical activation-trajectory parameters classify BDNF genotype above chance in an exploratory decision-tree analysis](subcortical-trajectories-classify-bdnf-genotype.md) — related
- [Unsupervised time-series clustering identifies low performers more accurately than SVM or decision-tree classifiers trained on two temporal statistics](unsupervised-clustering-beats-feature-classifiers.md) — related
- [A Decision Tree classifier distinguishes high- from low-quality Wikipedia-based explanations with an F1 score of 80.32% on the validation set](decision-tree-explanation-quality-f1-80.md) — related
- [The discourse personalization hint-selection model achieves the highest cross-validated accuracy (86.71%) and F1 (84.81%), significantly above all other models](discourse-personalization-hint-selection-best-cv.md) — related
- [SMOTEENN over- and undersampling produced significantly higher classifier accuracy (p < 0.01) than SMOTE-only scenarios, though the authors judge such classifiers not applicable in real time](smoteenn-denoising-higher-accuracy.md) — related
- [Machine-learned Sink/Source classifiers classify information roles with F-scores of 0.914 and 0.908 on noisy student discussion text](sink-source-role-classifiers-accuracy.md) — related
- [An interpretable mathematical model based on saccade lengths and angles performs well, is transparent, and is theoretically meaningful for identifying students' histogram strategies](imm-transparent-performs-well.md) — related
- [SVM with RoBERTa sentence embeddings was the most accurate automatic scoring method (κ = .82) among the four tested combinations](roberta-svm-most-accurate-scoring-pisa.md) — related
- [Authoring by Tutoring yields a more accurate expert model than Authoring by Demonstration while maintaining the same level of completeness](authoring-by-tutoring-higher-accuracy-than-demonstration.md) — related
- [Apprentice learner models support efficient tutor authoring, more efficient than Example-Tracing with mass production](apprentice-learner-models-efficient-authoring.md) — related
- [Symbolic regression was chosen over other machine-learning algorithms because it yields explicit human-interpretable models without assuming a model form, suiting small, missing-value-prone educational datasets](symbolic-regression-chosen-for-educational-data.md) — related
- [Random Forest most accurately predicts novices' visual behavior levels from CV-DL-extracted metrics, with fixation rates on objects and tool speed as key predictors](random-forest-predicts-visual-behavior-levels.md) — a narrower finding that bears on this claim
- [XGBoost and Logistic Regression achieve the highest F1-scores (0.84) among five ML models predicting at-risk status from first-term midterm grades, with all models exceeding AUC 0.91](xgboost-logreg-highest-f1-midterm-risk-prediction.md) — related
- [Simple heuristics applied to examiner pairs reproduce the ten-examiner majority verdict better than random decisions](heuristics-improve-examiner-pair-decisions.md) — related
- [Ensemble learning models (XGB, RF, Stacking) achieve higher cross-validated accuracy than individual learners (SVM, DT, LR, LDA) in predicting primary school students' academic achievement](ensemble-outperforms-individual-learners-training-accuracy.md) — reports the opposite
- [Random forest and support vector machine models also failed to beat chance when predicting laboratory performance, supporting the null result](rf-svm-also-fail-beat-chance-lab-performance.md) — related
- [Model results are robust to varying training fraction and number of trees, but the highest-physics-degree factor is only marginally meaningful](hyperparameter-robustness-variable-importance.md) — related
- [The factor-based M5P decision tree is the most computationally efficient classifier in build time among the four evaluated student performance models](factor-based-m5p-most-computationally-efficient.md) — related
- [A decision tree trained on Sample 2 week-2 data identifies a homework average of 62% as the highest-level threshold for classifying students at risk of a DFW outcome](decision-tree-homework-62-percent-threshold-dfw.md) — related
- [Gradient boosted trees (xgboost) outperform maximum-likelihood logistic regression at predicting graduating semester by out-of-sample F1-score, except in semesters 15-16](xgboost-outperforms-mle-time-to-graduation.md) — related
- [A random forest model trained on U.S. PISA data identifies top-decile U.S. science achievers with 71.6% accuracy](us-trained-model-71-6-accuracy-top-decile.md) — related
- [ClickTree with the CatBoost classifier achieved higher validation AUC than Random Forest, Decision Tree and Logistic Regression on the same features.](catboost-outperformed-rf-dt-lr-validation-auc.md) — related
- [Combining tutor talk moves with student ITS metrics predicts math assessment scores better than either feature source alone (AUC 0.77 vs 0.63 and 0.66)](combined-talk-moves-its-predict-math-achievement.md) — related
- [SHAP analysis on a logistic regression surrogate over One Encoder's size-1 embeddings makes the deep model interpretable at the feature level with similar predictive performance (0.880 accuracy, 0.878 ROCAUC)](shap-logistic-surrogate-feature-interpretation.md) — a narrower finding that bears on this claim
- [Acceptable degree of black-box methodology varies by physics subfield, shaping where AI can assist](black-box-acceptability-varies-by-subfield.md) — related
- [Elastic net logistic regression performs comparably to random forest and gradient boosting in predicting first-round Physics Olympiad success and is selected as the final model](elastic-net-comparable-performance-olympiad-success.md) — related
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — related
- [The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression](svm-highest-recall-test-set.md) — related
- [Logistic regression predicted a 77.78% chance that PRT participants would reach their best competition records, indicating a positive effect of PRT on sports performance](prt-positive-effect-sports-performance-logistic-regression.md) — related
- [Machine learning classifier accuracy varied by task, with SVM (Linear) highest and LDA lowest on the clipping and grasping task](ml-algorithm-accuracy-varies-by-task.md) — related
- [Eye-tracking data analysis employs classification, regression and clustering ML paradigms that are interpretable and computationally efficient for educational real-time use but require manual feature engineering](ml-paradigms-for-et-in-education.md) — related
