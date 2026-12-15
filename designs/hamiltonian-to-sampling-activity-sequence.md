---
type: design
id: hamiltonian-to-sampling-activity-sequence
title: Five-activity predict-observe-explain sequence from Hamiltonian structure to finite measurement statistics
description: "The module's classroom sequence follows the simulator's progression: Hamiltonian structure, eigenstates, computational-basis amplitudes, Born-rule probabilities, and finite measurement statistics."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: boris-kiefer-2026
    resource: "https://arxiv.org/abs/2609.36401"
    title: "Boris Kiefer. (2026). From Two-Level Hamiltonians to Quantum Superposition and Measurement: A Traceable Classroom Module. arXiv. https://arxiv.org/abs/2609.36401"
    author: Boris Kiefer
---

# Five-activity predict-observe-explain sequence from Hamiltonian structure to finite measurement statistics

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The module's classroom sequence follows the simulator's progression: Hamiltonian structure, eigenstates, computational-basis amplitudes, Born-rule probabilities, and finite measurement statistics. Each activity uses a predict-observe-explain structure in which students record a written prediction, compare it with simulator output, and write a brief explanation reconciling the two. The article states predictions are completed individually before simulator interaction and the final written explanations serve as the principal assessment artifacts.

## Design Implications

### Context
#### Requirements
- A simulator or display that keeps the full mathematical sequence visible so students can compare predictions against output at each step
#### Constraints
- Designed for a single 50-minute class meeting, with optional extensions assigned outside class; the article states unitary time evolution is not developed as a separate instructional topic

### Target Learners
- undergraduate quantum-mechanics students in a single class meeting

### Learning Goals
- distinguishing superposition representation from physical splitting; relating Hamiltonian parameters to eigensystem features; applying the Born rule; distinguishing probabilities from finite-sample frequencies; consistent notation

### Claims
- 

## Patterns Used
- [Predict–Observe–Explain (POE) Cycle](../patterns/predict-observe-explain-cycle.md): Each of the five activities runs the full Predict–Observe–Explain cycle in the quantum-simulator setting: students individually commit to a written prediction before seeing simulator output, observe the simulator's result, and write an explanation reconciling prediction and observation, with the cycle repeated across the sequence's tasks

## Related Designs

- [Treat finite sampling as the final step of the physics sequence rather than a separate statistics topic](finite-sampling-as-final-sequence-step.md)
- [Five-activity predict–observe–explain sequence moving from aligned-basis measurement to finite-sample statistics](predict-observe-explain-quantum-superposition-sequence.md)

## Examples
-

## Key Sources
- Boris Kiefer. (2026). From Two-Level Hamiltonians to Quantum Superposition and Measurement: A Traceable Classroom Module. arXiv. https://arxiv.org/abs/2609.36401
