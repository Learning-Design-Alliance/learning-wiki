---
type: design
id: concepts-first-quantum-course-sequence
title: "Concepts-first quantum course sequence: classical logic, then quantum superposition, then applications, ending in a discovery transition to linear algebra"
description: A semester-long course design (roughly 20 lectures) that defers formal mathematics.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: sophia-e-economou-and-edwin-barnes-2022
    resource: "https://arxiv.org/abs/2210.02868"
    title: "Sophia E. Economou and Edwin Barnes. (2022). Hello Quantum World! A rigorous but accessible first-year university course in quantum information science. arXiv. https://arxiv.org/abs/2210.02868"
    author: Sophia E. Economou and Edwin Barnes
---

# Concepts-first quantum course sequence: classical logic, then quantum superposition, then applications, ending in a discovery transition to linear algebra

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A semester-long course design (roughly 20 lectures) that defers formal mathematics. "The course begins with the introduction of the shapes as (classical) bits along with boxes representing classical gates", then introduces superposition via the mist representation and the Hadamard gate, measurement and probabilities, entanglement, quantum key distribution, algorithms (Deutsch, Grover), teleportation, and error correction. Only after most of the semester does it transition to linear algebra by omitting shapes and keeping coefficients, so that "Most students can actually find the matrices on their own, drawing from their experience and practice with the pictorial representation."

## Design Implications

### Context
#### Requirements
- Lectures must include in-class practice problems with real-time instructor help; each lecture has associated homework
#### Constraints
- First part of the course restricts states to real, integer coefficients; the Hadamard gate is the only intrinsically quantum gate used throughout

### Target Learners
- first-year undergraduates in a QISE minor
- quantum-aware non-majors

### Learning Goals
- quantum circuits and gates
- entanglement and teleportation
- quantum algorithms
- quantum error correction
- foundations for linear algebra

### Claims
- [High School Math Sufficient Quantum Information Fundamentals](../claims/high-school-math-sufficient-quantum-information-fundamentals.md) [+W]
- Pictorial Mist Notation Distinct Shapes [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Classical foundations** (establish basics): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Start with shapes as (classical) bits and boxes as classical gates, deferring formal mathematics.
2. **Pictorial superposition** (introduce concepts): [Concrete Modeling](../elements/concrete-modeling.md). Introduce superposition, the Hadamard gate, and measurement with probabilities through the mist shape notation.
3. **Quantum applications** (apply concepts): no wiki element named. Build entanglement, quantum key distribution, algorithms, teleportation, and error correction on the pictorial concepts.
4. **Discovery transition to linear algebra** (discover formalism): [Invention](../elements/invention.md). Omit shapes and keep coefficients so students find the matrices on their own from their pictorial experience.

## Related Designs
- 

## Examples
-

## Key Sources
- Sophia E. Economou and Edwin Barnes. (2022). Hello Quantum World! A rigorous but accessible first-year university course in quantum information science. arXiv. https://arxiv.org/abs/2210.02868
