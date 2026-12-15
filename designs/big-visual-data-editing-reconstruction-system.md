---
type: design
id: big-visual-data-editing-reconstruction-system
title: Interactive big visual data editing system for image retrieval and 3D reconstruction
description: The Phase 3 system operates on big visual data, supporting online picture sharing and virtual 3D world navigation built from large unordered collections of online images of landmarks and cities.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: jianjun-yang-2015
    resource: "https://arxiv.org/abs/1505.00438"
    title: "Jianjun Yang, Ju Shen. (2015). Leading Undergraduate Students to Big Data Generation. arXiv preprint. https://arxiv.org/abs/1505.00438"
    author: Jianjun Yang, Ju Shen
---

# Interactive big visual data editing system for image retrieval and 3D reconstruction

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The Phase 3 system operates on big visual data, supporting online picture sharing and virtual 3D world navigation built from large unordered collections of online images of landmarks and cities. Students used image feature descriptors such as SIFT or SURF to identify similar images for clustering, then estimated scene geometry from feature correspondences across multiple views. The system "can provide virtual environment and immersive experience that allows users to walk freely in a re-constructed virtual world".

## Design Implications

### Context
#### Requirements
- Image matching APIs and 3D transformation tools
- Feature correspondences detected across multiple views
- Experience from the first two phases
#### Constraints
- Requires students to explore core techniques and develop novel solutions, not only use available software tools

### Target Learners
- undergraduate students in an Interactive Media course

### Learning Goals
- visual data clustering and reconstruction
- manipulating and altering large visual data

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Explore core techniques** (explore): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Explore core techniques and develop novel solutions instead of only using available software tools.
2. **Cluster similar images** (analyze): [Data Analysis](../elements/data-analysis.md). Apply image feature descriptors such as SIFT or SURF to identify similar images for clustering.
3. **Reconstruct scene geometry** (reconstruct): [Data Analysis](../elements/data-analysis.md). Estimate scene geometry from feature correspondences detected across multiple views.
4. **Walk the virtual world** (experience): [Simulation](../elements/simulation.md). Walk freely through the re-constructed virtual world in an immersive environment.

## Related Designs
- 

## Examples
-

## Key Sources
- Jianjun Yang, Ju Shen. (2015). Leading Undergraduate Students to Big Data Generation. arXiv preprint. https://arxiv.org/abs/1505.00438
