---
type: claim
title: Random Forest achieved the best classification performance among three supervised models, with macro-averaged accuracy of 0.823 and F1-score of 0.819 under 5-fold cross-validation
description: Random Forest achieved the best classification performance among three supervised models, with macro-averaged accuracy of 0.823 and F1-score of 0.819 under 5-fold cross-validation
id: rf-best-classifier-italian-gesture-recognition
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: innocente-2026
    resource: "https://doi.org/10.3390/fi18040177"
    title: "Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L. (2026). Learning Italian Hand Gesture Culture Through an Automatic Gesture Recognition Approach. Future Internet 18(4), 177. https://doi.org/10.3390/fi18040177"
    author: Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Random Forest achieved the best classification performance among three supervised models, with macro-averaged accuracy of 0.823 and F1-score of 0.819 under 5-fold cross-validation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Random Forest outperformed LightGBM and SVM on macro-averaged accuracy and F1-score for recognizing four iconic Italian hand gestures from 3D landmark distance features. [→ Innocente 2026](#innocente-2026)

## Evidence

### Innocente 2026

Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L. (2026). Learning Italian Hand Gesture Culture Through an Automatic Gesture Recognition Approach. Future Internet 18(4), 177. https://doi.org/10.3390/fi18040177

`q2 · i?` · `design · r2`

Model evaluation comparing three supervised classifiers (RF, LightGBM, SVM) trained on identical 20-feature geometric representations under 5-fold stratified cross-validation on a 265-sample dataset. RF was best: "accuracy = 0.823 ± 0.019, F1-score = 0.819 ± 0.020". No effect size reported; impact null.

> "RF achieved the best performance (accuracy = 0.823 ± 0.019, F1-score = 0.819 ± 0.020), outperforming LightGBM and SVM. The low standard deviation across folds indicates stable and consistent behavior."

## Discussion


## Related Claims
- [Traditional machine learning models show mixed results predicting quiz performance from fNIRS, with Random Forest achieving the highest recall and Neural Network and LightGBM the lowest test accuracy](traditional-ml-mixed-fnirs-quiz-prediction.md) — related
- [Ensemble learning models (XGB, RF, Stacking) achieve higher cross-validated accuracy than individual learners (SVM, DT, LR, LDA) in predicting primary school students' academic achievement](ensemble-outperforms-individual-learners-training-accuracy.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — a broader claim this one bears on
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — related
- [CatBoost achieved the best classification performance among tested algorithms for predicting course completion risk (F-measure .77, accuracy 78%, AUC .87)](catboost-best-performing-risk-classifier.md) — related
- [CatBoost is the best-performing algorithm for predicting programme non-completion, with F1-measure of 94.5±0.6, slightly better than Random Forest](catboost-best-f1-programme-completion.md) — related
- [A DCRNN-plus-attention model recognized all 160 test samples of eight Korean Sign Language gestures, against 94.38% for an LSTM baseline](dcrnn-outperforms-lstm-sign-recognition.md) — related
