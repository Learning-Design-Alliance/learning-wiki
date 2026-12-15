---
type: design
id: goggleminds-vr-sepsis-simulation
title: Goggleminds VR sepsis simulation delivered on Meta Quest 2 head-mounted displays
description: The VR intervention was a sepsis management simulation developed by Goggleminds, codeveloped with NHS training providers and endorsed by the Sepsis Trust, accessed on Meta Quest 2 headsets.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: medwell-lauren-2026
    resource: "https://doi.org/10.2196/80316"
    title: "Medwell Lauren, Old Tim, Ahmed Awais, Holloway Victoria, McTaggart Lauren, Morgan Dafydd, O'Keeffe Callum, Olori Jemaima, Payne Ellie, Rainforth Christopher, Ramanujam Namritha, Vaidya Kriti, Jacobs Chris (2026). Virtual Reality Versus In-Person Simulation of Sepsis for Medical Students: Randomized Comparative Pilot Study. JMIR Medical Education. https://doi.org/10.2196/80316"
    author: "Medwell Lauren, Old Tim, Ahmed Awais, Holloway Victoria, McTaggart Lauren, Morgan Dafydd, O'Keeffe Callum, Olori Jemaima, Payne Ellie, Rainforth Christopher, Ramanujam Namritha, Vaidya Kriti, Jacobs Chris"
---

# Goggleminds VR sepsis simulation delivered on Meta Quest 2 head-mounted displays

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The VR intervention was a sepsis management simulation developed by Goggleminds, codeveloped with NHS training providers and endorsed by the Sepsis Trust, accessed on Meta Quest 2 headsets. Two-hour sessions included prebrief, orientation, 2-3 individually completed scenarios watched by peers via screencast, and whole group debrief following each scenario. Earlier study of the scenario found it could elicit high intrinsic motivation, perceived learning, and immersion.

## Design Implications

### Context
#### Requirements
- Meta Quest 2 head-mounted displays running the Goggleminds scenario software
- session prebrief and orientation to the virtual environment, with whole group debrief following each scenario
#### Constraints
- Some participants noted motion or cybersickness, a known occurrence in VR settings, managed by completing the simulation in a seated rather than ambulatory position

### Target Learners
- final-year medical students

### Learning Goals
- sepsis recognition and management
- recognition of septic shock and need for critical care

### Claims
- [Vr Ip Sepsis Mqsat No Differences](../claims/vr-ip-sepsis-mqsat-no-differences.md) [+W]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each two-hour VR sepsis session as a prebrief/orientation, individually enacted scenarios observed by peers via screencast, and a whole-group debrief after each scenario

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prebrief** (prepare): no wiki element named. Briefs the group before the VR sepsis scenarios begin.
2. **Orientation** (orient): no wiki element named. Familiarizes learners with the virtual environment on the Meta Quest 2 headset.
3. **Scenario enactment** (practice): [Simulation](../elements/simulation.md). Each learner individually completes 2-3 sepsis management scenarios while peers watch via screencast.
4. **Debrief** (reflect): [Debrief](../elements/debrief.md). The whole group reviews the scenario together after it ends.

## Related Designs

- [45-minute immersive VR training based on TeamSTEPPS principles with pre- and postdebriefing](immersive-vr-teamstepps-surgical-training.md)

## Examples
-

## Key Sources
- Medwell Lauren, Old Tim, Ahmed Awais, Holloway Victoria, McTaggart Lauren, Morgan Dafydd, O'Keeffe Callum, Olori Jemaima, Payne Ellie, Rainforth Christopher, Ramanujam Namritha, Vaidya Kriti, Jacobs Chris (2026). Virtual Reality Versus In-Person Simulation of Sepsis for Medical Students: Randomized Comparative Pilot Study. JMIR Medical Education. https://doi.org/10.2196/80316
