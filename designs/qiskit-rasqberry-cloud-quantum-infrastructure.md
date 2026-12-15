---
type: design
id: qiskit-rasqberry-cloud-quantum-infrastructure
title: "Course infrastructure: IBM Qiskit framework with RasQberry simulator and cloud access to real quantum machines"
description: "The course gives students access to the university's HPC infrastructure and selects IBM Qiskit as the quantum programming framework because it \"provides sufficient didactic resources, including an online textbook and..."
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

# Course infrastructure: IBM Qiskit framework with RasQberry simulator and cloud access to real quantum machines

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course gives students access to the university's HPC infrastructure and selects IBM Qiskit as the quantum programming framework because it "provides sufficient didactic resources, including an online textbook and a series of tutorials to support the students in their learning". Quantum hardware access includes a laboratory simulator, a RasQberry device offered by IBM that augments students' personal simulation capabilities, and execution on real quantum machines through the open plans of providers such as IBM Quantum and Amazon Braket.

## Design Implications

### Context
#### Requirements
- A quantum programming framework supporting execution with different quantum backends
- University HPC infrastructure for exercises
#### Constraints
- 

### Target Learners
- master's students in computer science and related subjects

### Learning Goals
- programming quantum circuits
- executing algorithms on real and simulated quantum hardware

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Learn with Qiskit resources** (instruct): no wiki element named. Students build quantum programming foundations from Qiskit's online textbook and tutorial series.
2. **Practice on simulators** (practice): [Simulation](../elements/simulation.md). Students run circuit exercises on the laboratory simulator and their personal RasQberry device.
3. **Execute on real hardware** (apply): no wiki element named. Students run quantum algorithms on real machines through providers' open plans.

## Related Designs
- 

## Examples
-

## Key Sources
- Vincenzo De Maio, Meerzhan Kanatbekova, Felix Zilk, Nicolai Friis, Tobias Guggemos and Ivona Brandic. (2024). Training Computer Scientists for the Challenges of Hybrid Quantum-Classical Computing. arXiv preprint. https://arxiv.org/abs/2403.00885
