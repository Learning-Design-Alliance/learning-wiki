---
type: design
id: quantum-gates-as-reflections-unit-circle
title: Introduce quantum gates both as reflections on the unit circle and as truth tables on the basis states
description: A lesson-level design in which one-qubit gates are interpreted geometrically as Drehspiegelungen (reflection-rotations) of the qubit vector on the unit circle — X about the first angle bisector, Z about the horizontal...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: andreas-j-c-woitzik-2020
    resource: "https://arxiv.org/abs/2011.01029"
    title: "Andreas J. C. Woitzik. (2020). Quanteninformationsverarbeitung in der Gymnasialen Oberstufe. https://arxiv.org/abs/2011.01029"
    author: Andreas J. C. Woitzik
---

# Introduce quantum gates both as reflections on the unit circle and as truth tables on the basis states

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A lesson-level design in which one-qubit gates are interpreted geometrically as Drehspiegelungen (reflection-rotations) of the qubit vector on the unit circle — X about the first angle bisector, Z about the horizontal axis, H about the 22.5° axis — which makes gate reversibility immediately evident. Simultaneously the gates are given as truth tables, so that "Somit kann direkt an Bekanntes aus der (klassischen) Informatik angeschlossen werden."

## Design Implications

### Context
#### Requirements
- Truth tables with the basis states are introduced alongside the geometric view to connect to classical informatics.
#### Constraints
- For the teaching unit the X, Z and H gates suffice; the rotation R(θ) is given only for completeness.

### Target Learners
- upper-secondary informatics students

### Learning Goals
- applying simple quantum gates (X, Z, H) to given qubits and understanding gate reversibility

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Geometric gate view** (visualize): [Visual Imagery](../elements/visual-imagery.md). Interprets the X, Z and H gates as Drehspiegelungen of the qubit vector on the unit circle, making gate reversibility immediately evident.
2. **Truth-table link** (connect): [Recall prior knowledge](../elements/recall-prior-knowledge.md). Gives the same gates as truth tables on the basis states to connect to what learners know from classical informatics.
3. **Apply gates** (apply): no wiki element named. Learners apply X, Z and H to given qubits and understand that each gate is reversible.

## Related Designs
- 

## Examples
-

## Key Sources
- Andreas J. C. Woitzik. (2020). Quanteninformationsverarbeitung in der Gymnasialen Oberstufe. https://arxiv.org/abs/2011.01029
