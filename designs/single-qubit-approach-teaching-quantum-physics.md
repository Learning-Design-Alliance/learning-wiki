---
type: design
id: single-qubit-approach-teaching-quantum-physics
title: Teaching quantum mechanics through the single qubit as the simplest quantum system
description: The article proposes organizing a high-school introduction to quantum mechanics around the single quantum bit.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: wolfgang-dür-2013
    resource: "https://arxiv.org/abs/1312.1463"
    title: "Wolfgang Dür, Stefan Heusler. (2013). What we can learn about quantum physics from a single qubit. arXiv preprint. https://arxiv.org/abs/1312.1463"
    author: Wolfgang Dür, Stefan Heusler
---

# Teaching quantum mechanics through the single qubit as the simplest quantum system

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes organizing a high-school introduction to quantum mechanics around the single quantum bit. States, operations and measurements on the qubit are systematically compared with the classical bit, so that superposition, stochastic measurement behavior, state change under measurement, and the uncertainty relation all arise from one minimal system. The authors state: "We present an approach for teaching quantum physics at high school level based on the simplest quantum system - the single quantum bit (qubit)." Applications such as quantum cryptography and the no-cloning theorem follow from the same framework, and extending to two or more qubits leads to entanglement.

## Design Implications

### Context
#### Requirements
- High-school mathematics: two-dimensional vectors, matrix multiplication and scalar products
- Bloch sphere visualizations usable directly in class
- Discussion of explicit physical realizations alongside the abstract representation
#### Constraints
- The mathematical formulation of full quantum mechanics is complex and needs suited simplifications for high school students
- Entanglement and multi-qubit systems are deferred to a separate publication

### Target Learners
- high school students

### Learning Goals
- superposition principle
- stochastic behavior under measurements
- state change due to measurement
- Heisenberg uncertainty relation

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Start from the single qubit** (introduce): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Introduces quantum mechanics through the single qubit as the simplest quantum system.
2. **Compare with the classical bit** (compare): [Analogies and prior knowledge activation](../elements/analogies-and-prior-knowledge-activation.md). Systematically compares qubit states, operations and measurements with the classical bit.
3. **Core concepts emerge** (derive): no wiki element named. Lets superposition, stochastic measurement behavior, state change and the uncertainty relation arise from the one minimal system.
4. **Applications** (apply): no wiki element named. Derives applications such as quantum cryptography and the no-cloning theorem from the same framework.
5. **Extend to more qubits** (extend): no wiki element named. Extends the framework to two or more qubits, leading toward entanglement (deferred to a separate publication).

## Related Designs

- [The two-state (qubit-first) approach as the framework for a pedagogical reconstruction of QM at high-school level](qubit-first-pedagogical-reconstruction-qm.md)

## Examples
-

## Key Sources
- Wolfgang Dür, Stefan Heusler. (2013). What we can learn about quantum physics from a single qubit. arXiv preprint. https://arxiv.org/abs/1312.1463
