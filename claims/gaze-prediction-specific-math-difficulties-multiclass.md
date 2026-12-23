---
type: claim
title: On one graphical differentiation item, eye tracking data predicted students' specific difficulties as a multiclass classification problem
description: On one graphical differentiation item, eye tracking data predicted students' specific difficulties as a multiclass classification problem
id: gaze-prediction-specific-math-difficulties-multiclass
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-10-27
recheck_by: 2028
sources:
  - id: kennel-2025
    resource: "https://doi.org/10.1007/s40593-024-00447-5"
    title: "Kennel, K., Ishimaru, S., Küchemann, S., Steinert, S., Kuhn, J., & Ruzika, S. (2025). Gaze-Based Prediction of Students' Math Difficulties - A Time Dynamic Machine Learning Approach to Enable Early Individual Assistance. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00447-5"
    author: "Kennel, K., Ishimaru, S., Küchemann, S., Steinert, S., Kuhn, J., & Ruzika, S."
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# On one graphical differentiation item, eye tracking data predicted students' specific difficulties as a multiclass classification problem

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-10-27 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Three machine learning algorithms (KNN, Random Forest, SVM) applied to eye tracking features achieve an MCC around 0.78 in multiclass classification of five solution categories (correct, slope-height error, block-slope error, inverted-slope error, guess) on the one graphical differentiation item analysed; the authors propose, but did not test, transfer to other items. [→ Kennel 2025](#kennel-2025)

## Evidence

### Kennel 2025

Kennel, K., Ishimaru, S., Küchemann, S., Steinert, S., Kuhn, J., & Ruzika, S. (2025). Gaze-Based Prediction of Students' Math Difficulties - A Time Dynamic Machine Learning Approach to Enable Early Individual Assistance. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00447-5

`q2 · i?` · `associational · r2`

Machine learning classification study with 143 upper-secondary students using a stationary eye tracker, analysing one graphical differentiation item in depth; features included fixation counts, relative fixation counts, transitions, and saccade direction. The article reports "all 3 classifiers achieve values of the MCC around 0.78" for the multiclass case.

> "Overall, all 3 classifiers achieve values of the MCC around 0.78, whereby the values after 50 s are already very good with values above 0.7 (for the KNN algorithm even a little earlier)."

## Discussion


## Related Claims
- [Binary classification detects slope-height and block-slope difficulties earlier than other difficulties](binary-classification-early-detection-slope-difficulties.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — related
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — a broader claim this one bears on
- [Machine learning models classify the three learning stages from EEG features with over 80% test accuracy, SVM highest at 82.6%](eeg-stage-classification-over-80.md) — related
- [A support vector machine classifier outperformed decision tree and random forest models in predicting cognitive engagement levels of online discussion posts](svm-outperforms-dt-rf-cognitive-engagement-prediction.md) — related
- An LSTM-based strategy temporal analytics framework outperforms random forest, SVM, and majority-class baselines for stealth assessment predictive accuracy — related
- [A stacking ensemble of LG, SVM, NB, KNN and XGB achieved the best fine-tuning F1-score (0.88), outperforming individual models such as SVM (0.86)](stacking-ensemble-best-finetuning-f1.md) — related
- [All three trained classifiers outperformed the zero-rule baseline (28.4% accuracy) for classifying cognitive engagement in discussion posts](classifiers-beat-zero-rule-baseline-engagement.md) — related
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — related
- [Machine learning, including neural nets, can detect localized instances of good or poor collaboration during collaborative learning](neural-nets-detect-collaboration-quality.md) — related
- [Machine learning classification of trainee skill level from automatically recorded robotic motion data achieved high accuracy](svm-classifies-skill-level.md) — related
- [Teachers can predict with great accuracy whether students answered math problems correctly based solely on eye-tracking videos](teachers-predict-accuracy-from-et-videos.md) — related
- [Eye-tracking data analysis employs classification, regression and clustering ML paradigms that are interpretable and computationally efficient for educational real-time use but require manual feature engineering](ml-paradigms-for-et-in-education.md) — a broader claim this one bears on
- [Webcam-based gaze features moderately correlate with eye-tracker-based features and can model user engagement and comprehension with similar accuracy](webcam-et-correlates-with-tracker-features.md) — related
