---
type: design
id: galileos-speedometer-inclined-plane-device
title: "Galileo's speedometer: an inclined plane with horizontal extension for measuring instantaneous speed"
description: "An inclined plane with a horizontal extension, copied from Galileo's folio 163v (circa 1602): a sphere accelerates down the incline ab and then moves uniformly on the horizontal sector bc."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: aguiar-2022
    resource: "https://arxiv.org/abs/2206.09078v1"
    title: "Aguiar, C. E., Barroso, M. F., Dias, P. M. C., and Francisquini, M. F. B. (2022). Galileo's speedometer: an approach to the concept of instantaneous velocity. arXiv:2206.09078. https://arxiv.org/abs/2206.09078v1"
    author: Aguiar, C. E., Barroso, M. F., Dias, P. M. C., and Francisquini, M. F. B
---

# Galileo's speedometer: an inclined plane with horizontal extension for measuring instantaneous speed

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An inclined plane with a horizontal extension, copied from Galileo's folio 163v (circa 1602): a sphere accelerates down the incline ab and then moves uniformly on the horizontal sector bc. Measuring the time T to cross distance D on the horizontal gives the instantaneous speed at the ramp's end as D/T, which is why the authors "dubbed the device of ﬁgure 2 'Galileo's speedometer'".

## Design Implications

### Context
#### Requirements
- A smooth transition between the inclined and horizontal tracks: the authors bent a straight rail into a small curved path to avoid the sphere bouncing at the junction.
- A timing method, such as video analysis with Tracker, photogates, or bells hung over the sphere's path.
#### Constraints
- It measures the instantaneous speed at the end point of the incline, obtained from distance D and time T on the horizontal track.

### Target Learners
- introductory physics students
- high-school students

### Learning Goals
- assign an operational meaning to instantaneous speed
- obtain the laws of fall from measurements

### Claims
- Speedometer Instantaneous Speed Linear In Time [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Roll down the incline** (accelerate): no wiki element named. Release the sphere so it accelerates down the incline ab.
2. **Coast on the horizontal** (uniform motion): no wiki element named. Let it pass the curved junction and move uniformly along the horizontal sector bc.
3. **Time the crossing** (measure): no wiki element named. Measure the time T it takes to cross distance D, using Tracker, photogates, or bells.
4. **Compute the speed** (compute): [Data Analysis](../elements/data-analysis.md). Divide D by T to get the instantaneous speed at the ramp's end.

## Related Designs
- 

## Examples
-

## Key Sources
- Aguiar, C. E., Barroso, M. F., Dias, P. M. C., and Francisquini, M. F. B. (2022). Galileo's speedometer: an approach to the concept of instantaneous velocity. arXiv:2206.09078. https://arxiv.org/abs/2206.09078v1
