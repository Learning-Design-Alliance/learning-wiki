---
type: design
id: vr-mechanical-ventilation-nursing-program
title: VR mechanical ventilation nursing simulation program built on three ventilator alarm algorithms with pre-learning, orientation, simulation, and debriefing phases
description: A VR simulation program for mechanical ventilation nursing care, developed through the ADDIE model, that places students at the bedside of an ARDS patient critically ill with COVID-19.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: hanna-lee-2022
    resource: "https://doi.org/10.1186/s12909-022-03834-5"
    title: "Hanna Lee, Jeong-Won Han. (2022). Development and evaluation of a virtual reality mechanical ventilation education program for nursing students. BMC Medical Education, 22:775. https://doi.org/10.1186/s12909-022-03834-5"
    author: Hanna Lee, Jeong-Won Han
---

# VR mechanical ventilation nursing simulation program built on three ventilator alarm algorithms with pre-learning, orientation, simulation, and debriefing phases

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A VR simulation program for mechanical ventilation nursing care, developed through the ADDIE model, that places students at the bedside of an ARDS patient critically ill with COVID-19. "The algorithms for nursing to cope with the alarms of patients to whom mechanical ventilation was applied were set and comprised three algorithms: high pressure alarm, low exhaled volume alarm, and high respiration rate alarm." The program "consisted of pre-learning, orientation, VR simulation, and debriefing", with the simulation divided into orientation (5 minutes), VR simulation (15 minutes), and debriefing (20 minutes); nursing actions included lung sound auscultation, intra-tracheal pressure check, suction care, and doctor's notification. Content validity was reviewed by ICU nurses and nursing professors (CVI 0.8 or higher for all items).

## Design Implications

### Context
#### Requirements
- VR goggles (Oculus) and an orientation on the VR program and equipment conducted by a trained research assistant before the simulation
- Pre-learning curriculum to acquire related knowledge before performing the VR simulation, plus a debriefing centered on the scenario algorithm
#### Constraints
- The VR simulation operation time was set at 15 minutes because wearing Oculus goggles for a long time may reduce the effect of learning along with eye fatigue
- The scenario is specific to patients diagnosed with ARDS as a complication of confirmed COVID-19

### Target Learners
- fourth-year nursing students in nursing colleges

### Learning Goals
- checking ventilator alarms to determine the problem and providing appropriate nursing care
- mechanical ventilation nursing competency for critically ill patients

### Claims
- [Vr Ventilation Self Efficacy Interaction Effect](../claims/vr-ventilation-self-efficacy-interaction-effect.md) [+M]
- [Vr Ventilation Clinical Reasoning Interaction Effect](../claims/vr-ventilation-clinical-reasoning-interaction-effect.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring the VR session as an orientation to the scenario and equipment (prebrief), a 15-minute immersive VR simulation managing a ventilator alarm case (enact), and a 20-minute structured debriefing centered on the scenario algorithm (debrief)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-learning** (prepare): no wiki element named. Complete a pre-learning curriculum to acquire related knowledge before performing the VR simulation.
2. **Orientation** (orient): [Provide guidance](../elements/provide-guidance.md). A trained research assistant orients students to the VR program and Oculus equipment before the simulation.
3. **VR simulation** (enact): [Simulation](../elements/simulation.md). Spend 15 minutes at the bedside of an ARDS COVID-19 patient, checking ventilator alarms and giving nursing care such as auscultation, suction care, and doctor's notification.
4. **Debriefing** (reflect): [Debrief](../elements/debrief.md). Take part in a 20-minute debriefing centered on the scenario algorithm.

## Related Designs
- 

## Examples
-

## Key Sources
- Hanna Lee, Jeong-Won Han. (2022). Development and evaluation of a virtual reality mechanical ventilation education program for nursing students. BMC Medical Education, 22:775. https://doi.org/10.1186/s12909-022-03834-5
