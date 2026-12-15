---
type: design
id: multi-scenario-simulation-day-pattern
title: Multi-scenario simulation day pairing lecture with role-based team clinical cases.
description: This pattern organizes a single-day learning event around multiple distinct clinical scenarios, each with defined tasks and learning objectives tied to basic science concepts.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: tomobi-oluwakemi-2026
    resource: "https://doi.org/10.1371/journal.pone.0354377"
    title: "Tomobi Oluwakemi, DeFazio Sarah, Lin Dena, Brashear Alyssa, Smart Klint, Epps Gregory, Woodberry Kerri. (2026). Advancing health equity through simulation-based education for pre-health students. PLOS One. https://doi.org/10.1371/journal.pone.0354377"
    author: Tomobi Oluwakemi, DeFazio Sarah, Lin Dena, Brashear Alyssa, Smart Klint, Epps Gregory, Woodberry Kerri
---

# Multi-scenario simulation day pairing lecture with role-based team clinical cases.

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This pattern organizes a single-day learning event around multiple distinct clinical scenarios, each with defined tasks and learning objectives tied to basic science concepts. Students "assumed different roles within a healthcare team," worked in small groups (average 5 students per day), and rotated through scenarios including one with a live standardized patient, preceded by a traditional lecture and followed by structured debriefing.

## Design Implications

### Context
#### Requirements
- Multiple scenario stations with manikins or standardized patients
- Small team sizes to allow active role participation
- Scenario-specific learning objectives and assessment checklists
#### Constraints
- Participants disliked unstructured waiting time between simulations on higher-attendance days; the authors suggest multiple instructors working simultaneously for larger groups

### Target Learners
- pre-health undergraduate students across all college years and majors

### Learning Goals
- application of basic science to clinical emergencies
- teamwork and interprofessional role awareness
- clinical skills such as intubation and CPR

### Claims
- [Simulation Improves Prehealth Knowledge Immediate](../claims/simulation-improves-prehealth-knowledge-immediate.md) [+M]
- [Simulation Checklist Completion Feasibility](../claims/simulation-checklist-completion-feasibility.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring its simulation day as a preparatory lecture orienting teams to scenario objectives and roles, real-time role-based enactment of clinical cases, and a closing structured debriefing

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Preparatory lecture** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). A traditional lecture orients teams to the scenarios' objectives and their roles before enactment.
2. **Role-based case enactment** (enact): [Simulation](../elements/simulation.md). Small teams assume healthcare-team roles and rotate through clinical emergency scenarios, including one with a live standardized patient.
3. **Structured debriefing** (reflect): [Debrief](../elements/debrief.md). The day closes with a structured debriefing on the scenarios just performed.

## Related Designs

- [Sequential simulation as a linked patient-journey design with team-based participation and interprofessional exposure](sequential-simulation-patient-journey-theory.md)
- [mCLEIMS station design: six teams rotating through six 25-minute sequential simulation stations](mcleims-station-rotation-design.md)
- [Multi-station clinical skills competition pattern combining operative-skill stations, a knowledge quiz, expert refereeing, and digital scoring](multi-station-clinical-skills-competition-pattern.md)

## Examples
-

## Key Sources
- Tomobi Oluwakemi, DeFazio Sarah, Lin Dena, Brashear Alyssa, Smart Klint, Epps Gregory, Woodberry Kerri. (2026). Advancing health equity through simulation-based education for pre-health students. PLOS One. https://doi.org/10.1371/journal.pone.0354377
