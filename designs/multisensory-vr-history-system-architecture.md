---
type: design
id: multisensory-vr-history-system-architecture
title: Four-layer multisensory VR learning system architecture for history education
description: The article proposes a hierarchical architecture for a multisensory VR history learning system composed of four interrelated layers.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: shaxlo-xudaykulova-2026
    resource: "https://doi.org/10.70102/afts.2026.1835.001"
    title: "Shaxlo Xudaykulova, Ganisher Tagayev, Nozimakhon Yigitalieva, Murodjon Axmedov, Kamola Kudrat-Zoda, Ulug Tilloyev, Farrukh Saydullaev. (2026). PEDAGOGICAL IMPACT OF MULTI SENSORY VIRTUAL REALITY SIMULATIONS ON HISTORICAL PERSPECTIVE TAKING AND SPATIAL UNDERSTANDING IN SECONDARY EDUCATION. Archives for Technical Sciences. https://doi.org/10.70102/afts.2026.1835.001"
    author: Shaxlo Xudaykulova, Ganisher Tagayev, Nozimakhon Yigitalieva, Murodjon Axmedov, Kamola Kudrat-Zoda, Ulug Tilloyev, Farrukh Saydullaev
---

# Four-layer multisensory VR learning system architecture for history education

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article proposes a hierarchical architecture for a multisensory VR history learning system composed of four interrelated layers. As printed, "The User Layer is an interface for interaction between students, instructors, and the VR world, using head-mounted displays and control interfaces"; the Application Layer manages interaction, instruction, and 3D historical simulation modules; the Data Processing Layer evaluates user interaction and computes immersion, performance, and learning outcomes; and the Data Storage Layer retains session logs, assessment outcomes, and system records. Dotted-line flow between layers integrates operational and system performance measurement.

## Design Implications

### Context
#### Requirements
- Head-mounted displays and controller interfaces for the User Layer
- 3D historical environment engine, interaction, scenario and feedback modules in the Application Layer
- Interaction logging, immersion index calculation, spatial accuracy analysis and performance evaluation components
- Student performance database, session logs and assessment records in the Data Storage Layer
#### Constraints
- 

### Target Learners
- secondary school students aged 14 to 16 studying history

### Learning Goals
- historical perspective-taking
- spatial-temporal understanding of historical environments

### Claims
- [Immersion Engagement Predict Posttest Variance](../claims/immersion-engagement-predict-posttest-variance.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the VR world** (access): no wiki element named. Students and instructors interact with the VR world through head-mounted displays and control interfaces.
2. **Instruction and 3D historical simulation** (instruct): no wiki element named. The learner works through instruction and 3D historical simulation modules managed by the Application Layer.
3. **Feedback on interaction** (feedback): [Provide Feedback](../elements/provide-feedback.md). Scenario and feedback modules in the Application Layer respond to the learner's interaction.
4. **Evaluation of outcomes** (assess): [Assess performance](../elements/assess-performance.md). The Data Processing Layer evaluates user interaction and computes immersion, performance, and learning outcomes.
5. **Retention of records** (record): no wiki element named. The Data Storage Layer retains session logs, assessment outcomes, and system records.

## Related Designs
- 

## Examples
-

## Key Sources
- Shaxlo Xudaykulova, Ganisher Tagayev, Nozimakhon Yigitalieva, Murodjon Axmedov, Kamola Kudrat-Zoda, Ulug Tilloyev, Farrukh Saydullaev. (2026). PEDAGOGICAL IMPACT OF MULTI SENSORY VIRTUAL REALITY SIMULATIONS ON HISTORICAL PERSPECTIVE TAKING AND SPATIAL UNDERSTANDING IN SECONDARY EDUCATION. Archives for Technical Sciences. https://doi.org/10.70102/afts.2026.1835.001
