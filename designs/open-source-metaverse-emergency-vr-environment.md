---
type: design
id: open-source-metaverse-emergency-vr-environment
title: Open-source metaverse emergency-skills VR teaching environment (Insta360 panoramic videos, Unity bronchoscopy APK, PICO4 all-in-one headsets)
description: "A metaverse teaching environment for emergency medicine built from consumer and open-source tools: panoramic videos of emergency procedures recorded with an Insta360 × 3 camera, plus \"a virtual bronchoscopy operation..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: huang-h-2024
    resource: "https://doi.org/10.1186/s12909-024-05862-9"
    title: "Huang H, Yin J, Lv F, Lin Y, Zou J. (2024). A study on the impact of open source metaverse immersive teaching method on emergency skills training for medical undergraduate students. BMC Medical Education. https://doi.org/10.1186/s12909-024-05862-9"
    author: Huang H, Yin J, Lv F, Lin Y, Zou J
---

# Open-source metaverse emergency-skills VR teaching environment (Insta360 panoramic videos, Unity bronchoscopy APK, PICO4 all-in-one headsets)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A metaverse teaching environment for emergency medicine built from consumer and open-source tools: panoramic videos of emergency procedures recorded with an Insta360 × 3 camera, plus "a virtual bronchoscopy operation APK using Unity 2021.03.9, which was then transferred to the PICO4 VR all-in-one machine". Students wear the headset and adjust position, perspective and distance with a controller while instructors guide them via screen mirroring.

## Design Implications

### Context
#### Requirements
- A panoramic camera and VR all-in-one headset; teachers and engineers jointly develop the virtual operation software in Unity; instructors establish video connectivity through the PICO app to guide students on operational steps
#### Constraints
- Only three VR all-in-one machines were available, allowing training for a maximum of three students at the same time
- Owing to the absence of somatosensors and mechanical algorithms in the open-source software, students are restricted to visual perceptions, precluding tactile instructional outcomes
- Comfort during usage scored 69.23%, which the authors link to machine quality

### Target Learners
- fifth-year undergraduate clinical medicine students

### Learning Goals
- emergency skills: spinal injury management, composite injury treatment, cardiopulmonary resuscitation, tracheal intubation, and bronchoscopic lung segment recognition

### Claims
- [Metaverse Osce Outperforms Traditional Simulation](../claims/metaverse-osce-outperforms-traditional-simulation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Suit up in VR** (Immerse): no wiki element named. Put on the PICO4 all-in-one headset and adjust position, perspective and distance with a controller.
2. **Follow the mirrored instructor** (Guide): [Provide guidance](../elements/provide-guidance.md). Follow the instructor's guidance on operational steps while the session is mirrored.
3. **Watch panoramic procedures** (Observe): [Demonstration](../elements/demonstration.md). View 360° panoramic recordings of emergency procedures such as intubation and resuscitation.
4. **Operate the virtual bronchoscope** (Practice): [Simulation](../elements/simulation.md). Perform the Unity-built virtual bronchoscopy operation to rehearse airway and lung-segment skills.

## Related Designs
- 

## Examples
-

## Key Sources
- Huang H, Yin J, Lv F, Lin Y, Zou J. (2024). A study on the impact of open source metaverse immersive teaching method on emergency skills training for medical undergraduate students. BMC Medical Education. https://doi.org/10.1186/s12909-024-05862-9
