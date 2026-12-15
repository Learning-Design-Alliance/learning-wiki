---
type: design
id: predict-observe-explain-quantum-superposition-sequence
title: Five-activity predict–observe–explain sequence moving from aligned-basis measurement to finite-sample statistics
description: "The module's five activities follow a repeated structure: \"Each activity uses a predict–observe–explain structure."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: boris-kiefer-2026
    resource: "https://arxiv.org/abs/2605.23976v1"
    title: "Boris Kiefer. (2026). A Research-Informed Module on Quantum Superposition for Rapid Classroom Adoption. arXiv preprint. https://arxiv.org/abs/2605.23976v1"
    author: Boris Kiefer
---

# Five-activity predict–observe–explain sequence moving from aligned-basis measurement to finite-sample statistics

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The module's five activities follow a repeated structure: "Each activity uses a predict–observe–explain structure. Students first record a written prediction, then compare it with the simulator output, and finally write a brief explanation reconciling the two." Activities move from aligned-basis measurement (Activity 1), through global-phase labeling (2), incompatible-basis coherence versus mixture (3, the conceptual core), general basis exploration (4), to finite sampling and uncertainty (5). Written explanations are collected as the main assessment artifacts.

## Design Implications

### Context
#### Requirements
- Predictions are completed individually before simulator interaction
#### Constraints
- The ordered-operations extension is assigned only as a supplementary challenge so the main sequence remains focused on basis and probability

### Target Learners
- introductory undergraduate quantum mechanics students

### Learning Goals
- basis-aware measurement prediction
- separating sampling variability from state change

### Claims
- 

## Patterns Used
- [Predict–Observe–Explain (POE) Cycle](../patterns/predict-observe-explain-cycle.md): structuring each of the five simulator-based activities as a repeated cycle in which students commit to a written prediction, observe the simulator's measurement output, and write an explanation reconciling prediction with observation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Written prediction** (commit): [Prediction](../elements/prediction.md). Record a written prediction individually before any simulator interaction.
2. **Simulator observation** (compare): [Simulation](../elements/simulation.md). Compare the recorded prediction with the simulator's measurement output.
3. **Reconciling explanation** (reconcile): no wiki element named. Write a brief explanation reconciling prediction with observation.
4. **Explanation artifacts** (assess): [Constructed-Response Assessment Items](../elements/constructed-response-assessment-items.md). Submit the written explanation, which is collected as the main assessment artifact.
5. **Activity progression** (sequence): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Move through five activities from aligned-basis measurement to finite sampling and uncertainty.
6. **Supplementary extension** (extend): no wiki element named. Attempt the ordered-operations extension as a supplementary challenge after the main sequence.

## Related Designs

- [Five-activity predict-observe-explain sequence from Hamiltonian structure to finite measurement statistics](hamiltonian-to-sampling-activity-sequence.md)

## Examples
-

## Key Sources
- Boris Kiefer. (2026). A Research-Informed Module on Quantum Superposition for Rapid Classroom Adoption. arXiv preprint. https://arxiv.org/abs/2605.23976v1
