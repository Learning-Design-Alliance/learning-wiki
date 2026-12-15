---
type: design
id: five-module-virtual-experiment-sequence
title: "Five-stage gated sequence for virtual simulation experiments: preview, equipment cognition, model simulation, assessment"
description: "A lesson-level sequence for virtual simulation experiments: students enter the system, complete an experimental preview of purpose and requirements, learn equipment cognition, run model simulation under different work..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: sihui-dong-2022
    resource: "https://doi.org/10.1038/s41598-022-14968-3"
    title: "Sihui Dong, Fei Yu & Kang Wang. (2022). A virtual simulation experiment platform of subway emergency ventilation system and study on its teaching effect. Scientific Reports 12:10787. https://doi.org/10.1038/s41598-022-14968-3"
    author: "Sihui Dong, Fei Yu & Kang Wang"
---

# Five-stage gated sequence for virtual simulation experiments: preview, equipment cognition, model simulation, assessment

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A lesson-level sequence for virtual simulation experiments: students enter the system, complete an experimental preview of purpose and requirements, learn equipment cognition, run model simulation under different working conditions, and finish with an experimental examination. Progression is gated, since "After completing one module, you can enter the next module." The article's platform implements this as a functional interface of four modules completed in a fixed order before the assessment.

## Design Implications

### Context
#### Requirements
- Students must complete the experiment preview first, then the equipment cognition, then enter the model simulation, and finally conduct the experimental assessment
#### Constraints
- The system selects one scene by default for different working conditions, though students can choose other scenes for the experiment

### Target Learners
- first-year safety engineering undergraduates

### Learning Goals
- mastering ventilation system control under subway emergency working conditions

### Claims
- [Virtual Simulation Platform Higher Post Test Scores](../claims/virtual-simulation-platform-higher-post-test-scores.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Experimental preview** (Orient): [Advance Organizers](../elements/advance-organizers.md). Complete a preview of the experiment's purpose and requirements before entering the system's modules.
2. **Equipment cognition** (Familiarize): no wiki element named. Learn the equipment before running the simulation.
3. **Model simulation** (Practice): [Simulation](../elements/simulation.md). Run the model simulation under different working conditions, choosing scenes for the experiment.
4. **Experimental assessment** (Assess): [Summative Assessment](../elements/summative-assessment.md). Finish the sequence with an experimental examination after the earlier modules.

## Related Designs
- 

## Examples
-

## Key Sources
- Sihui Dong, Fei Yu & Kang Wang. (2022). A virtual simulation experiment platform of subway emergency ventilation system and study on its teaching effect. Scientific Reports 12:10787. https://doi.org/10.1038/s41598-022-14968-3
