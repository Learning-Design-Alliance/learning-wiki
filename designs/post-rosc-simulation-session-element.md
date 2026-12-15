---
type: design
id: post-rosc-simulation-session-element
title: A 90-minute post-ROSC simulation session with two cases, debriefs, and an intervening chalk talk
description: A 90-minute simulation session for internal medicine interns on postarrest care, including 2 simulation cases (ventricular tachycardia arrest in the ICU and pulseless electrical activity arrest in an acute care settin...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: harris-e-2026
    resource: "https://doi.org/10.15766/mep_2374-8265.11642"
    title: "Harris E, Collis A, Carlbom D, Johnson N, Town J, Raikhel V. (2026). Post In-Hospital Cardiac Arrest Simulation to Improve Medical Decision Making and Communication in Internal Medicine Residents. MedEdPORTAL. https://doi.org/10.15766/mep_2374-8265.11642"
    author: Harris E, Collis A, Carlbom D, Johnson N, Town J, Raikhel V
---

# A 90-minute post-ROSC simulation session with two cases, debriefs, and an intervening chalk talk

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A 90-minute simulation session for internal medicine interns on postarrest care, including 2 simulation cases (ventricular tachycardia arrest in the ICU and pulseless electrical activity arrest in an acute care setting), each followed by a structured debrief based on PEARLS, with a teaching chalk talk between cases reviewing a post-ROSC framework. Interns alternated between participant and observer roles. The session was implemented at 3 hospitals in the University of Washington internal medicine residency program.

## Design Implications

### Context
#### Requirements
- High-fidelity simulation lab with human patient simulator, defibrillator, monitoring equipment, and standardized nurse and consultant facilitators
- Two faculty facilitators per session and simulation technicians
#### Constraints
- Planning, organizing, and implementing high-fidelity simulation sessions is resource-intensive and requires facilitator expertise, which may not be available at all programs

### Target Learners
- Internal medicine interns (PGY-1)

### Learning Goals
- Managing patients in the post-ROSC period
- Communication and handoff skills
- Leading code response teams

### Claims

- [The simulation session increased intern self-reported confidence in managing post-ROSC patients and communicating handoffs](../claims/post-rosc-simulation-increased-confidence.md) [+W]
- [A post-ROSC simulation curriculum increased intern knowledge of post-ROSC hemodynamic and respiratory targets](../claims/post-rosc-simulation-increased-knowledge-targets.md) [+W]
- [Most learners reported the session improved their confidence in caring for post-ROSC patients, communication, and leadership skills](../claims/learners-reported-session-improved-skills.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VT arrest case** (perform): [Simulation](../elements/simulation.md). Interns manage a ventricular tachycardia arrest in the ICU, alternating between participant and observer roles.
2. **Debrief on case 1** (debrief): [Debrief](../elements/debrief.md). Facilitators lead a structured PEARLS debrief on the ventricular tachycardia case.
3. **Chalk talk** (teach): [Conceptual Overviews](../elements/conceptual-overviews.md). Faculty give a chalk talk reviewing a post-ROSC framework between the two cases.
4. **PEA arrest case** (perform): [Simulation](../elements/simulation.md). Interns manage a pulseless electrical activity arrest in an acute care setting, again alternating roles.
5. **Debrief on case 2** (debrief): [Debrief](../elements/debrief.md). Facilitators lead a structured PEARLS debrief on the pulseless electrical activity case.

## Principles Applied
- [Debriefing](../principles/debriefing.md)
- [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Harris E, Collis A, Carlbom D, Johnson N, Town J, Raikhel V. (2026). Post In-Hospital Cardiac Arrest Simulation to Improve Medical Decision Making and Communication in Internal Medicine Residents. MedEdPORTAL. https://doi.org/10.15766/mep_2374-8265.11642
