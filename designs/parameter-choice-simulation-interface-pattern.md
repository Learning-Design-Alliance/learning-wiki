---
type: design
id: parameter-choice-simulation-interface-pattern
title: Parameter-choice interface pattern for classroom simulation exercises
description: "The simulation exposes a small set of learner-chosen parameters through a friendly interface: the sample (each representing a different decay constant), the initial number of nuclides (small, medium, or large), the ti..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: ihab-f-riad-2005
    resource: "https://arxiv.org/abs/physics/0512274"
    title: "Ihab F. Riad, Mohammed El Shazali Sir Elkatim. (2005). A radioactive decay simulation (for Education). arXiv. https://arxiv.org/abs/physics/0512274"
    author: Ihab F. Riad, Mohammed El Shazali Sir Elkatim
---

# Parameter-choice interface pattern for classroom simulation exercises

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The simulation exposes a small set of learner-chosen parameters through a friendly interface: the sample (each representing a different decay constant), the initial number of nuclides (small, medium, or large), the time step, and the number of trials up to a thousand. Each trial's result is recorded to a .txt file of the user's choice, so learners can run repeated trials and analyse the exported data themselves.

## Design Implications

### Context
#### Requirements
- an interface module (Labview) over the simulation script so learners can make choices and start runs
#### Constraints
- The initial-nuclide choices were made for the limited computational power of the system used

### Target Learners
- school and undergraduate physics students

### Learning Goals
- designing and running repeated statistical trials
- estimating physical constants from simulated data

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set parameters** (choice): [Learner Choice](../elements/learner-choice.md). Learners choose the sample, initial number of nuclides, time step, and number of trials.
2. **Run simulation** (run): [Simulation](../elements/simulation.md). Learners start runs of the decay simulation through the interface module.
3. **Export results** (recording): no wiki element named. Each trial's result is written to a .txt file of the user's choice.
4. **Repeat trials** (iteration): [Experimentation](../elements/experimentation.md). Learners design and run repeated statistical trials.
5. **Analyse data** (analysis): [Data Analysis](../elements/data-analysis.md). Learners analyse the exported data themselves to estimate physical constants.

## Related Designs
- 

## Examples
-

## Key Sources
- Ihab F. Riad, Mohammed El Shazali Sir Elkatim. (2005). A radioactive decay simulation (for Education). arXiv. https://arxiv.org/abs/physics/0512274
