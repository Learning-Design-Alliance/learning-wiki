---
type: design
id: labradar-airsoft-drag-measurement-apparatus
title: LabRadar Doppler radar with Airsoft launcher apparatus for student drag-coefficient measurements
description: An affordable (~$600 US) Doppler radar device (LabRadar) paired with a spring-propelled plastic Airsoft launcher, a Kestrel 4500 weather meter, an electronic balance, and a dial caliper, used to measure drag coefficie...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: elya-courtney-2016
    resource: "https://doi.org/10.1119/1.5064562"
    title: "Elya Courtney, Collin Morris, and Michael Courtney. (2016). Accurate Radar Measurements of Drag Coefficients in Free Flight. The Physics Teacher. https://doi.org/10.1119/1.5064562"
    author: Elya Courtney, Collin Morris, and Michael Courtney
---

# LabRadar Doppler radar with Airsoft launcher apparatus for student drag-coefficient measurements

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An affordable (~$600 US) Doppler radar device (LabRadar) paired with a spring-propelled plastic Airsoft launcher, a Kestrel 4500 weather meter, an electronic balance, and a dial caliper, used to measure drag coefficients of free-flying plastic spheres. The device triggers on Doppler detection and displays velocity at 3.05 m intervals from 0 to 15.24 m, and raw data files of "Doppler velocity vs. distance and time" can be downloaded per shot via USB for spreadsheet computation of Cd per shot.

## Design Implications

### Context
#### Requirements
- A room of at least 12.2 m is needed because the sphere does not enter the radar beam until 3.05–6.10 m downrange, so near and far velocities can be measured over enough of a span to compute drag coefficients
#### Constraints
- An outdoor setting reduces radar reflections but an indoor setting better eliminates wind effects
- Firearms are poorly suited for classroom use due to safety considerations, motivating Airsoft projectiles

### Target Learners
- undergraduate physics students in introductory courses

### Learning Goals
- measuring drag coefficients
- connecting projectile-motion theory with experiment including air resistance

### Claims
- Labradar 200Mg Sphere Cd 0 396 [+M]
- Labradar 112Mg Sphere Cd 0 369 [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Launch the sphere** (generate data): [Experimentation](../elements/experimentation.md). Fire a plastic sphere downrange with the spring-propelled Airsoft launcher so it flies freely through the radar beam.
2. **Capture velocities** (record measurements): no wiki element named. Let the LabRadar trigger on Doppler detection and record the sphere's velocity at fixed distance intervals downrange.
3. **Download raw files** (export data): no wiki element named. Retrieve the per-shot velocity-vs-distance-and-time file from the radar over USB.
4. **Compute drag coefficient** (analyze results): [Data Analysis](../elements/data-analysis.md). Use a spreadsheet to compute Cd for each shot from the near and far velocities.

## Related Designs
- 

## Examples
-

## Key Sources
- Elya Courtney, Collin Morris, and Michael Courtney. (2016). Accurate Radar Measurements of Drag Coefficients in Free Flight. The Physics Teacher. https://doi.org/10.1119/1.5064562
