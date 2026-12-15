---
type: design
id: left-hand-alignment-wearable-haptic
title: Left-hand alignment wearable with personalized baseline and event-based haptic feedback
description: A lightweight narrow band (approximately 1.5 cm wide) worn around the lower forearm near the wrist, intended to sense wrist alignment and forearm rotation using wearable sensing modalities such as orientation and surf...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: shi-shi-lingyun-chen-zitao
    resource: "https://arxiv.org/abs/2607.18598"
    title: "Shi Shi, Lingyun Chen, Zitao Zhang, Amanda R. Draper, and Eli Blevis. 2026. Designing for What Cannot Be Seen: Supporting Embodied String Learning for Musicians with Blindness and Low-Vision. The 28th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS '26). https://arxiv.org/abs/2607.18598"
---

# Left-hand alignment wearable with personalized baseline and event-based haptic feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A lightweight narrow band (approximately 1.5 cm wide) worn around the lower forearm near the wrist, intended to sense wrist alignment and forearm rotation using wearable sensing modalities such as orientation and surface movement. It learns an individualized baseline rather than enforcing a universal correct posture, and provides brief, localized haptic feedback when sustained deviation such as wrist collapse or insufficient arm rotation is detected. Envisioned functions include intonation-related technique support and selective use during warm-ups or drills, removed during musical interpretation to avoid over-reliance.

## Design Implications

### Context
#### Requirements
- Form factor must be lightweight and non-obstructive, preserving left-hand mobility for bow hold, shifting, and vibrato.
#### Constraints
- The authors state that reliably inferring wrist collapse and rotation from a narrow wristband remains an open sensing question rather than a solved one.

### Target Learners
- Violin and viola learners with blindness and low-vision

### Learning Goals
- Wrist–forearm alignment, arm rotation across string crossings, and indirectly, intonation

### Claims
- [Blv Wrist Alignment Undetectable In Action](../claims/blv-wrist-alignment-undetectable-in-action.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Baseline calibration** (Personalize): no wiki element named. The wearable learns the learner's own wrist–forearm alignment baseline instead of imposing a universal posture.
2. **Haptic correction while playing** (Correct): [Immediate Feedback](../elements/immediate-feedback.md). The band buzzes briefly at the forearm when sustained deviation like wrist collapse or poor rotation is detected.
3. **Warm-ups and drills** (Practice): [Drill & Practice](../elements/drill-practice.md). The learner wears the device selectively during warm-ups and technical drills.
4. **Interpretation without the band** (Fade support): no wiki element named. The learner removes the wearable for musical interpretation so as not to depend on it.

## Related Designs

- [Augmented bow track with graded friction feedback](augmented-bow-track-graded-friction.md)

## Examples
-

## Key Sources
- Shi Shi, Lingyun Chen, Zitao Zhang, Amanda R. Draper, and Eli Blevis. 2026. Designing for What Cannot Be Seen: Supporting Embodied String Learning for Musicians with Blindness and Low-Vision. The 28th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS '26). https://arxiv.org/abs/2607.18598
