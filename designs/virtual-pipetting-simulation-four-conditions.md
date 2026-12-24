---
type: design
id: virtual-pipetting-simulation-four-conditions
title: Virtual pipetting simulation with tutorial and test phases in four condition variants
description: The learning material was an adapted version of a simulation used by Petersen et al.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-21
sources:
  - id: klingenberg-2024
    resource: "https://doi.org/10.1007/s10648-024-09956-0"
    title: "Klingenberg, S., Bosse, R., Mayer, R. E., & Makransky, G. (2024). Does Embodiment in Virtual Reality Boost Learning Transfer? Testing an Immersion-Interactivity Framework. Educational Psychology Review. https://doi.org/10.1007/s10648-024-09956-0"
    author: "Klingenberg, S., Bosse, R., Mayer, R. E., & Makransky, G"
---

# Virtual pipetting simulation with tutorial and test phases in four condition variants

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 2 studies (1 causal, 1 design), `q2`–`q3` · 1 of 2 report an effect size · 2 claims rest on one study

## Description
The learning material was an adapted version of a simulation used by Petersen et al. (2022a), set in a virtual laboratory with a workstation, micropipette, pipette tips, test tubes, and beakers. It "taught students how to use a micropipette" and "how to correctly perform a serial dilution—a scientific procedure in which the concentration of a given substance is reduced through a series of steps." The simulation "consisted of two parts: a tutorial and a test": a virtual agent guided students through pipetting steps, then students performed a serial dilution alone and received feedback on mistakes. Four versions varied immersion (VR vs. PC) and interactivity (congruent gestures vs. laser-pointer pointing).

## Design Implications

### Context
#### Requirements
- A HMD with controllers or a Windows laptop with mouse and keyboard to deliver the four condition variants
#### Constraints
- The narration was in English, so English proficiency was measured in the pre-questionnaire

### Target Learners
- first-year high school students aged 16-19

### Learning Goals
- procedural skill in micropipette use and serial dilution, plus declarative knowledge of pipetting

### Claims

- [Students who made fewer errors in a virtual pipetting lesson scored somewhat higher on a real-life transfer test](../claims/in-lesson-performance-predicts-real-life-transfer.md) [+W]
- [No significant difference between virtual simulation and authentic video on the basic observation dimension of assignments](../claims/vs-av-no-difference-observation-dimension.md) [~W]

## Patterns Used
- [Direct Instruction](../patterns/direct-instruction.md): the simulation's two-part sequence runs the explicit-teaching arc in its setting: a virtual agent explains, models and guides students through the pipetting steps, then hands over to unaided serial-dilution performance checked with feedback on mistakes

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tutorial** (guided instruction): [Direct instruction](../elements/direct-instruction.md). A virtual agent explains, models, and guides students through the pipetting steps.
2. **Test** (independent performance): [Simulation](../elements/simulation.md). Students perform a serial dilution alone in the virtual laboratory.
3. **Feedback** (corrective feedback): [Provide Feedback](../elements/provide-feedback.md). Students receive feedback on the mistakes they make during the dilution.

## Principles Applied
- [Direct Instruction](../principles/direct-instruction.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Klingenberg, S., Bosse, R., Mayer, R. E., & Makransky, G. (2024). Does Embodiment in Virtual Reality Boost Learning Transfer? Testing an Immersion-Interactivity Framework. Educational Psychology Review. https://doi.org/10.1007/s10648-024-09956-0
