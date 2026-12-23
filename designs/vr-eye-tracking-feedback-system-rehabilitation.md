---
type: design
id: vr-eye-tracking-feedback-system-rehabilitation
title: Integrated VR head-mounted display with infrared eye-tracking and AI-based landmark detection system for measuring and teaching rehabilitation observation skills
description: A system combining an HTC VIVE XR Elite head-mounted display with built-in infrared eye tracking (spatial accuracy 0.5°–1.1°, 30 Hz sampling), a pre-recorded 15-second VR video of a patient with right-sided hemiparesi...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: saito-k-2026
    resource: "https://doi.org/10.3389/fresc.2026.1775722"
    title: "Saito K, Suzuki M, Iso N, Cho K, Okabe T, Matsumoto T and Yamamoto J (2026) Integration of virtual reality and eye-tracking-based feedback system improves rehabilitation observation skills. Front. Rehabil. Sci. 7:1775722. https://doi.org/10.3389/fresc.2026.1775722"
    author: Saito K, Suzuki M, Iso N, Cho K, Okabe T, Matsumoto T and Yamamoto J
---

# Integrated VR head-mounted display with infrared eye-tracking and AI-based landmark detection system for measuring and teaching rehabilitation observation skills

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q3` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
A system combining an HTC VIVE XR Elite head-mounted display with built-in infrared eye tracking (spatial accuracy 0.5°–1.1°, 30 Hz sampling), a pre-recorded 15-second VR video of a patient with right-sided hemiparesis performing a reaching task, an AI-based prediction system that pre-sets 30 anatomical landmarks, and heatmaps generated from point-of-regard coordinates. The area of visual attention is defined as the region containing a visual attention probability density of 37.5% or higher relative to the peak, and the number of bodily landmarks within it is counted as the quantitative scanning metric. Expert averages from four therapists' five viewings serve as the target heatmap for novices' personalized feedback.

## Design Implications

### Context
#### Requirements
- A successful 5-point calibration within the VR headset verifying sufficient visual function to track targets and distinguish anatomical landmarks
- Expert eye-tracking data recorded as a reference standard (four experts observing the same video five times)
#### Constraints
- The 30 Hz recording rate, chosen for real-time VR rendering priority, is insufficient for analyzing micro-saccade dynamics, though the authors state it is adequate for heatmap-based feedback and dwell times on large Areas of Interest

### Target Learners
- novice occupational therapy students
- rehabilitation learners

### Learning Goals
- behavioral observation skills
- clinical visual scanning strategies

### Claims
- [Expert Novice Vr Scanning Distinction](../claims/expert-novice-vr-scanning-distinction.md) [+M]
- [Vr Eye Tracking Feedback Improves Novice Scanning](../claims/vr-eye-tracking-feedback-improves-novice-scanning.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Calibrate** (prepare): no wiki element named. Complete a 5-point calibration in the VR headset to verify sufficient visual function before observing.
2. **Observe patient video** (shared input): no wiki element named. Watch a pre-recorded 15-second VR video of a patient with right-sided hemiparesis performing a reaching task while gaze is tracked.
3. **Scanning metric** (assess): [Assess performance](../elements/assess-performance.md). Have the number of bodily landmarks within the area of visual attention counted as the quantitative scanning metric.
4. **Expert heatmap comparison** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receive personalized feedback comparing their gaze heatmap to the expert target heatmap.

## Related Designs
- 

## Examples
-

## Key Sources
- Saito K, Suzuki M, Iso N, Cho K, Okabe T, Matsumoto T and Yamamoto J (2026) Integration of virtual reality and eye-tracking-based feedback system improves rehabilitation observation skills. Front. Rehabil. Sci. 7:1775722. https://doi.org/10.3389/fresc.2026.1775722
