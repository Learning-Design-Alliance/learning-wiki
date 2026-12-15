---
type: design
id: three-assignment-hybrid-quantum-evaluation
title: Three-assignment evaluation scheme culminating in a group bin-packing optimization project on quantum hardware
description: "Student evaluation rests on three homework assignments: two individual assignments covering quantum computing basics and quantum-augmented K-means and SVM classification, and a group assignment covering all concepts r..."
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

# Three-assignment evaluation scheme culminating in a group bin-packing optimization project on quantum hardware

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Student evaluation rests on three homework assignments: two individual assignments covering quantum computing basics and quantum-augmented K-means and SVM classification, and a group assignment covering all concepts required for developing hybrid quantum-classical applications. The group assignment targets bin-packing optimization on quantum hardware using QAOA or VQE, walking groups through preprocessing, QUBO transformation, Ising Hamiltonian transformation, encoding, solution, and analysis of the quantum solution against the classical one using metrics such as distance from optimum. Students may decline to implement a quantum algorithm in Assignment 2 if they justify the decision.

## Design Implications

### Context
#### Requirements
- Groups of maximum three students
- Access to quantum backends and datasets provided by the lecturers
#### Constraints
- Assignment-based evaluation alone made it difficult to cover the topics of all lectures, especially the guest lectures

### Target Learners
- master's students in computer science

### Learning Goals
- designing hybrid quantum-classical applications
- combinatorial optimization with variational quantum algorithms
- encoding classical data into quantum data

### Claims
- [Lo Attainment 85 90 Percent Hybrid Quantum Course](../claims/lo-attainment-85-90-percent-hybrid-quantum-course.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Assignment 1: quantum computing basics** (assess): [Assess performance](../elements/assess-performance.md). Complete an individual assignment covering quantum computing basics.
2. **Assignment 2: quantum-augmented classification** (assess): [Assess performance](../elements/assess-performance.md). Complete an individual assignment on quantum-augmented K-means and SVM classification.
3. **Justified opt-out in Assignment 2** (choose): [Decision-Making](../elements/decision-making.md). Within Assignment 2, decline to implement a quantum algorithm if they can justify the decision.
4. **Group bin-packing project** (apply): [Performance-Based Assessment](../elements/performance-based-assessment.md). In groups of maximum three, take on bin-packing optimization on quantum hardware using QAOA or VQE.
5. **Guided optimization pipeline** (build): [Guided Practice](../elements/guided-practice.md). Follow the staged walkthrough of preprocessing, QUBO transformation, Ising Hamiltonian transformation, encoding, and solution.
6. **Quantum-vs-classical analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Analyze the quantum solution against the classical one using metrics such as distance from optimum.

## Related Designs
- 

## Examples
-

## Key Sources
- Vincenzo De Maio, Meerzhan Kanatbekova, Felix Zilk, Nicolai Friis, Tobias Guggemos and Ivona Brandic. (2024). Training Computer Scientists for the Challenges of Hybrid Quantum-Classical Computing. arXiv preprint. https://arxiv.org/abs/2403.00885
