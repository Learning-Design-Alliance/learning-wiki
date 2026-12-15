---
type: design
id: hhl-walkthrough-design-characteristics-pattern
title: Five design characteristics of a complex-algorithm teaching example
description: "The article enumerates the characteristics that distinguish its HHL teaching example from examples available elsewhere: a step-by-step, self-contained analytical discussion; a numerical example in bra-ket notation mir..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: anika-zaman-2022
    resource: "https://arxiv.org/abs/2108.09004"
    title: "Anika Zaman, Hector Jose Morrell, Hiu Yung Wong. (2022). A Step-by-Step HHL Algorithm Walkthrough to Enhance Understanding of Critical Quantum Computing Concepts. IEEE Access, Volume 3, 2022. https://arxiv.org/abs/2108.09004"
    author: Anika Zaman, Hector Jose Morrell, Hiu Yung Wong
---

# Five design characteristics of a complex-algorithm teaching example

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article enumerates the characteristics that distinguish its HHL teaching example from examples available elsewhere: a step-by-step, self-contained analytical discussion; a numerical example in bra-ket notation mirroring the analytical equations; Matlab code matching the numerical example exactly; qiskit code runnable in IBM simulation and hardware; and tracing all four qubits throughout without simplification. The article writes, "Firstly, the HHL algorithm is discussed analytically step-by-step and is self-contained. Secondly, a numerical example is given in bra-ket notation mirroring the analytical equations."

## Design Implications

### Context
#### Requirements
- Availability of both matrix-based code and a programmable quantum circuit corresponding to the same example
#### Constraints
- Existing simpler examples often lack matrix representation and combine fewer core concepts

### Target Learners
- students reinforcing basic quantum computing concepts with a relatively complex algorithm

### Learning Goals
- appreciating the roles and interplay of basic quantum concepts in a realistic algorithm

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Analytical walkthrough** (explain): [Worked Examples](../elements/worked-examples.md). Discusses the HHL algorithm analytically, step by step and self-contained.
2. **Numerical example** (illustrate): [Worked Examples](../elements/worked-examples.md). Gives a numerical example in bra-ket notation mirroring the analytical equations.
3. **Matlab implementation** (implement): [Demonstration](../elements/demonstration.md). Supplies Matlab code matching the numerical example exactly.
4. **Qiskit circuit** (run): [Simulation](../elements/simulation.md). Supplies qiskit code for the same example, runnable in IBM simulation and hardware.

## Related Designs
- 

## Examples
-

## Key Sources
- Anika Zaman, Hector Jose Morrell, Hiu Yung Wong. (2022). A Step-by-Step HHL Algorithm Walkthrough to Enhance Understanding of Critical Quantum Computing Concepts. IEEE Access, Volume 3, 2022. https://arxiv.org/abs/2108.09004
