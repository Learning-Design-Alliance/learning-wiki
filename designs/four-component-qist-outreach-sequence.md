---
type: design
id: four-component-qist-outreach-sequence
title: "Four-component quantum information outreach sequence: lecture, formalism practice, simulator practice, algorithm game"
description: "The outreach program is structured as four sequenced components: \"Overview of QM and QIST (lecture)\", \"Practice with formalism from 'Q is for Quantum' (hands-on activity)\", \"Practice with IBM Q experience (hands-on ac..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: sophia-e-economou-2020
    resource: "https://arxiv.org/abs/2005.07874"
    title: "Sophia E. Economou, Terry Rudolph, and Edwin Barnes. (2020). Teaching quantum information science to high-school and early undergraduate students. https://arxiv.org/abs/2005.07874"
    author: Sophia E. Economou, Terry Rudolph, and Edwin Barnes
---

# Four-component quantum information outreach sequence: lecture, formalism practice, simulator practice, algorithm game

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The outreach program is structured as four sequenced components: "Overview of QM and QIST (lecture)", "Practice with formalism from 'Q is for Quantum' (hands-on activity)", "Practice with IBM Q experience (hands-on activity)", and "Solution of a game based on a quantum algorithm (hands-on activity)". The lecture builds conceptual background, the QI4Q formalism gives students a calculational tool, IBM Q sessions let them test predictions on simulators and hardware, and the game introduces quantum algorithms. The authors report the most comprehensive version was employed over a two-day event in the CTech2 camp.

## Design Implications

### Context
#### Requirements
- Students create IBM Q Experience accounts before coming to the program, partly because of IBM age restrictions on users
#### Constraints
- The approach is not intended to replace proper, linear-algebra-based treatments of QIST

### Target Learners
- high-school students
- early undergraduate students

### Learning Goals
- understanding superposition, entanglement and measurement
- understanding what a quantum algorithm is

### Claims
- [Qist Outreach Without Advanced Math](../claims/qist-outreach-without-advanced-math.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **QM and QIST overview lecture** (build background): [Conceptual Overviews](../elements/conceptual-overviews.md). Builds conceptual background with an overview lecture on quantum mechanics and quantum information science.
2. **Formalism practice** (practice): [Practice](../elements/practice.md). Gives students a calculational tool through hands-on practice with the Q is for Quantum formalism.
3. **IBM Q simulator practice** (test predictions): [Experimentation](../elements/experimentation.md). Lets students test predictions on simulators and hardware in IBM Q experience sessions.
4. **Quantum algorithm game** (introduce algorithms): [Learning Mechanic](../elements/learning-mechanic.md). Introduces quantum algorithms as students solve a game based on a quantum algorithm.

## Related Designs
- 

## Examples
-

## Key Sources
- Sophia E. Economou, Terry Rudolph, and Edwin Barnes. (2020). Teaching quantum information science to high-school and early undergraduate students. https://arxiv.org/abs/2005.07874
