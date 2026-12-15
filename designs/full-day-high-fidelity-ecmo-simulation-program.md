---
type: design
id: full-day-high-fidelity-ecmo-simulation-program
title: Full-day high-fidelity VA-ECMO cannulation simulation program with immersive refractory cardiac arrest scenarios
description: A full-day training session at a university simulation center featuring two immersive scenarios of refractory cardiac arrest using a high-fidelity patient simulator with dynamic physiological features, plus hands-on V...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: bouras-marwan-2026
    resource: "https://doi.org/10.1186/s12909-026-09618-5"
    title: "Bouras Marwan, Senage Thomas, Meule Emma, David Charles-Henri, Guimbretière Guillaume, Cadiet Julien, Bazin Olivier, Rozec Bertrand, Lejus-Bourdeau Corinne, Vourc’h Mickael. (2026). Full-Scale high-fidelity simulation compared to procedural simulation workshop for veno-arterial ECMO cannulation during refractory cardiac arrest: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-09618-5"
    author: Bouras Marwan, Senage Thomas, Meule Emma, David Charles-Henri, Guimbretière Guillaume, Cadiet Julien, Bazin Olivier, Rozec Bertrand, Lejus-Bourdeau Corinne, Vourc’h Mickael
---

# Full-day high-fidelity VA-ECMO cannulation simulation program with immersive refractory cardiac arrest scenarios

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A full-day training session at a university simulation center featuring two immersive scenarios of refractory cardiac arrest using a high-fidelity patient simulator with dynamic physiological features, plus hands-on VA-ECMO cannulation, ECMO console management, and transesophageal echocardiography simulation. Between scenarios, participants rotate through three procedural stations: ultrasound-guided cannulation on a CREAPLAST mannequin, TEE training on a US Mentor simulator, and ECMO console training on a portable CardioHelp system. Sessions follow briefing, scenario-based training, procedural workshops, and debriefing.

## Design Implications

### Context
#### Requirements
- A high-fidelity patient simulator, TEE simulator, ECMO console, and simulation center facilities; prior completion of an e-learning module on VA-ECMO cannulation
#### Constraints
- Resource-intensive full-day format; the trial found no overall performance advantage over a 3-hour procedural workshop

### Target Learners
- Anesthesiology and critical care residents

### Learning Goals
- VA-ECMO cannulation during refractory cardiac arrest
- ECMO console management
- Transesophageal echocardiography for ECMO-related imaging

### Claims
- [High Fidelity Vs Procedural Simulation Ecmo Cannulation Time](../claims/high-fidelity-vs-procedural-simulation-ecmo-cannulation-time.md) [~M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): Structuring each immersive VA-ECMO scenario as a briefing, real-time enactment of refractory cardiac arrest on a high-fidelity simulator, and structured debriefing, with procedural stations between scenarios

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-session e-learning** (prepare): no wiki element named. Complete an e-learning module on VA-ECMO cannulation before attending the full-day session.
2. **Briefing** (orient): no wiki element named. Brief participants before each immersive scenario.
3. **Immersive arrest scenario 1** (enact): [Simulation](../elements/simulation.md). Manage refractory cardiac arrest in real time on the high-fidelity patient simulator.
4. **Procedural stations** (practice): [Part-task practice](../elements/part-task-practice.md). Rotate through hands-on stations for ultrasound-guided cannulation, TEE, and ECMO console management.
5. **Immersive arrest scenario 2** (apply): [Simulation](../elements/simulation.md). Run a second immersive refractory cardiac arrest scenario integrating the station skills.
6. **Debriefing** (reflect): [Debrief](../elements/debrief.md). Close the scenarios with a structured debrief.

## Related Designs
- 

## Examples
-

## Key Sources
- Bouras Marwan, Senage Thomas, Meule Emma, David Charles-Henri, Guimbretière Guillaume, Cadiet Julien, Bazin Olivier, Rozec Bertrand, Lejus-Bourdeau Corinne, Vourc’h Mickael. (2026). Full-Scale high-fidelity simulation compared to procedural simulation workshop for veno-arterial ECMO cannulation during refractory cardiac arrest: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-09618-5
