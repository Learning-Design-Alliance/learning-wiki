---
type: design
id: burette-unsteady-bernoulli-lab-kit
title: Burette-based unsteady Bernoulli lab kit for remote learners
description: A lab kit built around a 50 mL EISCO CH0233B acrylic burette with 0.1 mL graduations and PTFE stopcock ($19.75) mounted with a mini jeweler clamp ($5.99), using a free smartphone bubble-level app and stopwatch.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: traum-2022
    resource: "https://www.jofee.org"
    title: "Traum, M. J., & Mendoza Zambrano, L. E. (2022). A Fluids Experiment for Remote Learners to Test the Unsteady Bernoulli Equation Using a Burette. https://www.jofee.org"
    author: "Traum, M. J., & Mendoza Zambrano, L. E"
---

# Burette-based unsteady Bernoulli lab kit for remote learners

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A lab kit built around a 50 mL EISCO CH0233B acrylic burette with 0.1 mL graduations and PTFE stopcock ($19.75) mounted with a mini jeweler clamp ($5.99), using a free smartphone bubble-level app and stopwatch. Learners fill the burette, measure static column height, and time full draining; repeating the drain at least 12 times enables statistical uncertainty analysis. The kit costs less than $30 in materials, can be mailed home, and is intended as an additional course fee.

## Design Implications

### Context
#### Requirements
- vertical mounting verified within ±0.1° of 0°; caliper measurement of burette and stopcock diameters; 12 repeated drain runs for statistical uncertainty analysis
#### Constraints
- resolving the unsteady component requires stopcock diameter measurement accuracy better than 0.001 mm, which the authors state is future work

### Target Learners
- undergraduate engineering students
- high school physics students

### Learning Goals
- testing the unsteady Bernoulli equation
- experimental uncertainty analysis

### Claims
- Burette Drain Experiment 24 2S Slope Discontinuity [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Mount and level the burette** (prepare): no wiki element named. Mount the burette vertically and check alignment with a smartphone bubble-level app.
2. **Measure the geometry** (measure): no wiki element named. Measure the burette and stopcock diameters with calipers.
3. **Run a drain trial** (experiment): [Experimentation](../elements/experimentation.md). Fill the burette, measure the static column height, and time the full drain to test the unsteady Bernoulli equation.
4. **Repeat the drain** (repeat): no wiki element named. Repeat the full drain at least 12 times to collect repeated runs.
5. **Analyze uncertainty** (analyze): [Data Analysis](../elements/data-analysis.md). Run a statistical uncertainty analysis across the repeated drain runs.

## Related Designs
- 

## Examples
-

## Key Sources
- Traum, M. J., & Mendoza Zambrano, L. E. (2022). A Fluids Experiment for Remote Learners to Test the Unsteady Bernoulli Equation Using a Burette. https://www.jofee.org
