---
type: claim
title: "A DCRNN-plus-attention model recognized all 160 test samples of eight Korean Sign Language gestures, against 94.38% for an LSTM baseline"
description: "A DCRNN-plus-attention model recognized all 160 test samples of eight Korean Sign Language gestures, against 94.38% for an LSTM baseline"
id: dcrnn-outperforms-lstm-sign-recognition
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: naeun-kim-2025
    resource: "https://doi.org/10.3390/app15168962"
    title: "Naeun Kim, HaeYeong Choe, Sukwon Lee, Changgu Kang. (2025). Design and Implementation of a 3D Korean Sign Language Learning System Using Pseudo-Hologram. Appl. Sci. 15(16), 8962. https://doi.org/10.3390/app15168962"
    author: Naeun Kim, HaeYeong Choe, Sukwon Lee, Changgu Kang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A DCRNN-plus-attention model recognized all 160 test samples of eight Korean Sign Language gestures, against 94.38% for an LSTM baseline

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the same 160-sample test set (20 samples per each of 8 gestures), the DCRNN-plus-attention model scored 100% on precision, recall, and F1-score and the LSTM baseline 94.38%; the authors attribute the difference to its graph-based capture of spatial dependencies between hand joints. [→ Naeun Kim 2025](#naeun-kim-2025)

## Evidence

### Naeun Kim 2025

Naeun Kim, HaeYeong Choe, Sukwon Lee, Changgu Kang. (2025). Design and Implementation of a 3D Korean Sign Language Learning System Using Pseudo-Hologram. Appl. Sci. 15(16), 8962. https://doi.org/10.3390/app15168962

`q2 · i?` · `design · r2`

Recognition evaluation on a dataset of 8 KSL sentences collected with the LMC, using 5-fold cross-validation and a confusion matrix over 160 test samples (20 per gesture). The "precision, recall, and F1-score of 94.38%" was the LSTM baseline's; Table 4 prints 1.0000 on all three measures for DCRNN + Attention. The authors offer the spatial-capacity explanation as attribution, not a tested result.

> "The LSTM model correctly predicted 151 out of 160 test samples, achieving a precision, recall, and F1-score of 94.38%. Its relatively lower performance may be attributed to its limited capacity to model spatial relationships between hand joints."

## Discussion


## Related Claims
- [Random Forest achieved the best classification performance among three supervised models, with macro-averaged accuracy of 0.823 and F1-score of 0.819 under 5-fold cross-validation](rf-best-classifier-italian-gesture-recognition.md) — related
- [Recognition of individual Pepper-produced LIS signs varies widely, with several signs significantly above chance and others not significant](pepper-lis-sign-recognition-binomial-tests.md) — related
- [TF-IDF encoded text with a random forest classifier outperformed several strong baselines including LSTM, HAN, CNN and RCNN](tfidf-random-forest-beats-strong-baselines.md) — related
