---
type: design
id: magnet-spring-oscillator-tracker-video-apparatus
title: Low-cost magnet-spring nonlinear oscillator apparatus with Tracker video analysis
description: "A simple experimental device: a cylindrical weight (mass 213.7 g) hanging from a spring, carrying five small neodymium cylinder magnets on a ferromagnetic disk, above a second disk holding two bar magnets."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: suárez-2019
    resource: "https://rmf.smf.mx"
    title: "Suárez, A. & Tornaría, F. (2019). Using the Euler method in a spreadsheet to study a nonlinear oscillator. Revista Mexicana de Física E. https://rmf.smf.mx"
    author: "Suárez, A. & Tornaría, F"
---

# Low-cost magnet-spring nonlinear oscillator apparatus with Tracker video analysis

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A simple experimental device: a cylindrical weight (mass 213.7 g) hanging from a spring, carrying five small neodymium cylinder magnets on a ferromagnetic disk, above a second disk holding two bar magnets. Motion is recorded with a tripod-mounted video camera and analyzed with the Tracker software using its autotracker function on a three-circle marker, with a ruler as length reference and precautions against parallax, lens distortion and motion blur. The article presents it as an oscillator system "de fácil construcción" for basic physics courses.

## Design Implications

### Context
#### Requirements
- A video camera on a tripod and the Tracker software with the autotracker function
- A ruler in the same plane as the weight's trajectory, parallel to the camera objective, with adequate lighting and minimal exposure time
#### Constraints
- Acceleration determined by video analysis carries large uncertainty, preventing close comparison with simulated values

### Target Learners
- first-year university experimental physics students

### Learning Goals
- characterizing nonlinear oscillatory motion
- relating force models to measured motion

### Claims
- Euler Spreadsheet Model Matches Nonlinear Oscillator Position Data [+M]
- Magnetic Force Power Law Fit N 2 53 [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Build the oscillator** (construct): [Concrete Modeling](../elements/concrete-modeling.md). Build the low-cost magnet-spring oscillator that the article presents as easy to construct for basic physics courses.
2. **Record the motion** (capture): no wiki element named. Film the oscillating weight with a tripod-mounted video camera under adequate lighting and minimal exposure time.
3. **Track the video** (analyze): [Data Analysis](../elements/data-analysis.md). Extract the motion with Tracker's autotracker on a three-circle marker, using a ruler as length reference and precautions against parallax, lens distortion and motion blur.
4. **Relate models to data** (fit models): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Relate force models to the measured motion, fitting a magnetic force power law and checking an Euler spreadsheet model against the position data.

## Related Designs
- 

## Examples
-

## Key Sources
- Suárez, A. & Tornaría, F. (2019). Using the Euler method in a spreadsheet to study a nonlinear oscillator. Revista Mexicana de Física E. https://rmf.smf.mx
