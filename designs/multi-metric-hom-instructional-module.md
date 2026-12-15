---
type: design
id: multi-metric-hom-instructional-module
title: Classroom-oriented multi-metric HOM instructional module for upper-division quantum optics
description: A single-class-meeting module for upper-division undergraduate or early graduate quantum optics that broadens the standard Hong–Ou–Mandel treatment.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: melissa-coronado-arrieta-and-boris-kiefer-2026
    resource: "https://arxiv.org/abs/2605.27751"
    title: "Melissa Coronado-Arrieta and Boris Kiefer. (2026). Beyond the HOM Dip: A Multi-Metric Module for Teaching Two-Mode Quantum Optical Interference. arXiv. https://arxiv.org/abs/2605.27751"
    author: Melissa Coronado-Arrieta and Boris Kiefer
---

# Classroom-oriented multi-metric HOM instructional module for upper-division quantum optics

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A single-class-meeting module for upper-division undergraduate or early graduate quantum optics that broadens the standard Hong–Ou–Mandel treatment. As the authors state, "We present a classroom-oriented instructional module that broadens this treatment by comparing three output metrics—on/off coincidence probabilityP c, cross-correlationg (2)12 , and noise-reduction factor NRF—across four input families: Fock, superposition, coherent, and squeezed light." It combines a simulator, guided activities, specification tables, and a rubric, and is built around three instructional challenges (B1–B3) and five backward-mapped learning goals rather than around simulator features.

## Design Implications

### Context
#### Requirements
- Designed for a single 50-minute class meeting with a predict–observe–explain structure; a compressed version still supports LG1–LG3
#### Constraints
- Deliberately excludes multi-mode entanglement, detector dark counts, timing jitter, mode mismatch, and full loss channels, which the authors call intentional omissions requiring machinery beyond a single-class two-mode module

### Target Learners
- upper-division undergraduate quantum optics students
- early graduate quantum optics students

### Learning Goals
- distinguish quantum from classical interference using amplitude reasoning
- explain why coincidence probability, cross-correlation, and noise-reduction factor need not agree
- use multiple metrics to select input states for objective-dependent applications

### Claims
- 

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): its predict–observe–explain structure, in which students commit to their own predictions about the coincidence/correlation/noise metrics, compare them against the simulator's results across the input families, and explain or reconcile any discrepancies

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Predict** (commit): [Prediction](../elements/prediction.md). Commit to their own predictions about how the coincidence, cross-correlation, and noise-reduction metrics will behave.
2. **Observe** (compare): [Simulation](../elements/simulation.md). Run the simulator across the four input families and compare the results against their predictions.
3. **Explain** (reconcile): no wiki element named. Explain or reconcile any discrepancies between their predictions and the simulator's output.

## Related Designs
- 

## Examples
-

## Key Sources
- Melissa Coronado-Arrieta and Boris Kiefer. (2026). Beyond the HOM Dip: A Multi-Metric Module for Teaching Two-Mode Quantum Optical Interference. arXiv. https://arxiv.org/abs/2605.27751
