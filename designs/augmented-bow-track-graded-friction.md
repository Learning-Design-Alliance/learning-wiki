---
type: design
id: augmented-bow-track-graded-friction
title: Augmented bow track with graded friction feedback
description: A speculative clip-on augmentation positioned between the bridge and fingerboard, using two moving tensioners that hold the bow and shift position according to the string being played.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: shi-shi-lingyun-chen-zitao
    resource: "https://arxiv.org/abs/2607.18598"
    title: "Shi Shi, Lingyun Chen, Zitao Zhang, Amanda R. Draper, and Eli Blevis. 2026. Designing for What Cannot Be Seen: Supporting Embodied String Learning for Musicians with Blindness and Low-Vision. The 28th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS '26). https://arxiv.org/abs/2607.18598"
---

# Augmented bow track with graded friction feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 2 studies (2 qualitative), `q2` · 0 of 2 report an effect size

## Description
A speculative clip-on augmentation positioned between the bridge and fingerboard, using two moving tensioners that hold the bow and shift position according to the string being played. Rather than enforcing a fixed path, it makes bow deviation perceptible through graded friction that increases as the bow drifts, aiming to build muscle memory through repeated practice. Envisioned functions include non-visual feedback for drift and contact-point change, continuous low-attention feedback enabling mid-stroke correction, adaptive bow-lane awareness for dynamics, and practice scaffolding with post-practice summaries.

## Design Implications

### Context
#### Requirements
- Must preserve freedom of movement and function as a learning companion rather than define a single correct technique or replace instruction.
#### Constraints
- Speculative concept not yet evaluated in deployed contexts; the authors state whether it works in practice remains to be evaluated.

### Target Learners
- Violin and viola learners with blindness and low-vision

### Learning Goals
- Straight bow path, contact-point awareness, and bow-lane control for dynamics

### Claims
- [Blv Bow Drift Late Detection Over Gripping](../claims/blv-bow-drift-late-detection-over-gripping.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Practice with the augmentation** (repeated practice): [Drill & Practice](../elements/drill-practice.md). Repeat bow strokes with the clip-on track as a learning companion to build muscle memory.
2. **Sense drift through friction** (feedback): [Provide Feedback](../elements/provide-feedback.md). Perceive bow deviation and contact-point change non-visually as graded friction increases.
3. **Correct mid-stroke** (correction): [Immediate Feedback](../elements/immediate-feedback.md). Adjust the bow during the stroke using continuous low-attention feedback.
4. **Review post-practice summary** (reflection): no wiki element named. Consolidate bow-lane control using post-practice summaries as scaffolding.

## Principles Applied
- [Technology should augment, not supplant, learning processes in student-centered environments](../principles/technology-augments-not-supplants-processes.md)

## Related Designs

- [Augmented bow hold aid with finger pressure force mapping](augmented-bow-hold-aid-force-mapping.md)
- [Left-hand alignment wearable with personalized baseline and event-based haptic feedback](left-hand-alignment-wearable-haptic.md)

## Examples
-

## Key Sources
- Shi Shi, Lingyun Chen, Zitao Zhang, Amanda R. Draper, and Eli Blevis. 2026. Designing for What Cannot Be Seen: Supporting Embodied String Learning for Musicians with Blindness and Low-Vision. The 28th International ACM SIGACCESS Conference on Computers and Accessibility (ASSETS '26). https://arxiv.org/abs/2607.18598
