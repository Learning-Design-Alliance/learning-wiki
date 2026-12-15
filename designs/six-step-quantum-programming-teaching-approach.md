---
type: design
id: six-step-quantum-programming-teaching-approach
title: Six-step teaching approach for quantum computer programming and quantum software engineering
description: The article proposes a six-step teaching approach for quantum computer programming and quantum software engineering, developed from experience teaching in two countries.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: majid-haghparast-2024
    resource: "https://arxiv.org/abs/2501.01446"
    title: "Majid Haghparast, Enrique Moguel, Jose Garcia-Alonso, Tommi Mikkonen, Juan Manuel Murillo. (2024). Innovative Approaches to Teaching Quantum Computer Programming and Quantum Software Engineering. https://arxiv.org/abs/2501.01446"
    author: Majid Haghparast, Enrique Moguel, Jose Garcia-Alonso, Tommi Mikkonen, Juan Manuel Murillo
---

# Six-step teaching approach for quantum computer programming and quantum software engineering

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes a six-step teaching approach for quantum computer programming and quantum software engineering, developed from experience teaching in two countries. The steps are: "Establishing the Quantum Foundation", quantum software engineering and the quantum software development lifecycle, "Containerization for Quantum Computer Programming Education", "Programming with Qiskit Package", "Programming With PennyLane", and "Programming With Ocean SDK". The authors state "This approach suggests a common pattern that could eventually be generalized."

## Design Implications

### Context
#### Requirements
- Instructors need access to quantum frameworks (Qiskit, PennyLane, Ocean SDK) and, for real-device work, QPU accounts, which are "usually QPUs are available free for teaching purposes for the universities" per the article's access discussion
#### Constraints
- The approach is based on the authors' teaching experience and "this proposal is subject to review at regular intervals" because technology evolves rapidly; no empirical evaluation has yet been conducted

### Target Learners
- M.Sc. and Ph.D. level university students in quantum computing courses

### Learning Goals
- Quantum computer programming
- Quantum software engineering
- Practical use of quantum SDKs and real quantum devices

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Quantum Foundation** (grounding): no wiki element named. Establishes the quantum foundation before any software work begins.
2. **Quantum Software Engineering Lifecycle** (structuring): no wiki element named. Teaches quantum software engineering and its development lifecycle.
3. **Containerization** (provisioning): no wiki element named. Provides containerized environments for quantum computer programming education.
4. **Qiskit Programming** (practice): [Practice](../elements/practice.md). Learners program with the Qiskit package.
5. **PennyLane Programming** (practice): [Practice](../elements/practice.md). Learners program with the PennyLane framework.
6. **Ocean SDK Programming** (practice): [Practice](../elements/practice.md). Learners program with the Ocean SDK, including work on real QPUs.

## Related Designs

- [Six-step engineering design process as the teaching and learning sequence](engineering-design-six-step-ict-sequence.md)

## Examples
-

## Key Sources
- Majid Haghparast, Enrique Moguel, Jose Garcia-Alonso, Tommi Mikkonen, Juan Manuel Murillo. (2024). Innovative Approaches to Teaching Quantum Computer Programming and Quantum Software Engineering. https://arxiv.org/abs/2501.01446
