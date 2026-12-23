---
type: claim
title: Deep learning techniques such as CNNs and RNNs better detect cheating from visual cues than traditional techniques, but each carries stated trade-offs
description: Deep learning techniques such as CNNs and RNNs better detect cheating from visual cues than traditional techniques, but each carries stated trade-offs
id: dl-cnn-rnn-better-visual-cheating-detection
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: malhotra-2026
    resource: "https://doi.org/10.1007/s44217-026-01224-3"
    title: "Malhotra, M., & Chhabra, I. (2026). Ensuring academic integrity through automated online exam proctoring a decade long systematic review. Discover Education. https://doi.org/10.1007/s44217-026-01224-3"
    author: "Malhotra, M., & Chhabra, I."
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Deep learning techniques such as CNNs and RNNs better detect cheating from visual cues than traditional techniques, but each carries stated trade-offs

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` CNNs show high visual accuracy but demand extensive training data and may not generalize across demographic settings; RNN-based models perform better in temporal analysis but face vanishing gradients and limited scalability. [→ Malhotra 2026](#malhotra-2026)

## Evidence

### Malhotra 2026

Malhotra, M., & Chhabra, I. (2026). Ensuring academic integrity through automated online exam proctoring a decade long systematic review. Discover Education. https://doi.org/10.1007/s44217-026-01224-3

`q2 · i?` · `review · r2`

Comparative synthesis in the review's literature-analysis section contrasts CNN and RNN strengths and limits: "RNN-based models perform better in temporal analysis" while CNNs need extensive training data. The review also reports CNNs enhanced with gaze estimation modules showed improved anomaly-detection accuracy.

> "while CNNs have high visual accuracy, they demand extensive training data, which may not generalize across demographic settings. RNN-based models perform better in temporal analysis but are prone to vanishing gradients and limited scalability."

## Discussion


## Related Claims
- [Eye-gaze-tracking-based proctoring systems report cheating-detection accuracies around 95–98% in their original studies](eye-gaze-proctoring-detection-accuracy-95-98.md) — related
- [Facial recognition models for proctoring report accuracies up to 99.21%, with limitations in dim-light and blurring conditions](facial-recognition-proctoring-accuracy.md) — related
- [A multi-task CNN-LSTM diagnostic model with attention-based fusion achieves correlations of 0.887, 0.862, 0.824, and 0.793 with human expert ratings across four oral proficiency dimensions under speaker-independent testing](cnn-lstm-multitask-oral-diagnostic-accuracy.md) — related
- [In the CNN 5-bus power-flow surrogate, pairing model capacity with sufficient training length improves voltage accuracy, and line flows are the more demanding test](cnn-powerflow-surrogate-capacity-training-length.md) — related
- [Model accuracy of vision-based proctoring systems can vary across demographics, lighting conditions, and hardware setups, potentially disadvantaging some students](proctoring-accuracy-demographic-bias.md) — a broader claim this one bears on
- [DMO-GRU trains faster than the deep learning baselines, with a 98 s training time versus 150 s for CNN-GRU and 138 s for LSTM](dmo-gru-faster-training-time.md) — related
- [In the narrative synthesis, deep learning models classify surgeon skill levels from kinematic data with accuracy up to 95.4%](deep-learning-skill-classification-up-to-95-percent.md) — related
- [Attributed review finding: hybrid models such as CNN–LSTM combinations have demonstrated consistently superior accuracy compared to traditional methods for eye-movement classification](hybrid-cnn-lstm-superior-accuracy-et.md) — a narrower finding that bears on this claim
