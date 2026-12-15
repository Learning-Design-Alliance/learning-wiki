---
type: design
id: vr-assembly-word-learning-game-element
title: VR object-assembly word-learning game and matched PC passive-viewing condition
description: "The authors developed both training programs for this study: a VR game on Meta Quest Pro headsets, implemented in Unity 3D, in which children assembled 3D segmented ancient farming tools with hand controllers, after w..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: rudling-2026
    resource: "https://doi.org/10.1038/s41539-025-00395-2"
    title: "Rudling, M., Rumetshofer, T., Nirme, J. & Mårtensson, J. (2026). Embodied Word Learning in Schools and Sustained Attention in Virtual Reality. npj Science of Learning. https://doi.org/10.1038/s41539-025-00395-2"
    author: "Rudling, M., Rumetshofer, T., Nirme, J. & Mårtensson, J"
---

# VR object-assembly word-learning game and matched PC passive-viewing condition

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 against) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The authors developed both training programs for this study: a VR game on Meta Quest Pro headsets, implemented in Unity 3D, in which children assembled 3D segmented ancient farming tools with hand controllers, after which the word appeared on a blackboard with a spoken recording played three times; and a matched PC condition in PsychoPy showing 15-second assembly videos without hands. The VR environment "was deliberately designed to minimize visual distractions". Each 18-word VR set took on average 19.40 minutes; each PC session took 8 minutes.

## Design Implications

### Context
#### Requirements
- Head-mounted displays with hand controllers and inside-out movement tracking, and laptop delivery of the PC and recall tests
#### Constraints
- In this implementation the VR environment "is still richer than the very plain PC user interface", which the authors suggest may have added strain on attentional load
- Words were exposed only once per learning phase and training lasted one week per condition

### Target Learners
- middle-school children ages 9-13

### Learning Goals
- recognition and recall of 108 novel spoken and written word forms paired with unfamiliar objects

### Claims
- [Pc Beats Vr Word Recall Children](../claims/pc-beats-vr-word-recall-children.md) [-M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Object assembly** (Interactive encoding): [Learning Mechanic](../elements/learning-mechanic.md). Children assemble 3D segmented ancient farming tools with hand controllers in the VR game, while the matched PC condition shows 15-second assembly videos without hands.
2. **Word exposure** (Label presentation): no wiki element named. The word for the assembled tool appears on a blackboard while a spoken recording of it plays three times.
3. **Training week** (Repeat cycle): no wiki element named. The assemble-then-label cycle repeats across 18-word sets, with each word exposed only once, over one week of training per condition.
4. **Recall test** (Assess recall): [Assess performance](../elements/assess-performance.md). Recognition and recall of the trained spoken and written word forms is tested via laptop delivery.

## Related Designs
- 

## Examples
-

## Key Sources
- Rudling, M., Rumetshofer, T., Nirme, J. & Mårtensson, J. (2026). Embodied Word Learning in Schools and Sustained Attention in Virtual Reality. npj Science of Learning. https://doi.org/10.1038/s41539-025-00395-2
