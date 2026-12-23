---
type: design
id: motion-recognition-feedback-motor-learning-mechanism
title: Real-time multimodal feedback plus individualized task configuration as a motor learning mechanism for children with intellectual disability
description: "The article explains the observed motor skill gains through the alignment of the program's design features with motor learning characteristics of children with ID."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: yang-h-and-lee-k-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.2050008"
    title: "Yang H and Lee K (2026) Effects of a motion recognition-based exercise intervention on fundamental motor skills and physical self-efficacy in children with intellectual disabilities: a pilot randomized controlled trial. Front. Psychol. 17:2050008. doi: 10.3389/fpsyg.2026.2050008 https://doi.org/10.3389/fpsyg.2026.2050008"
    author: Yang H and Lee K
---

# Real-time multimodal feedback plus individualized task configuration as a motor learning mechanism for children with intellectual disability

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 2 studies (2 causal), `q3` · 2 of 2 report an effect size

## Description
The article explains the observed motor skill gains through the alignment of the program's design features with motor learning characteristics of children with ID. The system tracks movements via camera-based pose-sensing and "analyzed its accuracy and correspondence with the reference demonstration", delivering visual and auditory cues for incorrect attempts. Immediate multisensory knowledge-of-results feedback, gamification, and individually selected movement sets are proposed to support self-regulated motor learning and mastery experience.

## Design Implications

### Context
#### Requirements
- Motion recognition hardware and real-time movement analysis software configured for adapted physical activity settings
- Trained instructor supervision in a one-to-one delivery format
#### Constraints
- Because the control group received only regular physical education, the specific contribution of the technology cannot be separated from added exercise exposure, one-to-one contact, and individualized programming

### Target Learners
- Elementary school children with intellectual disability

### Learning Goals
- Fundamental motor skill development
- Self-regulated motor learning

### Claims
- [Motion Recognition Intervention Tgmd3 Total Large Effect](../claims/motion-recognition-intervention-tgmd3-total-large-effect.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tracked movement attempt** (practice): [Practice](../elements/practice.md). Performs fundamental motor skills while camera-based pose-sensing tracks the movements.
2. **Accuracy analysis** (assessment): [Assess performance](../elements/assess-performance.md). Has each attempt analyzed for accuracy and correspondence with the reference demonstration.
3. **Multimodal correction** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receives immediate visual and auditory cues for incorrect attempts.
4. **Individualized movement sets** (mastery): no wiki element named. Progresses through individually selected movement sets supporting self-regulated motor learning and mastery experience.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Yang H and Lee K (2026) Effects of a motion recognition-based exercise intervention on fundamental motor skills and physical self-efficacy in children with intellectual disabilities: a pilot randomized controlled trial. Front. Psychol. 17:2050008. doi: 10.3389/fpsyg.2026.2050008 https://doi.org/10.3389/fpsyg.2026.2050008
