---
type: design
id: text-2d-images-plus-interactive-3d-links-tutorial
title: Web tutorial combining text, 2D images, and links to a manipulable 3D model for teaching spatial anatomy
description: The tutorial is a series of Web pages displaying text and 2D images of the middle and inner ear with links to versions of the 3D model; clicking a link displays the model for manipulation in the browser.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-13
sources:
  - id: nicholson-dt-2006
    resource: "https://doi.org/10.1111/j.1365-2929.2006.02611.x"
    title: "Nicholson DT, Chalk C, Funnell WRJ & Daniel SJ. (2006). A randomized controlled study of a computer-generated three-dimensional model for teaching ear anatomy. Medical Education, 40(11), 1081-1087. https://doi.org/10.1111/j.1365-2929.2006.02611.x"
    author: "Nicholson DT, Chalk C, Funnell WRJ & Daniel SJ"
---

# Web tutorial combining text, 2D images, and links to a manipulable 3D model for teaching spatial anatomy

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The tutorial is a series of Web pages displaying text and 2D images of the middle and inner ear with links to versions of the 3D model; clicking a link displays the model for manipulation in the browser. Viewing capabilities include "arbitrary rotation of the model and an in/out zoom feature", and hovering over a structure displays an identifying label. The same tutorial served both study groups, with the 3D links disabled for controls, isolating the model's contribution.

## Design Implications

### Context
#### Requirements
- All participants first completed a Phase 1 tutorial ensuring a priori knowledge of the names and appearances of the structures, with a passing quiz of seven out of eight correct
#### Constraints
- Participants were instructed not to return to the tutorial Web pages once they began the Phase 2 quiz

### Target Learners
- first-year medical students

### Learning Goals
- perception of 3D relationships among anatomical structures

### Claims
- 3D Ear Model Improves 3D Relationship Quiz Scores [+M]
- Ear Model Trial Groups Baseline Equivalent [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Phase 1 tutorial** (build baseline): no wiki element named. Work through Web pages of text and 2D images to learn the names and appearances of the ear structures.
2. **Qualifying quiz** (gate mastery): [Assess performance](../elements/assess-performance.md). Pass a quiz on the structures before continuing to the next phase.
3. **3D model exploration** (manipulate model): [Simulation](../elements/simulation.md). Click links to open the 3D ear model in the browser and rotate, zoom, and hover to identify structures.
4. **Phase 2 quiz** (assess transfer): [Assess performance](../elements/assess-performance.md). Answer the 3D-relationship quiz without returning to the tutorial Web pages.

## Related Designs
- 

## Examples
-

## Key Sources
- Nicholson DT, Chalk C, Funnell WRJ & Daniel SJ. (2006). A randomized controlled study of a computer-generated three-dimensional model for teaching ear anatomy. Medical Education, 40(11), 1081-1087. https://doi.org/10.1111/j.1365-2929.2006.02611.x
