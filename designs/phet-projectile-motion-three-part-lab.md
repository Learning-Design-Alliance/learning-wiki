---
type: design
id: phet-projectile-motion-three-part-lab
title: PhET projectile-motion lab analyzing three launch configurations and extracting g from graph slopes
description: "Experiment 5 uses the PhET projectile-motion simulator to analyze three projectile types: horizontal launch from height h, inclined launch from ground level, and inclined launch from height h."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: neel-haldolaarachchige-2020
    resource: "https://phet.colorado.edu"
    title: "Neel Haldolaarachchige, Kalani Hettiarachchilage. (2020). Lab Manual of Introductory Physics-I for Virtual Teaching. https://phet.colorado.edu"
    author: Neel Haldolaarachchige, Kalani Hettiarachchilage
---

# PhET projectile-motion lab analyzing three launch configurations and extracting g from graph slopes

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Experiment 5 uses the PhET projectile-motion simulator to analyze three projectile types: horizontal launch from height h, inclined launch from ground level, and inclined launch from height h. Students measure time of flight and range, calculate initial velocity and gravitational acceleration, and compare analytical with graphical results. The objective states "Gravitational acceleration is calculated by using part-c. Analytical results are compared with graphical results." Students also fit range versus angle with a parabola to find the angle for maximum range using -(b/2a).

## Design Implications

### Context
#### Requirements
- Web browser (Chrome or Firefox recommended) running the PhET projectile-motion simulation; excel for tables, graphs and trendline fitting
#### Constraints
- Fixed simulator parameters are prescribed, e.g. launcher 15.0 m above ground with 14.0 m/s initial velocity in part A, and angle increased in fixed steps across trials

### Target Learners
- introductory physics I students

### Learning Goals
- two-dimensional kinematics, decomposition of motion into horizontal and vertical axes, graphical determination of g and optimal launch angle

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulated launches** (simulate): [Simulation](../elements/simulation.md). Run the PhET projectile-motion simulator through three launch configurations: horizontal from height h, inclined from ground level, and inclined from height h.
2. **Measure flight data** (measure): [Experimentation](../elements/experimentation.md). Measure time of flight and range for each trial as the launch angle increases in fixed steps.
3. **Analytical calculation** (calculate): [Data Analysis](../elements/data-analysis.md). Calculate initial velocity and gravitational acceleration from the measured flight data.
4. **Parabolic fit** (fit): [Data Analysis](../elements/data-analysis.md). Fit range versus angle with a parabola to find the angle for maximum range using -(b/2a).
5. **Compare methods** (compare): no wiki element named. Compare the analytical results with the graphical results.

## Related Designs
- 

## Examples
-

## Key Sources
- Neel Haldolaarachchige, Kalani Hettiarachchilage. (2020). Lab Manual of Introductory Physics-I for Virtual Teaching. https://phet.colorado.edu
