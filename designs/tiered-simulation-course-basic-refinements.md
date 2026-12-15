---
type: design
id: tiered-simulation-course-basic-refinements
title: Tiered simulation course with a basic block and two refinements so students at different levels can stop after different achievements
description: "The course is structured into a basic block (setting up and visualizing the simulation) and two further refinements aimed at more advanced students: quantitative extraction of the perihelion motion, and error/uncertai..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: c-körber-2018
    resource: "https://arxiv.org/abs/1803.01678"
    title: "C. Körber, I. Hammer, J.-L. Wynen, J. Heuer, C. Müller and C. Hanhart. (2018). A primer to numerical simulations: The perihelion motion of Mercury. arXiv. https://arxiv.org/abs/1803.01678"
    author: C. Körber, I. Hammer, J.-L. Wynen, J. Heuer, C. Müller and C. Hanhart
---

# Tiered simulation course with a basic block and two refinements so students at different levels can stop after different achievements

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course is structured into a basic block (setting up and visualizing the simulation) and two further refinements aimed at more advanced students: quantitative extraction of the perihelion motion, and error/uncertainty analysis. The article states "The course is structured such that students at diﬀerent levels can stop after diﬀerent achievements", with canonical stopping points so less ambitious students can stop after the basic course.

## Design Implications

### Context
#### Requirements
- Instructions and templates can be cut down or left out depending on available time and the numerical/computational versatility of the students.
#### Constraints
- The article notes that for most students a detailed study of the uncertainties of the numerical simulations might be too technical.

### Target Learners
- high school students from 10th to 13th grade

### Learning Goals
- understand the role of differential equations in theoretical physics
- implement Newtonian dynamics numerically
- test and optimize computer codes
- visualize numerical results

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Basic block** (set up): [Simulation](../elements/simulation.md). Students set up and visualize the simulation, completing the basic course.
2. **Perihelion refinement** (extend): [Data Analysis](../elements/data-analysis.md). More advanced students quantitatively extract the perihelion motion from the simulation.
3. **Uncertainty refinement** (analyze): [Data Analysis](../elements/data-analysis.md). The most advanced students study the errors and uncertainties of the numerical simulations.

## Related Designs
- 

## Examples
-

## Key Sources
- C. Körber, I. Hammer, J.-L. Wynen, J. Heuer, C. Müller and C. Hanhart. (2018). A primer to numerical simulations: The perihelion motion of Mercury. arXiv. https://arxiv.org/abs/1803.01678
