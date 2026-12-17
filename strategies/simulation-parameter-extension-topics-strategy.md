---
type: strategy
id: simulation-parameter-extension-topics-strategy
title: Extend the simulation to advanced topics by defining material parameters across the domain
description: Because the permittivity, permeability, and conductivity are definable at every point in the simulation domain, changing those parameters would allow the simulation to demonstrate waveguides, reflection due to changes...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-17
sources:
  - id: leon-n-maurer-2012
    resource: "https://arxiv.org/abs/1208.1027"
    title: "Leon N. Maurer. (2012). Simulating Interference and Diffraction in Instructional Laboratories. https://arxiv.org/abs/1208.1027"
    author: Leon N. Maurer
---

# Extend the simulation to advanced topics by defining material parameters across the domain

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
Because the permittivity, permeability, and conductivity are definable at every point in the simulation domain, changing those parameters would allow the simulation to demonstrate waveguides, reflection due to changes in dielectric constants, and modified two-slit experiments with different indices of refraction in the upper and lower halves of the domain, illustrating conceptual topics like the difference between physical and optical path length. This requires minimal modification of the existing program.

## Design Implications

### Context
#### Requirements
- The simulation must expose permittivity, permeability, and conductivity as per-point definable parameters
#### Constraints
- This extension is proposed in the conclusion, not demonstrated in the reported laboratory

### Target Learners
- undergraduate physics students

### Target Learning Goals
- waveguide behavior
- reflection at dielectric boundaries
- physical versus optical path length

## Related Patterns
- [Use-Modify-Create Progression](../patterns/use-modify-create-progression.md): carries out Modify

## Related Strategies

- [Progression of four simulations — narrow single slit, double slits, triple slits, wide single slit — as the heart of an interference and diffraction laboratory](four-simulation-progression-interference-lab.md)

## Examples
-

## Key Sources
- Leon N. Maurer. (2012). Simulating Interference and Diffraction in Instructional Laboratories. https://arxiv.org/abs/1208.1027
