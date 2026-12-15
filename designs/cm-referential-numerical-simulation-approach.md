---
type: design
id: cm-referential-numerical-simulation-approach
title: Teaching orbital motion through centre of mass, motion equations and reference-frame change with numerical simulation
description: "The article introduces a teaching framework built on three concepts: \"CM of a system, trajectory of bodies in the CM referential, and absolute trajectory of the same bodies\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: guerra-a-g-c-and-simeão-carvalho-p-2016
    resource: "https://arxiv.org/abs/1605.01339"
    title: "Guerra A G C and Simeão Carvalho P. (2016). Orbital motions of astronomical bodies and their Centre of Mass from different reference frames: a conceptual step between the Geocentric and Heliocentric models. arXiv preprint. https://arxiv.org/abs/1605.01339"
    author: Guerra A G C and Simeão Carvalho P
---

# Teaching orbital motion through centre of mass, motion equations and reference-frame change with numerical simulation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article introduces a teaching framework built on three concepts: "CM of a system, trajectory of bodies in the CM referential, and absolute trajectory of the same bodies". Bodies' motions are computed from Newton's second law with gravitational forces and solved numerically with the Euler method, then transformed between the CM frame and an inertial frame via simple translation equations. The approach is developed from work with students at the 11th Summer School of Physics of University of Porto for high secondary level students, using solar-system examples with real ephemerides.

## Design Implications

### Context
#### Requirements
- Introduces the centre of mass definition, Newton's second law and gravitational force equations before the referential discussion
#### Constraints
- No rotation is introduced in the frame transformation; the change of reference frame is a simple translation of the inertial reference frame

### Target Learners
- high secondary level students

### Learning Goals
- understanding centre of mass of a system
- understanding trajectories in different reference frames
- understanding the Geocentric versus Heliocentric models

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Foundations** (prerequisites): no wiki element named. Introduce the centre of mass definition, Newton's second law and gravitational force equations before the referential discussion.
2. **CM-referential trajectories** (simulate motion): [Simulation](../elements/simulation.md). Compute bodies' motions from Newton's second law with gravitational forces, solved numerically with the Euler method, on solar-system examples with real ephemerides.
3. **Absolute trajectories** (change frame): no wiki element named. Transform the trajectories between the CM frame and an inertial frame via simple translation equations to obtain the absolute trajectory of the same bodies.
4. **Geocentric vs Heliocentric** (compare models): no wiki element named. Understand trajectories in the different reference frames as the Geocentric versus Heliocentric models.

## Related Designs
- 

## Examples
-

## Key Sources
- Guerra A G C and Simeão Carvalho P. (2016). Orbital motions of astronomical bodies and their Centre of Mass from different reference frames: a conceptual step between the Geocentric and Heliocentric models. arXiv preprint. https://arxiv.org/abs/1605.01339
