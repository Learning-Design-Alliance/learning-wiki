---
type: design
id: stokes-mueller-matrix-framework
title: Stokes–Mueller matrix framework for polarized light and optical elements
description: "The article presents the classical Stokes-vector formalism: four Stokes parameters S0–S3 built from electric-field amplitudes, the degree of polarization Π, and depolarization D=1−Π, with the action of optical devices..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-16
sources:
  - id: georgi-georgiev-and-thomas-slavkovsky-2009
    resource: "https://www.assumption.edu"
    title: "Georgi Georgiev and Thomas Slavkovsky. (2009). Computerized Stokes analysis of optically active polymer films. https://www.assumption.edu"
    author: Georgi Georgiev and Thomas Slavkovsky
---

# Stokes–Mueller matrix framework for polarized light and optical elements

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article presents the classical Stokes-vector formalism: four Stokes parameters S0–S3 built from electric-field amplitudes, the degree of polarization Π, and depolarization D=1−Π, with the action of optical devices described by real 4x4 Mueller matrices via Sfinal=M.Sinitial. It supplies the Mueller matrices for a rotating linear polarizer and a rotating retarder used in the lab, and notes the Stokes nondiagonalizable Mueller matrix can describe depolarization. Students use this framework to derive expected detector intensities and compare them with measurements.

## Design Implications

### Context
#### Requirements
- matrix multiplication, ideally supported by student-written computer programs
- knowledge of the orientation angles of polarizer, retarder, and sample
#### Constraints
- The refractive-index/polarizability relation used is stated to be valid only for isotropic distribution of molecules with mean polarizability

### Target Learners
- undergraduate science majors in general physics

### Learning Goals
- represent polarized light mathematically
- predict transmitted intensity through polarizing optical systems

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Stokes–Mueller framework** (present formalism): [Conceptual Overviews](../elements/conceptual-overviews.md). Presents the Stokes parameters, degree of polarization, and Mueller-matrix action of optical devices as the organizing framework.
2. **Device matrices** (provide tools): [Provide guidance](../elements/provide-guidance.md). Supplies the ready-made Mueller matrices for the rotating polarizer and retarder that the lab uses.
3. **Derive expected intensities** (predict outcomes): [Prediction](../elements/prediction.md). Students apply the framework, doing the matrix multiplication ideally with their own programs, to derive the detector intensities they expect.
4. **Compare with measurements** (check predictions): [Data Analysis](../elements/data-analysis.md). Students check their derived intensities against the measurements taken in the lab.

## Related Designs
- 

## Examples
-

## Key Sources
- Georgi Georgiev and Thomas Slavkovsky. (2009). Computerized Stokes analysis of optically active polymer films. https://www.assumption.edu
