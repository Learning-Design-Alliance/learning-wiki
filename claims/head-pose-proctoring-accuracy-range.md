---
type: claim
title: "Head-pose-estimation-based proctoring systems report widely varying accuracies, from 75.6% for cheating detection to 100% for yaw-angle estimation"
description: "Head-pose-estimation-based proctoring systems report widely varying accuracies, from 75.6% for cheating detection to 100% for yaw-angle estimation"
id: head-pose-proctoring-accuracy-range
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: malhotra-2026
    resource: "https://doi.org/10.1007/s44217-026-01275-6"
    title: "Malhotra, M., & Chhabra, I. (2026). A comprehensive review of the changing landscape of academic dishonesty in automated proctoring in the era of artificial intelligence. Discover Education. https://doi.org/10.1007/s44217-026-01275-6"
    author: "Malhotra, M., & Chhabra, I."
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Head-pose-estimation-based proctoring systems report widely varying accuracies, from 75.6% for cheating detection to 100% for yaw-angle estimation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The review reports head pose estimation systems with accuracies including 87% (Potluri et al., Attentive system), 75.6% (Chuang et al., CLM-GAVAM with FCBF), 99.31% (NGDNet on Pointing'04), and 100% (Badave et al., multi-camera yaw estimation). [→ Malhotra 2026](#malhotra-2026)

## Evidence

### Malhotra 2026

Malhotra, M., & Chhabra, I. (2026). A comprehensive review of the changing landscape of academic dishonesty in automated proctoring in the era of artificial intelligence. Discover Education. https://doi.org/10.1007/s44217-026-01275-6

`q2 · i?` · `review · r2`

The review reports, citing Chuang et al., a cheating-detection system using time delay and head pose estimation with the CLM-GAVAM model that "achieved an accuracy of 75.6%". Other reported figures include 87% for the Attentive system and 99.31% for NGDNet on the Pointing'04 dataset under yaw angle variation.

> "To decrease the complexity of the data, they introduced FCBF and achieved an accuracy of 75.6%."

## Discussion


## Related Claims

- [Eye-gaze-tracking-based proctoring systems report cheating-detection accuracies around 95–98% in their original studies](eye-gaze-proctoring-detection-accuracy-95-98.md) — related
- [Facial recognition models for proctoring report accuracies up to 99.21%, with limitations in dim-light and blurring conditions](facial-recognition-proctoring-accuracy.md) — related
- [Time delay and head pose variations relative to the screen were significant predictors of cheating, yielding 75.6% average detection accuracy](head-pose-time-delay-cheating-predictors.md) — possibly the same claim (merge candidate)
- [Model accuracy of vision-based proctoring systems can vary across demographics, lighting conditions, and hardware setups, potentially disadvantaging some students](proctoring-accuracy-demographic-bias.md) — a broader claim this one bears on
- [Remote proctoring is perceived as an effective deterrent against cheating in nursing assessments, with 98–100% of graduate NP students agreeing webcam proctoring and lockdown browsers deterred cheating](remote-proctoring-perceived-deterrent-nursing.md) — related
- [A webcam-only automatic cheating detector achieved recall of 78.6%, precision of 84.6%, and accuracy of 83.3% in a MOOP experiment](moop-webcam-acd-detection-metrics.md) — related
- [Machine learning measures of student engagement correlate moderately to highly with manual ratings, but manual ratings better predict self-reported engagement](goldberg-ml-engagement-measurement.md) — related
- [Fusing pose information from multiple camera views makes the model's pose-related ratings more robust than single-view human judgements, which are limited by participant angle and initial posture.](multiview-fusion-robust-pose-ratings.md) — related
- [Hand-raising can be detected in authentic classroom videos with a view-invariant, occlusion-robust skeleton-based machine learning approach as an indicator of behavioral engagement](skeleton-based-hand-raising-detection-classroom.md) — related
- [Webcam-based gaze features moderately correlate with eye-tracker-based features and can model user engagement and comprehension with similar accuracy](webcam-et-correlates-with-tracker-features.md) — related
