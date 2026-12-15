---
type: strategy
id: cloud-quantum-platforms-school-use
title: Use cloud-accessible quantum computing platforms so students run circuits on real quantum hardware
description: At a symbolic, language-based level, the article describes platforms offering free cloud access to quantum computing power, such as Quantum Inspire and IBM Quantum with its drag-and-drop graphical interface and the qi...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-20
sources:
  - id: paparo-2024
    resource: "https://arxiv.org/abs/2407.12340"
    title: "Paparo, G., Finsterhoelzl, R., Waldvogel, B., and Grillenberger, M. (2024). Teaching Quantum Informatics at School: Computer Science Principles and Standards. arXiv preprint. https://arxiv.org/abs/2407.12340"
    author: Paparo, G., Finsterhoelzl, R., Waldvogel, B., and Grillenberger, M
---

# Use cloud-accessible quantum computing platforms so students run circuits on real quantum hardware

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
At a symbolic, language-based level, the article describes platforms offering free cloud access to quantum computing power, such as Quantum Inspire and IBM Quantum with its drag-and-drop graphical interface and the qiskit Python SDK. Students "can build their qubit circuits and run them on a real quantum computer, experiencing quantum computing and its limitations", comparing simulation with the real computer to understand error mitigation and correction. The IBM textbook is aimed at university students and would need simplification for school use.

## Design Implications

### Context
#### Requirements
- Adapt and simplify existing materials (e.g. the IBM qiskit textbook) according to students' knowledge, needs and available time
#### Constraints
- The IBM textbook is aimed at university students with high motivation and interest in mathematics; platforms require registration

### Target Learners
- upper secondary school students

### Target Learning Goals
- quantum computing systems, quantum algorithms, error mitigation and correction

## Related Patterns
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): carries out Authenticate

## Related Strategies

- [Quantum hardware exploration assignments balancing authentic device access with simulator substitutes](quantum-hardware-exploration-assignments-strategy.md)
- [Teach quantum computing through reproducible code boxes that students run locally and on real quantum hardware](reproducible-code-boxes-quantum-teaching-strategy.md)
- [Alternate pen-and-paper predictions with IBM Q runs so students test their own circuit calculations](predict-then-test-pen-paper-ibm-q.md)
- [Use two access tiers (pulse-level and circuit-level) when teaching with an on-premises quantum computer](on-premises-quantum-two-access-tiers-education.md)
- [Use real-hardware experiment results that deviate from theory to motivate a discussion of quantum error correction](real-hardware-error-observation-strategy.md)
- [Use no-code interactive circuit simulators as an on-ramp to quantum computing frameworks and hardware](no-code-simulator-onramp-quantum-computing.md)
- [Design quantum courses around cloud-based platforms and simulators where hardware access is limited](cloud-based-quantum-platforms-course-design.md)
- [Sequence Qiskit instruction from environment setup through real-QPU job submission with multi-platform examples](qiskit-qpu-job-submission-sequence.md)

## Examples
-

## Key Sources
- Paparo, G., Finsterhoelzl, R., Waldvogel, B., and Grillenberger, M. (2024). Teaching Quantum Informatics at School: Computer Science Principles and Standards. arXiv preprint. https://arxiv.org/abs/2407.12340. [doi:10.48550/arxiv.2407.12340](https://doi.org/10.48550/arxiv.2407.12340)
