---
type: design
id: three-module-bell-inequality-progression
title: Three-module progression of increasing difficulty from Bell-Wigner to original Bell to CHSH inequalities
description: "The material is organized in three modules of increasing difficulty: the Bell-Wigner inequality first, chosen because \"the required mathematics is trivial and the basic assumption can be visualized in a simple way\", t..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: isabella-masina-2025
    resource: "https://arxiv.org/abs/2501.01434"
    title: "Isabella Masina, Giuseppe Lo Presti, Matteo Robbiati, and Michele Grossi. (2025). Simulating Bell inequalities with Qibo. https://arxiv.org/abs/2501.01434"
    author: Isabella Masina, Giuseppe Lo Presti, Matteo Robbiati, and Michele Grossi
---

# Three-module progression of increasing difficulty from Bell-Wigner to original Bell to CHSH inequalities

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The material is organized in three modules of increasing difficulty: the Bell-Wigner inequality first, chosen because "the required mathematics is trivial and the basic assumption can be visualized in a simple way", then the original Bell inequality based on correlations rather than probabilities, and finally the CHSH-type inequalities. Thanks to the unified notation and the increasing level of difficulty, the authors intend the contribution as a useful educational tool for quantum computing courses and outreach events. Each module pairs a short theoretical presentation with the quantum circuit and associated Qibo code.

## Design Implications

### Context
#### Requirements
- Students should already be familiar with bra-ket notation, spin measurement results, composition of angular momenta including spin singlet states, unitary quantum gates, Bell states, and qubits manipulation through elementary quantum circuits
#### Constraints
- 

### Target Learners
- Master students in Physics
- Computer Science students in topical advanced Schools on Computing

### Learning Goals
- introducing entanglement, correlations, hidden variables, and non-locality
- visualizing the transition between classical and quantum regimes

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Bell-Wigner inequality module** (introduce): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Starts the progression with the Bell-Wigner inequality, chosen for its trivial mathematics and simply visualizable assumption, pairing a short theoretical presentation with the quantum circuit and Qibo code.
2. **Original Bell inequality module** (deepen): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Moves to the original Bell inequality, shifting from probabilities to correlations, again pairing theory with the quantum circuit and Qibo code.
3. **CHSH-type inequalities module** (extend): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Completes the increasing-difficulty progression with the CHSH-type inequalities, presented with circuit and Qibo code under the unified notation.

## Related Designs

- [Four-step Bell-test teaching unit moving from discussion of locality and realism to data-driven violation of the CHSH inequality](four-step-bell-test-unit-sequence.md)
- [Challenge-by-modification pattern: learners modify a minimal working program to test their own model](modify-minimal-program-challenge-pattern.md)

## Examples
-

## Key Sources
- Isabella Masina, Giuseppe Lo Presti, Matteo Robbiati, and Michele Grossi. (2025). Simulating Bell inequalities with Qibo. https://arxiv.org/abs/2501.01434
