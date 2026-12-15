---
type: design
id: cellview-vr-hiv-learning-unit
title: cellVIEW VR immersive learning unit on HIV
description: An immersive VR learning environment built on the tool cellVIEW for this study, presenting a guided tour through an HIV cell in 3D.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-18
sources:
  - id: patrick-albus-2023
    resource: "https://doi.org/10.1007/s11251-022-09611-7"
    title: "Patrick Albus, Tina Seufert. (2023). The modality effect reverses in a virtual reality learning environment and influences cognitive load. Instructional Science. https://doi.org/10.1007/s11251-022-09611-7"
    author: Patrick Albus, Tina Seufert
---

# cellVIEW VR immersive learning unit on HIV

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
An immersive VR learning environment built on the tool cellVIEW for this study, presenting a guided tour through an HIV cell in 3D. Macromolecular structures "only became visible when the learner moved towards or into a component of the virus", and learners could move freely and observe structures from all sides. Verbal explanatory texts were presented either as integrated visual text whose rotation dynamically adapted to the learner's position, or auditorily via headset, with identical wording across conditions. The learning phase lasted on average 11 minutes and was self-paced, with no replay possible.

## Design Implications

### Context
#### Requirements
- Head-mounted display with roomscale tracking and controllers
- Text integrated into the VRLE and dynamically rotated for readability
#### Constraints
- Replaying content or returning to previous content was not possible

### Target Learners
- adult students (aged 19-37, mostly psychology/education participants)

### Learning Goals
- macromolecular biology: HIV structure and processes within the virus

### Claims

- [In an immersive VR learning environment, visual-only text yields higher recall than audio-visual text (reverse modality effect)](../claims/vr-reverse-modality-effect-recall.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the VRLE** (immerse): no wiki element named. Put on a head-mounted display with roomscale tracking and controllers to enter the immersive virus environment.
2. **Guided 3D tour** (explore): [Simulation](../elements/simulation.md). Move freely through a guided tour of the HIV cell, with structures becoming visible on approach.
3. **Explanatory text** (explain): [Provide guidance](../elements/provide-guidance.md). Receive verbal explanatory texts as integrated visual text that rotates with position, or as audio via headset.
4. **Self-paced finish** (complete): no wiki element named. Work through the roughly 11-minute learning phase at one's own pace, with no replay possible.

## Related Designs

- [Networked 3D insulin-protein CSCL environment with supporting website](3d-insulin-cscl-environment.md)

## Examples
-

## Key Sources
- Patrick Albus, Tina Seufert. (2023). The modality effect reverses in a virtual reality learning environment and influences cognitive load. Instructional Science. https://doi.org/10.1007/s11251-022-09611-7
