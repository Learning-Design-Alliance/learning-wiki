---
type: design
id: crisis-adaptive-simulation-intervention
title: "CRI:SIS: a three-hour virtual adaptive simulation intervention with four COVID-19 scenarios, prebriefing, and structured debriefing"
description: "CRI:SIS (COVID-19 Responsive Intervention: Systems Improvement Simulations) is a \"3-hour virtual training simulation\" delivered with Laerdal LLEAP software 1–10 days before a clinical shift."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: evans-lv-2025
    resource: "https://doi.org/10.1371/journal.pone.0331488"
    title: "Evans LV, Bonz JW, Buck S, Gerwin JN, Bonner S, Ikejiani S, Moylan T, Joseph M, de Oliveira Almeida G, Ray JM, Dziura JD, Venkatesh AK, Wong AH. (2025). An adaptive simulation intervention decreases emergency physician physiologic stress while caring for patients during COVID-19: A randomized clinical trial. PLOS One. https://doi.org/10.1371/journal.pone.0331488"
    author: Evans LV, Bonz JW, Buck S, Gerwin JN, Bonner S, Ikejiani S, Moylan T, Joseph M, de Oliveira Almeida G, Ray JM, Dziura JD, Venkatesh AK, Wong AH
---

# CRI:SIS: a three-hour virtual adaptive simulation intervention with four COVID-19 scenarios, prebriefing, and structured debriefing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
CRI:SIS (COVID-19 Responsive Intervention: Systems Improvement Simulations) is a "3-hour virtual training simulation" delivered with Laerdal LLEAP software 1–10 days before a clinical shift. It comprised four scenarios of varying COVID-19 severity (CMO goals-of-care, mild COVID-19 with vaccine hesitancy, moderate COVID-19 using the COVID-19 Severity Index, and severe COVID-19 with ventilator management), each preceded by prebriefing on guideline changes and followed by "a structured debriefing session" led by a clinician trained in debriefing. Critical actions were updated iteratively as institutional COVID-19 guidelines evolved.

## Design Implications

### Context
#### Requirements
- Trained simulation co-investigators board-certified in emergency medicine delivered the scenarios, with the principal investigator present for every scenario to ensure consistency.
- A research team member with emergency medicine clinical expertise and advanced debriefing skills led each debriefing.
#### Constraints
- Only physicians (residents and attendings) were enrolled; the effect on other clinicians was not tested.
- Participants could not be blinded to the intervention.

### Target Learners
- Front-line emergency medicine resident and attending physicians

### Learning Goals
- COVID-19 communication, clinical management, and disposition decisions
- Adoption of rapidly evolving COVID-19 guidelines

### Claims
- [Adaptive Simulation Reduced Physiologic Stress Hrv](../claims/adaptive-simulation-reduced-physiologic-stress-hrv.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each of its four virtual COVID-19 scenarios as a prebriefing on guideline changes, real-time scenario enactment, and a structured clinician-led debriefing

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prebriefing** (Orient): no wiki element named. Prebriefs learners on guideline changes before each scenario.
2. **Scenario Enactment** (Enact): [Simulation](../elements/simulation.md). Enacts one of four COVID-19 scenarios of varying severity in the virtual simulation.
3. **Structured Debriefing** (Reflect): [Debrief](../elements/debrief.md). Debriefs each scenario with a clinician trained in debriefing.

## Related Designs
- 

## Examples
-

## Key Sources
- Evans LV, Bonz JW, Buck S, Gerwin JN, Bonner S, Ikejiani S, Moylan T, Joseph M, de Oliveira Almeida G, Ray JM, Dziura JD, Venkatesh AK, Wong AH. (2025). An adaptive simulation intervention decreases emergency physician physiologic stress while caring for patients during COVID-19: A randomized clinical trial. PLOS One. https://doi.org/10.1371/journal.pone.0331488
