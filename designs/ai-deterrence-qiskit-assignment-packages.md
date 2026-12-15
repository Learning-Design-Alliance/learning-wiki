---
type: design
id: ai-deterrence-qiskit-assignment-packages
title: Three AI-deterrence-modified autogradable Qiskit assignment packages (HW1–HW3) with layered personalization and grading
description: "Three complete take-home homework packages for an undergraduate quantum software course: HW1 (seeded basis-state circuits with bit flips and customized measurement mappings), HW2 (QFT followed by inverse-transform rec..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: alexei-kaltchenko-and-gurnivaj-tiwana-2026
    resource: "https://arxiv.org/abs/2608.19707"
    title: "Alexei Kaltchenko and Gurnivaj Tiwana. (2026). ChatGPT Solves All Tested Qiskit Homework Assignments. arXiv. https://arxiv.org/abs/2608.19707"
    author: Alexei Kaltchenko and Gurnivaj Tiwana
---

# Three AI-deterrence-modified autogradable Qiskit assignment packages (HW1–HW3) with layered personalization and grading

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Three complete take-home homework packages for an undergraduate quantum software course: HW1 (seeded basis-state circuits with bit flips and customized measurement mappings), HW2 (QFT followed by inverse-transform recovery with circuit metrics and an optional hardware extension), and HW3 (seeded Deutsch–Jozsa with customized oracle masks). Each used a deterministic student identifier so an instructor-side reference could regenerate the configuration, and layers included exact JSON submissions, hidden deterministic references, circuit metrics, reflections, and optional IBM Quantum execution.

## Design Implications

### Context
#### Requirements
- An instructor-side reference that regenerates each student's seeded configuration and expected output so personalization works without a separate answer key per student
#### Constraints
- In the tested designs, these deterrence layers did not prevent direct ChatGPT completion

### Target Learners
- undergraduate quantum software development students

### Learning Goals
- count-key ordering in Qiskit
- QFT and inverse-QFT recovery
- Deutsch–Jozsa oracle construction and classification

### Claims
- [Chatgpt Completes All 150 Qiskit Homework Sessions](../claims/chatgpt-completes-all-150-qiskit-homework-sessions.md) [-M]
- [Why Qiskit Deterrence Layers Failed](../claims/why-qiskit-deterrence-layers-failed.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Personalized configuration** (personalize): no wiki element named. Receives a seeded, per-student circuit configuration generated from their deterministic student identifier.
2. **Circuit construction** (produce): [Performance-Based Assessment](../elements/performance-based-assessment.md). Builds their seeded basis-state, QFT, or Deutsch–Jozsa circuits with customized mappings and oracle masks.
3. **JSON submission** (submit): [Submission](../elements/submission.md). Submits exact JSON outputs at the assignment's structured checkpoint.
4. **Autograded checking** (assess): [Assess performance](../elements/assess-performance.md). Is autograded against hidden deterministic references and circuit metrics.
5. **Reflection** (reflect): no wiki element named. Writes reflections on their circuit work and results.
6. **Optional hardware run** (extend): [Experimentation](../elements/experimentation.md). Optionally executes their circuits on IBM Quantum hardware.

## Related Designs
- 

## Examples
-

## Key Sources
- Alexei Kaltchenko and Gurnivaj Tiwana. (2026). ChatGPT Solves All Tested Qiskit Homework Assignments. arXiv. https://arxiv.org/abs/2608.19707
