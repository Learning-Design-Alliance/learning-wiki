---
type: design
id: thermal-inversion-home-experiment
title: Home thermal-inversion simulator for teaching damped harmonic motion
description: A low-cost home experiment in which a transparent container with temperature-controlled bottom and top ends simulates an isobaric troposphere; smoke introduced through an inlet oscillates under temperature inversion a...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: o-i-gonzález-peña-2020
    resource: "https://arxiv.org/abs/2012.06082"
    title: "O. I. González-Peña, G. Morán-Soto, R. Rodríguez-Masegosa, and B. M. Rodríguez-Lara. (2020). Effects of a thermal inversion experiment on STEM students learning and application of damped harmonic motion. https://arxiv.org/abs/2012.06082"
    author: O. I. González-Peña, G. Morán-Soto, R. Rodríguez-Masegosa, and B. M. Rodríguez-Lara
---

# Home thermal-inversion simulator for teaching damped harmonic motion

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A low-cost home experiment in which a transparent container with temperature-controlled bottom and top ends simulates an isobaric troposphere; smoke introduced through an inlet oscillates under temperature inversion and is modeled as a damped harmonic oscillator. The article states the setup 'builds upon the idea that a transparent container whose ends are covered by a good thermal conductor may serve as a simulation of an isobaric troposphere'. Students collect data, fit damping frequency and smoke density, and compare with a numerical simulation. Equipment includes temperature probes, a smoke source, a heat source, and video tracking software.

## Design Implications

### Context
#### Requirements
- A transparent container with thermally conductive ends, temperature sensors, a smoke inlet, a heat source, and video capture to track smoke dynamics
#### Constraints
- The container is not hermetically sealed so pressure is assumed constant and equal to atmospheric; the model assumes constant air viscosity and negligible gas density change over the experiment timescale

### Target Learners
- first-year undergraduate STEM students in introductory physics

### Learning Goals
- understanding damped harmonic motion
- applying physics to environmental phenomena such as temperature inversion and air pollution

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulate the inversion** (simulate): [Simulation](../elements/simulation.md). Run the temperature-controlled container as an isobaric troposphere and introduce smoke that oscillates under the inversion.
2. **Track the smoke** (collect data): [Experimentation](../elements/experimentation.md). Record the smoke dynamics with video tracking software and temperature probes.
3. **Fit the oscillator model** (analyze): [Data Analysis](../elements/data-analysis.md). Fit damping frequency and smoke density to model the motion as a damped harmonic oscillator.
4. **Compare with the numerical model** (compare): no wiki element named. Check the experimental fits against a numerical simulation of the system.

## Related Designs
- 

## Examples
-

## Key Sources
- O. I. González-Peña, G. Morán-Soto, R. Rodríguez-Masegosa, and B. M. Rodríguez-Lara. (2020). Effects of a thermal inversion experiment on STEM students learning and application of damped harmonic motion. https://arxiv.org/abs/2012.06082
