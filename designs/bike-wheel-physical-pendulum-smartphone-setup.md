---
type: design
id: bike-wheel-physical-pendulum-smartphone-setup
title: Physical pendulum apparatus with smartphone sensors and Tracker video analysis
description: The experiment uses a rigid body — a bicycle wheel with its hub fixed on a horizontal axis — rotating in a vertical plane, with a smartphone affixed to the outer edge of the tire.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: m-monteiro-2020
    resource: "http://play.google.com"
    title: "M Monteiro, C Cabeza, C Stari and A C Marti. (2020). Smartphone sensors and video analysis: two allies in the Physics laboratory battle field. http://play.google.com"
    author: M Monteiro, C Cabeza, C Stari and A C Marti
---

# Physical pendulum apparatus with smartphone sensors and Tracker video analysis

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The experiment uses a rigid body — a bicycle wheel with its hub fixed on a horizontal axis — rotating in a vertical plane, with a smartphone affixed to the outer edge of the tire. An Android LG G2 D805 with a 3-axis accelerometer (0.001 m/s2 precision) and 3-axis gyroscope (0.001 rad/s precision) recorded readings via the Androsensor app, and a digital camera recording was examined with the free, open Tracker video analysis software.

## Design Implications

### Context
#### Requirements
- An appropriate app (Androsensor) to communicate with the sensors and record readings
- Setup of the experiment duration and sampling period
- Technical information about the exact location of the sensors within the smartphone
#### Constraints
- Only the radial and tangential acceleration components and the angular velocity in the perpendicular plane are relevant in this experiment

### Target Learners
- high school students
- undergraduate physics students

### Learning Goals
- analysing the dynamics of a compound pendulum
- comparing measurement techniques for angle, angular velocity and angular acceleration

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set up the experiment** (prepare): no wiki element named. Affix the smartphone to the tire and set the experiment duration and sampling period.
2. **Record sensor data** (capture): [Experimentation](../elements/experimentation.md). Record accelerometer and gyroscope readings via the Androsensor app as the wheel rotates in a vertical plane.
3. **Analyse the recording** (analyse): [Data Analysis](../elements/data-analysis.md). Examine the camera recording with Tracker to analyse the dynamics of the compound pendulum.
4. **Compare techniques** (compare): [Comparing Cases](../elements/comparing-cases.md). Compare measurement techniques for angle, angular velocity and angular acceleration.

## Related Designs
- 

## Examples
-

## Key Sources
- M Monteiro, C Cabeza, C Stari and A C Marti. (2020). Smartphone sensors and video analysis: two allies in the Physics laboratory battle field. http://play.google.com
