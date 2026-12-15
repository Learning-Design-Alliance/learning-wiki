---
type: design
id: video-analysis-and-sensors-complementary-tools
title: Video analysis and smartphone sensors as complementary laboratory tools with distinct measurement strengths
description: The article proposes that video analysis and smartphone sensors are two complementary technologies for physics laboratories.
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

# Video analysis and smartphone sensors as complementary laboratory tools with distinct measurement strengths

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes that video analysis and smartphone sensors are two complementary technologies for physics laboratories. As a rule, "video analysis provides distances or angular variables, while sensors supplies velocity or acceleration (either linear or angular)". Used together in specific setups they can corroborate the coherence of different measures or obtain different physical quantities, and their comparison in class supports discussion of experimental and numerical pros and cons.

## Design Implications

### Context
#### Requirements
- An app is needed to communicate with the smartphone hardware sensors and record readings
- Video analysis requires a digital recording of the experiment and software such as Tracker
#### Constraints
- Physical quantities obtained with numerical schemes from video analysis are considerably noisier than those obtained with sensors
- Measures obtained with the linear acceleration sensor were found to be inaccurate near the point of stable equilibrium

### Target Learners
- high school students
- undergraduate physics laboratory students

### Learning Goals
- understanding physical phenomena through measurement
- understanding experimental and numerical aspects of measurement techniques

### Claims
- Video Analysis Double Differentiation Noisier Than Gyroscope [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Record the experiment** (capture): no wiki element named. Film the experiment digitally while an app communicates with the smartphone hardware sensors and logs readings.
2. **Extract quantities with each tool** (measure): no wiki element named. Derive distances or angular variables from the video in Tracker and velocity or acceleration from the sensors.
3. **Corroborate across tools** (cross-check): no wiki element named. Use both technologies together in a setup to check that their different measures cohere or to obtain different physical quantities.
4. **Compare techniques in class** (discuss): [Comparing Cases](../elements/comparing-cases.md). Compare the video-based and sensor-based measures side by side to discuss the experimental and numerical pros and cons of each.

## Related Designs
- 

## Examples
-

## Key Sources
- M Monteiro, C Cabeza, C Stari and A C Marti. (2020). Smartphone sensors and video analysis: two allies in the Physics laboratory battle field. http://play.google.com
