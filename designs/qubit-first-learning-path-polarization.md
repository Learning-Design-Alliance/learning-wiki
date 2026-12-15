---
type: design
id: qubit-first-learning-path-polarization
title: "Qubit-first learning path: a two-state axiomatic curriculum using light polarization as the physical realization of qubits"
description: The curriculum introduces quantum mechanics in its axiomatic structure restricted to two-dimensional Hilbert spaces, so that state vectors, superposition, measurement, unitary evolution and entanglement can be taught...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: carlini-2026
    resource: "https://arxiv.org/abs/2610.29834"
    title: "Carlini, A., Lanza, A., Monti, D., Soso, A., Losero, E., Mari, M., Oñate Orozco, M., Bondani, M. (2026). Teaching quantum mechanics in secondary schools: A qubit-first learning path to Bell's inequalities. arXiv. https://arxiv.org/abs/2610.29834"
    author: Carlini, A., Lanza, A., Monti, D., Soso, A., Losero, E., Mari, M., Oñate Orozco, M., Bondani, M
---

# Qubit-first learning path: a two-state axiomatic curriculum using light polarization as the physical realization of qubits

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The curriculum introduces quantum mechanics in its axiomatic structure restricted to two-dimensional Hilbert spaces, so that state vectors, superposition, measurement, unitary evolution and entanglement can be taught with elementary linear algebra. The article maintains "a continuous interplay between mathematical formalism and physical implementation", in which "Light polarization provides the experimental implementation of a qubit, polarization states correspond to vectors in a two-dimensional complex space, wave plates implement unitary transformations, while polarizers realize projective measurements." The progression runs from classical states and the CHSH card game through the two-state formalism and polarization to entanglement and Bell-inequality violation.

## Design Implications

### Context
#### Requirements
- Only elementary mathematical tools already familiar to upper-secondary students: vectors, matrices, basis transformations, complex numbers and probability
#### Constraints
- The article states the traditional historical approach requires extensive classical physics background, which this pathway avoids; the implementations described were extracurricular with more time and laboratory resources than the standard curriculum

### Target Learners
- upper-secondary school students
- in-service secondary-school physics teachers

### Learning Goals
- conceptual foundations of quantum mechanics: states, superposition, measurement, entanglement
- connection between mathematical formalism and experimental practice

### Claims
- [School Bell Test Chsh Violation](../claims/school-bell-test-chsh-violation.md) [+M]
- [Mathematics As Interpretive Language Quantum](../claims/mathematics-as-interpretive-language-quantum.md) [+M]

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): the curriculum opens with a CHSH card game whose rules reproduce quantum correlations, letting upper-secondary students experience Bell-inequality violation as a playable game before the two-state formalism and polarization implementation are mapped onto it

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **CHSH card game** (enact): [Learning Mechanic](../elements/learning-mechanic.md). Starting from classical states, play a CHSH card game whose rules reproduce quantum correlations, experiencing Bell-inequality violation as a playable game before any formalism.
2. **Two-state formalism** (formalize): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Teach state vectors, superposition, measurement, and unitary evolution restricted to two-dimensional Hilbert spaces using only elementary linear algebra.
3. **Polarization implementation** (embody): [Concrete Modeling](../elements/concrete-modeling.md). Map the qubit formalism onto light polarization, with wave plates as unitary transformations and polarizers as projective measurements.
4. **Entanglement and Bell violation** (extend): no wiki element named. Carry the two-state formalism and its polarization implementation through entanglement to Bell-inequality violation.

## Related Designs
- 

## Examples
-

## Key Sources
- Carlini, A., Lanza, A., Monti, D., Soso, A., Losero, E., Mari, M., Oñate Orozco, M., Bondani, M. (2026). Teaching quantum mechanics in secondary schools: A qubit-first learning path to Bell's inequalities. arXiv. https://arxiv.org/abs/2610.29834. [doi:10.21203/rs.3.rs-11352498/v1](https://doi.org/10.21203/rs.3.rs-11352498/v1)
