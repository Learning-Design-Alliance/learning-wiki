---
type: design
id: hybrid-quantum-classical-course-pattern
title: "Hybrid Quantum-Classical Systems course pattern: lectures paired with hands-on exercises on real or simulated quantum hardware"
description: "This pattern organizes a master's-level course as a combination of frontal lectures and practical exercises so that computer science students learn quantum computing from an information systems and architecture perspe..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: vincenzo-de-maio-2024
    resource: "https://arxiv.org/abs/2403.00885"
    title: "Vincenzo De Maio, Meerzhan Kanatbekova, Felix Zilk, Nicolai Friis, Tobias Guggemos and Ivona Brandic. (2024). Training Computer Scientists for the Challenges of Hybrid Quantum-Classical Computing. arXiv preprint. https://arxiv.org/abs/2403.00885"
    author: Vincenzo De Maio, Meerzhan Kanatbekova, Felix Zilk, Nicolai Friis, Tobias Guggemos and Ivona Brandic
---

# Hybrid Quantum-Classical Systems course pattern: lectures paired with hands-on exercises on real or simulated quantum hardware

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
This pattern organizes a master's-level course as a combination of frontal lectures and practical exercises so that computer science students learn quantum computing from an information systems and architecture perspective rather than as an isolated standalone machine. Students "learn how to decompose applications and implement computational tasks on a hybrid quantum-classical computational continuum", applying techniques they already know from computer science. Exercises run on real or simulated quantum hardware reached through a cloud frontend, and evaluation is assignment-based, culminating in a group project on hybrid application design.

## Design Implications

### Context
#### Requirements
- Students need bachelor's-level mathematics and computer science knowledge; no prior knowledge of (quantum) physics is assumed
- Access to quantum programming frameworks and to real or simulated quantum backends via cloud providers
#### Constraints
- The measurement-based programming model is not part of the exam material
- Assignments alone made it difficult to cover the topics of all lectures, especially guest lectures

### Target Learners
- master's students in computer science and related subjects

### Learning Goals
- explaining how quantum computation differs from classical models
- decomposing hybrid applications across a quantum-classical continuum
- developing and implementing hybrid quantum algorithms

### Claims
- [Lo Attainment 85 90 Percent Hybrid Quantum Course](../claims/lo-attainment-85-90-percent-hybrid-quantum-course.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lectures** (instruct): no wiki element named. Deliver frontal lectures teaching quantum computing from an information systems and architecture perspective.
2. **Hands-on exercises** (practice): [Practice](../elements/practice.md). Run practical exercises on real or simulated quantum hardware reached through a cloud frontend.
3. **Assignments** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Evaluate learners through assignments on decomposing and implementing tasks on the hybrid continuum.
4. **Group project** (apply): [Application of Knowledge](../elements/application-of-knowledge.md). Design hybrid applications in a group project as the course culmination.

## Related Designs
- 

## Examples
-

## Key Sources
- Vincenzo De Maio, Meerzhan Kanatbekova, Felix Zilk, Nicolai Friis, Tobias Guggemos and Ivona Brandic. (2024). Training Computer Scientists for the Challenges of Hybrid Quantum-Classical Computing. arXiv preprint. https://arxiv.org/abs/2403.00885
