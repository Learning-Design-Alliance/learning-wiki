---
type: design
id: scorm-moodle-digital-image-processing-curriculum
title: SCORM-compatible digital image processing e-learning curriculum delivered in Moodle
description: The curriculum is a SCORM-compatible content package delivered through Moodle, chosen because it is open-source and free, with logging capability the author found suitable to map learning habits.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-02
sources:
  - id: sándor-király-2016
    resource: "https://portal.issn.org/resource/ISSN/2065-1430"
    title: "Sándor Király. (2016). How to Implement an E-learning Curriculum to Streamline Teaching Digital Image Processing. Acta Didactica Napocensia, Volume 9, Number 2. https://portal.issn.org/resource/ISSN/2065-1430"
    author: Sándor Király
---

# SCORM-compatible digital image processing e-learning curriculum delivered in Moodle

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The curriculum is a SCORM-compatible content package delivered through Moodle, chosen because it is open-source and free, with logging capability the author found suitable to map learning habits. It is built on six pillars: "e-learning, the didactic template, the text of the material, the images and the animations, the demonstration programs and the evaluation system", is reachable anytime by any internet-capable device, and is customizable, interactive and multi-media. It covers topics from the human visual model through digitizing, transforms, convolution, morphology, segmentation and image formats.

## Design Implications

### Context
#### Requirements
- An LMS with logging capability suitable to map the learning habits of students, as the article found in Moodle
#### Constraints
- The course is optional, so the design also targets keeping the dropout rate at a very low level

### Target Learners
- daytime and correspondence university students of digital image processing with a wide range of age, interest, previous studies and motivation

### Learning Goals
- understanding and applying digital image processing algorithms and their theoretical background using GIMP, ImageJ and MATLAB

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Course access** (deliver): [Learning Management Systems](../elements/learning-management-systems.md). Reach the SCORM package through Moodle from any internet-capable device.
2. **Study the material** (present): no wiki element named. Move through topics from the human visual model to image formats in the text, images and animations.
3. **Watch demonstrations** (demonstrate): [Demonstration](../elements/demonstration.md). Observe the demonstration programs for the image processing topics.
4. **Evaluation system** (assess): [Assess performance](../elements/assess-performance.md). Go through the evaluation system of the package.

## Related Designs
- 

## Examples
-

## Key Sources
- Sándor Király. (2016). How to Implement an E-learning Curriculum to Streamline Teaching Digital Image Processing. Acta Didactica Napocensia, Volume 9, Number 2. https://portal.issn.org/resource/ISSN/2065-1430
