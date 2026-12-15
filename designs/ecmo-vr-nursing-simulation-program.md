---
type: design
id: ecmo-vr-nursing-simulation-program
title: "ECMO VR Nursing simulation program: a four-stage virtual reality education program for ECMO nursing"
description: "The article's ECMO VR Nursing simulation program is a four-stage virtual reality education program for ECMO nursing, consisting of \"pre-class, orientation, simulation running, and debriefing stages\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: hanna-lee-2024
    resource: "https://doi.org/10.1186/s12909-024-05057-2"
    title: "Hanna Lee, Jeong-Won Han, Junhee Park, Soyoon Min and Jihey Park. (2024). Development and evaluation of extracorporeal membrane oxygenation nursing education program for nursing students using virtual reality. BMC Medical Education, 24:92. https://doi.org/10.1186/s12909-024-05057-2"
    author: Hanna Lee, Jeong-Won Han, Junhee Park, Soyoon Min and Jihey Park
---

# ECMO VR Nursing simulation program: a four-stage virtual reality education program for ECMO nursing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article's ECMO VR Nursing simulation program is a four-stage virtual reality education program for ECMO nursing, consisting of "pre-class, orientation, simulation running, and debriefing stages". Pre-learning is a 22-minute pre-recorded lecture on ECMO content; the simulation runs 5 to 15 minutes in an ICU scenario of a virtual patient with ARDS on veno-venous ECMO, in which students check monitors, record values in the EMR, and manage alarms, followed by scenario-based debriefing.

## Design Implications

### Context
#### Requirements
- A head-mounted display and controller (Oculus) plus a trained research assistant to orient each participant before the VR experience
- Identical pre-learning material delivered to both experimental and control groups via a pre-recorded lecture
#### Constraints
- The scenario is based on the case of a critically ill patient diagnosed with ARDS as a COVID-19 complication
- In this study the program was applied to students only once, and the authors state the learning objective of ECMO could not be acquired in a short period

### Target Learners
- fourth-year nursing students

### Learning Goals
- knowledge of ECMO nursing
- confidence in ECMO nursing
- clinical reasoning capacity in ECMO nursing

### Claims
- Ecmo Vr Higher Learning Immersion [+M]
- [Ecmo Vr Higher Learning Satisfaction](../claims/ecmo-vr-higher-learning-satisfaction.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each VR session as an orientation to the scenario before immersion, a real-time enactment of managing a virtual ARDS patient on veno-venous ECMO, and a scenario-based debriefing to consolidate learning

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class** (prepare): [Conceptual Overviews](../elements/conceptual-overviews.md). Watches a 22-minute pre-recorded lecture on ECMO content before the VR session.
2. **Orientation** (orient): [Provide guidance](../elements/provide-guidance.md). Is oriented to the head-mounted display, controller, and scenario by a trained research assistant before immersion.
3. **Simulation running** (enact): [Simulation](../elements/simulation.md). Manages a virtual ARDS patient on veno-venous ECMO in an ICU scenario, checking monitors, recording EMR values, and handling alarms.
4. **Debriefing** (consolidate): [Debrief](../elements/debrief.md). Takes part in a scenario-based debriefing of the simulation to consolidate learning.

## Related Designs
- 

## Examples
-

## Key Sources
- Hanna Lee, Jeong-Won Han, Junhee Park, Soyoon Min and Jihey Park. (2024). Development and evaluation of extracorporeal membrane oxygenation nursing education program for nursing students using virtual reality. BMC Medical Education, 24:92. https://doi.org/10.1186/s12909-024-05057-2
