---
type: design
id: expert-video-quiz-simulator-sequence
title: Expert-video-then-quiz-then-simulator sequence providing real-lab context for each virtual experiment
description: "Each experiment module opens with \"a short video showing an expert instructor running the real experiment in the lab, which provides context for the simulator\", followed by \"a short quiz\" testing comprehension."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: peter-a-bennett-2025
    resource: "https://asuonline.wistia.com/medias/dxmzjxu13t"
    title: "Peter A. Bennett. (2025). Online “Advanced Labs” in Physics. https://asuonline.wistia.com/medias/dxmzjxu13t"
    author: Peter A. Bennett
---

# Expert-video-then-quiz-then-simulator sequence providing real-lab context for each virtual experiment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each experiment module opens with "a short video showing an expert instructor running the real experiment in the lab, which provides context for the simulator", followed by "a short quiz" testing comprehension. The video includes narration, close-ups and still images illustrating scale, layout and assembly, laser safety cautions, beam exploration with an index card, and alignment tips. Students then measure critical dimensions with uncertainties from images with an embedded ruler using ImageJ before running the simulator.

## Design Implications

### Context
#### Requirements
- an expert-recorded video of the real experiment
- a comprehension quiz
- ImageJ software for image-based measurement
#### Constraints
- 

### Target Learners
- upper-division undergraduate physics students in online lab courses

### Learning Goals
- contextual understanding of real apparatus
- laser safety
- measurement with uncertainties

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch the expert lab video** (contextualize): [Demonstration](../elements/demonstration.md). Watch an expert instructor run the real experiment in the lab to provide context for the simulator.
2. **Take the comprehension quiz** (check): [Assess performance](../elements/assess-performance.md). Answer a short quiz testing comprehension of the video.
3. **Measure dimensions with ImageJ** (measure): [Data Analysis](../elements/data-analysis.md). Measure critical dimensions with uncertainties from images with an embedded ruler using ImageJ.
4. **Run the simulator** (simulate): [Simulation](../elements/simulation.md). Run the virtual experiment in the simulator, grounded in the real-lab context.

## Related Designs
- 

## Examples
-

## Key Sources
- Peter A. Bennett. (2025). Online “Advanced Labs” in Physics. https://asuonline.wistia.com/medias/dxmzjxu13t
