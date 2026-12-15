---
type: design
id: bloch-sphere-tutorial-element
title: Research-based Bloch sphere tutorial with isometric-projection illustrations and QuVis visualization support
description: "A research-based tutorial on the Bloch sphere developed, validated, and implemented in an interdisciplinary undergraduate course, \"Foundations of Quantum Computing and Quantum Information,\" the only mandatory course i..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: peter-hu-2023
    resource: "https://doi.org/10.1088/1361-6404/ad2393"
    title: "Peter Hu, Yangqiuting Li, Roger S. K. Mong, and Chandralekha Singh. (2023). Student Understanding of the Bloch Sphere. https://doi.org/10.1088/1361-6404/ad2393"
    author: Peter Hu, Yangqiuting Li, Roger S. K. Mong, and Chandralekha Singh
---

# Research-based Bloch sphere tutorial with isometric-projection illustrations and QuVis visualization support

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
A research-based tutorial on the Bloch sphere developed, validated, and implemented in an interdisciplinary undergraduate course, "Foundations of Quantum Computing and Quantum Information," the only mandatory course in an undergraduate certificate program. It has three sections — construction, measurements, and geometric intuition — and was iterated with think-aloud interviews of four students spanning roughly fifteen hours plus faculty feedback. Its illustrations use "a method resembling isometric projection" with color-coded Cartesian axes, supplemented by computer-generated QuVis graphics students used to verify predictions.

## Design Implications

### Context
#### Requirements
- Administered after traditional lecture-based instruction on the requisite concepts
- Only prerequisites are Calculus I and II
#### Constraints
- Mixed states are outside the scope of the targeted introductory level

### Target Learners
- undergraduate students from all science and engineering majors

### Learning Goals
- constructing and depicting single-qubit states on the Bloch sphere
- identifying measurement outcomes and calculating probabilities
- developing geometric intuition about sets of states

### Claims
- [Bloch Tutorial Improves Set Of States Distribution](../claims/bloch-tutorial-improves-set-of-states-distribution.md) [+M]
- [Bloch Tutorial Polar Angle Probability](../claims/bloch-tutorial-polar-angle-probability.md) [+M]
- [Bloch Tutorial Certain Outcome Bases](../claims/bloch-tutorial-certain-outcome-bases.md) [+M]
- [Bloch Tutorial Equivalent States Least Improvement](../claims/bloch-tutorial-equivalent-states-least-improvement.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lecture background** (Prepare): no wiki element named. Arrives having already received traditional lecture-based instruction on the requisite concepts.
2. **Construction** (Depict): [Creating Visual Representations](../elements/creating-visual-representations.md). Constructs and depicts single-qubit states on the Bloch sphere using the tutorial's isometric-projection illustrations.
3. **Measurements** (Calculate): no wiki element named. Identifies measurement outcomes and calculates probabilities for qubit states.
4. **Geometric intuition** (Intuit): no wiki element named. Develops geometric intuition about sets of states on the sphere.
5. **QuVis verification** (Verify): [Simulation](../elements/simulation.md). Uses computer-generated QuVis graphics to verify their predictions.

## Related Designs
- 

## Examples
-

## Key Sources
- Peter Hu, Yangqiuting Li, Roger S. K. Mong, and Chandralekha Singh. (2023). Student Understanding of the Bloch Sphere. https://doi.org/10.1088/1361-6404/ad2393
