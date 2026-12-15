---
type: design
id: digital-camera-parallax-classroom-activity
title: Digital-camera parallax classroom activity
description: "An activity in which a digital camera is placed at two locations A and B, representing two positions of Earth half a year apart, and two photos of a model star are used to measure the star's pixel shift p; combined wi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: markus-pössel-2017
    resource: "https://arxiv.org/abs/1706.06555v1"
    title: "Markus Pössel. (2017). Simple classroom experiments for Astronomical Parallax. https://arxiv.org/abs/1706.06555v1"
    author: Markus Pössel
---

# Digital-camera parallax classroom activity

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An activity in which a digital camera is placed at two locations A and B, representing two positions of Earth half a year apart, and two photos of a model star are used to measure the star's pixel shift p; combined with a calibration factor and the shift distance b, the distance d follows from the imaging relation d = (λf)·b/p. The article notes this is "Closer to real astronomical parallax measurements both in concept and in practice" than the theodolite activity, and that it "requires no more than the ability to read oﬀ image pixels" in a program such as Gimp.

## Design Implications

### Context
#### Requirements
- A digital camera, a calibration procedure using an object of known length at a known distance to determine (λf), a distant reference object for aligning the two images, and image-processing software to read pixel coordinates
#### Constraints
- The pinhole-camera approximation should be tested for the specific camera–lens combination before the activity; the target should be placed in the approximate viewing direction of the cameras, not off to the side

### Target Learners
- students grade 10 and older

### Learning Goals
- understanding how astronomical parallax measurements work, including image alignment against distant reference objects and calibration

### Claims
- Camera Parallax Activity 3 Percent Accuracy [+M]
- Pinhole Model Calibration Accuracy [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Calibrate** (calibrate): no wiki element named. Determine the imaging factor (λf) using an object of known length at a known distance.
2. **Set up the model** (model): [Concrete Modeling](../elements/concrete-modeling.md). Place the camera at two spots standing for Earth's positions half a year apart, aimed at a model star.
3. **Photograph the star** (capture): no wiki element named. Take two photos of the model star, one from each camera position.
4. **Align the images** (align): no wiki element named. Align the two photos against a distant reference object before comparing them.
5. **Measure the shift** (measure): [Data Analysis](../elements/data-analysis.md). Read the star's pixel shift p off the photos in image-processing software.
6. **Compute the distance** (compute): [Data Analysis](../elements/data-analysis.md). Combine the pixel shift with the calibration factor and baseline b to get the star's distance.

## Related Designs
- 

## Examples
-

## Key Sources
- Markus Pössel. (2017). Simple classroom experiments for Astronomical Parallax. https://arxiv.org/abs/1706.06555v1
