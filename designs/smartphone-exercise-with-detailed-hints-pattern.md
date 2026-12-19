---
type: design
id: smartphone-exercise-with-detailed-hints-pattern
title: "Exercise format: authentic measurement task plus detailed hints guiding setup, modelling and data analysis"
description: Each experimental exercise pairs an open task text (e.g.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-13
sources:
  - id: a-kaps-2021
    resource: "https://doi.org/10.1088/1361-6552/abdee2"
    title: "A Kaps, T Splith and F Stallmach. (2021). Implementation of smartphone-based experimental exercises for physics courses at universities. Phys. Educ. 56 035004. https://doi.org/10.1088/1361-6552/abdee2"
    author: A Kaps, T Splith and F Stallmach
---

# Exercise format: authentic measurement task plus detailed hints guiding setup, modelling and data analysis

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Each experimental exercise pairs an open task text (e.g. "Calculatethemomentofinertiaofthesmartphone with the measured data") with a list of detailed hints covering the physical assumptions, experimental precautions, modelling approximations (e.g. the smartphone "may be considered as a homogeneous cuboid") and data-analysis preparation. The article reports that "Especially the detailed hints in each exercises helpedthestudentstosolvethesmartphone-based exercises". Topics are coordinated with the lecture content, and similar demonstration experiments are shown during lectures.

## Design Implications

### Context
#### Requirements
- Coordination of exercise topics with the lecture content
- Demonstration experiments in the lecture visualizing the physical content of the topic
- An additional tutorial for discussing experimental problems and limitations of the setup and measuring devices
#### Constraints
- Hints include device-specific limits, e.g. an initial rotation amplitude not larger than 270° to obey Hooke's law for shear stress, and adjusting wire length for oscillation periods between two and 20 s

### Target Learners
- undergraduate physics teacher trainees

### Learning Goals
- applying physical concepts (energy conservation, Hooke's law, damped oscillator) to authentic experimental problems
- estimating measurement uncertainties

### Claims
- [Survey Motivation Interest Positive Reports Criticized](../claims/survey-motivation-interest-positive-reports-criticized.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lecture demonstration** (orient): [Demonstration](../elements/demonstration.md). Sees demonstration experiments in the lecture that visualize the physical content of the exercise topic.
2. **Open authentic task** (pose problem): [Problem Scenario](../elements/problem-scenario.md). Receives an open task text asking for a physical quantity to be calculated from measured data.
3. **Detailed hints** (scaffold): [Provide guidance](../elements/provide-guidance.md). Works through hints covering physical assumptions, experimental precautions, modelling approximations and data-analysis preparation.
4. **Measurement** (experiment): [Experimentation](../elements/experimentation.md). Sets up the apparatus and takes measurements, applying physical concepts to the authentic experimental problem.
5. **Data analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Analyses the measured data to obtain the requested quantity and estimate measurement uncertainties.
6. **Tutorial debrief** (discuss): no wiki element named. Discusses experimental problems and limitations of the setup and measuring devices in an additional tutorial.

## Related Designs
- Smart Physics Lab Concept

## Examples
-

## Key Sources
- A Kaps, T Splith and F Stallmach. (2021). Implementation of smartphone-based experimental exercises for physics courses at universities. Phys. Educ. 56 035004. https://doi.org/10.1088/1361-6552/abdee2
