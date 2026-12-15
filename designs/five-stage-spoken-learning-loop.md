---
type: design
id: five-stage-spoken-learning-loop
title: Five-stage spoken learning loop with supplementary visual affordances
description: "Kutti AI's interaction design is \"a spoken conversation with five stages\": welcome (a single large haptic-enabled control), spoken lesson delivery paced with natural pauses, voice response captured by a large micropho..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: kadharmoideen-fadurudeen-2026
    resource: "https://arxiv.org/abs/2607.22377"
    title: "Kadharmoideen Fadurudeen. (2026). Kutti AI: A Voice-First, Offline-Capable Learning Companion with Real-Time Struggle Detection for Visually-Impaired Children. https://arxiv.org/abs/2607.22377"
    author: Kadharmoideen Fadurudeen
---

# Five-stage spoken learning loop with supplementary visual affordances

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Kutti AI's interaction design is "a spoken conversation with five stages": welcome (a single large haptic-enabled control), spoken lesson delivery paced with natural pauses, voice response captured by a large microphone control or hands-free mode, adaptive response (encouragement, hint, or simplified question), and a spoken summary with an engagement score (0–100). Visual affordances—screen-reader compatibility, large touch targets, haptic confirmation, high-contrast scheme—are strictly supplementary for low-vision users and sighted caregivers.

## Design Implications

### Context
#### Requirements
- Visual elements may exist for sighted caregivers but must never be required (R1)
#### Constraints
- 

### Target Learners
- visually-impaired children
- low-vision users and sighted caregivers

### Learning Goals
- completing an entire learning session through speech alone

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Welcome** (onboard): no wiki element named. Greets the learner into the spoken session through a single large haptic-enabled control.
2. **Spoken lesson** (instruct): no wiki element named. Delivers the lesson content through speech, paced with natural pauses.
3. **Voice response** (elicit): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). Captures the learner's spoken answer via a large microphone control or hands-free mode.
4. **Adaptive response** (feedback): [Provide Feedback](../elements/provide-feedback.md). Answers the learner's attempt with encouragement, a hint, or a simplified question.
5. **Spoken summary** (assess): [Assess performance](../elements/assess-performance.md). Closes the session with a spoken summary and an engagement score from 0 to 100.

## Related Designs
- 

## Examples
-

## Key Sources
- Kadharmoideen Fadurudeen. (2026). Kutti AI: A Voice-First, Offline-Capable Learning Companion with Real-Time Struggle Detection for Visually-Impaired Children. https://arxiv.org/abs/2607.22377
