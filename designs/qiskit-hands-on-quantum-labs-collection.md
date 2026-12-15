---
type: design
id: qiskit-hands-on-quantum-labs-collection
title: Seven Qiskit-based hands-on quantum programming labs with handouts and templates
description: "A collection of seven dedicated lab sessions (Python/Jupyter warm-up, entanglement, quantum gates and circuits, QKD, Deutsch and Deutsch-Jozsa, Simon's algorithm, Grover's algorithm with 3-SAT) built on IBM's Qiskit."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: janche-sang-2025
    resource: "https://arxiv.org/abs/2308.14002"
    title: "Janche Sang, Chansu Yu. (2025). Hands-on Quantum Programming Labs for EECS Students. arXiv. https://arxiv.org/abs/2308.14002"
    author: Janche Sang, Chansu Yu
---

# Seven Qiskit-based hands-on quantum programming labs with handouts and templates

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A collection of seven dedicated lab sessions (Python/Jupyter warm-up, entanglement, quantum gates and circuits, QKD, Deutsch and Deutsch-Jozsa, Simon's algorithm, Grover's algorithm with 3-SAT) built on IBM's Qiskit. Students follow handout procedures step by step, modify program templates, and verify results against textbook examples. The authors state "The full lab handouts and program templates are provided for interested instructors" and that the report can serve as an instructor's manual for quantum programming education.

## Design Implications

### Context
#### Requirements
- A single quantum programming environment (Qiskit) taught throughout the course
- Access to simulators or actual IBM quantum computers via free accounts
#### Constraints
- Many experiments are tied to the Bernhardt textbook Quantum Computing for Everyone and verify results against its examples

### Target Learners
- EECS senior undergraduate students

### Learning Goals
- quantum programming
- understanding quantum algorithms

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Python/Jupyter warm-up** (onboard): [Practice](../elements/practice.md). Starts the lab sequence with a dedicated warm-up session practicing Python and Jupyter before quantum content.
2. **Follow the lab handouts** (guide): [Guided Practice](../elements/guided-practice.md). Works through each Qiskit lab by following the handout procedures step by step.
3. **Modify program templates** (apply): no wiki element named. Edits the provided program templates to build entanglement, gates, QKD, and the Deutsch-Jozsa, Simon, and Grover algorithms.
4. **Verify against the textbook** (check): [Self-Assessment](../elements/self-assessment.md). Checks their lab results against the worked examples in the Bernhardt textbook Quantum Computing for Everyone.

## Related Designs
- 

## Examples
-

## Key Sources
- Janche Sang, Chansu Yu. (2025). Hands-on Quantum Programming Labs for EECS Students. arXiv. https://arxiv.org/abs/2308.14002
