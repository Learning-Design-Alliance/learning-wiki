---
type: design
id: four-student-friedmann-cosmology-projects
title: Four student cosmology projects based on numerical Friedmann-equation calculations with EXCEL instructions and supplementary materials
description: The article describes four student projects that use numerical solutions of the Friedmann equations to compute ages and distance factors.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: jodi-l-christiansen-and-andrew-siver-2012
    resource: "https://arxiv.org/abs/1204.0039"
    title: "Jodi L. Christiansen and Andrew Siver. (2012). Computing Accurate Age and Distance Factors in Cosmology. https://arxiv.org/abs/1204.0039"
    author: Jodi L. Christiansen and Andrew Siver
---

# Four student cosmology projects based on numerical Friedmann-equation calculations with EXCEL instructions and supplementary materials

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes four student projects that use numerical solutions of the Friedmann equations to compute ages and distance factors. The authors write: "We use these numerical calculations in four student projects that help to build their understanding of high-redshift phenomena and cosmology." The projects are written in four parts, assume familiarity with Ryden's textbook presentation, include a Matter Only test case with an analytical solution for debugging, and are available online and as supplementary materials.

## Design Implications

### Context
#### Requirements
- Students are assumed familiar with the theory presentation in Ryden's textbook; advanced students complete the project in about six hours while less advanced students need instruction on creating and using parameters in EXCEL
#### Constraints
- The numerical solution is limited to unique single-valued functions when swapping axes, and the paper advises avoiding epochs prior to 10^-32 seconds when inflation and quantum gravity play an important role

### Target Learners
- undergraduate astronomy students taking classes such as ASTR-326

### Learning Goals
- understanding of high-redshift phenomena and cosmology
- computing ages and distances back to the time of the Big Bang as professional astronomers do

### Claims
- Numerical Friedmann Reproduces Wmap Age Horizon [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Textbook grounding** (prepares): no wiki element named. Arrives already familiar with the theory presentation in Ryden's textbook before starting the projects.
2. **EXCEL parameter instruction** (scaffolds): [Provide guidance](../elements/provide-guidance.md). Gives less advanced students instruction on creating and using parameters in EXCEL.
3. **Matter Only test case** (verifies): no wiki element named. Debugs the numerical solution by checking it against the analytical Matter Only solution.
4. **Four cosmology projects** (applies): [Application of Knowledge](../elements/application-of-knowledge.md). Computes ages and distance factors from numerical Friedmann solutions to build understanding of high-redshift phenomena.

## Related Designs
- 

## Examples
-

## Key Sources
- Jodi L. Christiansen and Andrew Siver. (2012). Computing Accurate Age and Distance Factors in Cosmology. https://arxiv.org/abs/1204.0039
