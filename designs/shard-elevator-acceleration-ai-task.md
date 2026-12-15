---
type: design
id: shard-elevator-acceleration-ai-task
title: Shard elevator ride smartphone acceleration dataset with AIRIS-structured student guide
description: A concrete classroom task in which a smartphone recorded vertical acceleration during a downward elevator ride in the Shard (London) from floor 34 to the ground floor, held vertically against the elevator wall so only...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: jochen-kuhn-2026
    title: "Jochen Kuhn, Stefan Küchemann, David J. Rakestraw, & Patrik Vogt. (2026). It's Not the Tool, It's the Task: A Framework for Cognitively Activated AI Augmentation in Physics Instruction."
    author: "Jochen Kuhn, Stefan Küchemann, David J. Rakestraw, & Patrik Vogt"
---

# Shard elevator ride smartphone acceleration dataset with AIRIS-structured student guide

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A concrete classroom task in which a smartphone recorded vertical acceleration during a downward elevator ride in the Shard (London) from floor 34 to the ground floor, held vertically against the elevator wall so only the y-component is meaningful. The dataset is released with the paper: "the dataset is provided with this paper, and the same AIRIS structure applies to any phenomenon that can be measured, modelled, and interpreted". Students predict, delegate visualization and integration to AI, then interpret and reflect.

## Design Implications

### Context
#### Requirements
- No access to the Shard or any moving vehicle is required because the dataset is supplied
- Conceptual knowledge of acceleration, numerical integration, and kinematic relations must be established through prior instruction
#### Constraints
- The sensor data required correction for a systematic offset, determined as the mean acceleration during the constant-velocity interval from 15 s to 20 s (a_offset = 0.042 m/s2)

### Target Learners
- introductory physics students

### Learning Goals
- characterizing motion from real acceleration data
- relating a-t, v-t, and s-t representations

### Claims
- 

## Patterns Used
- [AIRIS framework for cognitively activated AI augmentation](airis-framework-cognitively-activated-ai-augmentation.md): students predict, delegate visualisation and integration to AI, then interpret and reflect
- [Cognitive Activation](../principles/cognitive-activation.md): the prediction and interpretation steps keep the reasoning with the students while AI does the routine computation
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): students first commit to their own predictions of the elevator motion, the AI is confined to a routine role (visualisation and numerical integration of the acceleration data, not interpretation), and students then critically interpret and reflect on the AI output against their predictions

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Predict the ride** (commit): [Prediction](../elements/prediction.md). Students first commit to their own predictions of the elevator's motion before any data is analysed.
2. **Delegate to AI** (offload): no wiki element named. Students hand the routine visualisation and numerical integration of the acceleration data to the AI, which is barred from interpreting it.
3. **Interpret the output** (interpret): no wiki element named. Students critically interpret the AI-produced graphs and integrated quantities, keeping the reasoning with themselves.
4. **Reflect against predictions** (evaluate): no wiki element named. Students reflect on the AI output against the predictions they committed to at the start.

## Principles Applied
- [Cognitive Activation](../principles/cognitive-activation.md)

## Related Designs
- [Teacher as guardian of the AI task structure](../strategies/teacher-guardian-of-ai-task-structure.md)

## Examples
-

## Key Sources
- Jochen Kuhn, Stefan Küchemann, David J. Rakestraw, & Patrik Vogt. (2026). It's Not the Tool, It's the Task: A Framework for Cognitively Activated AI Augmentation in Physics Instruction.
