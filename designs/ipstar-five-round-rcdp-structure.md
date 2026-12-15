---
type: design
id: ipstar-five-round-rcdp-structure
title: Five-round progressive RCDP scenario structure pairing technical objectives with TeamSTEPPS team-performance objectives
description: "The IP-STAR scenario was segmented into five structured RCDP rounds, each with predetermined learning objectives: Round 1 recognition of arrest, calling for help, CPR initiation, role allocation and monitor attachment..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: kumar-manish-2025
    resource: "https://doi.org/10.1186/s12909-025-08302-4"
    title: "Kumar Manish, Mittal Mahima, Chavan Seema Shankarsingh, Krishnan S Vimal, Gilbert John H.V., Sanatombi Devi Elsa. (2025). Interprofessional simulation training in acute pediatrics using rapid cycle deliberate practice (ip-star). BMC Medical Education. https://doi.org/10.1186/s12909-025-08302-4"
    author: Kumar Manish, Mittal Mahima, Chavan Seema Shankarsingh, Krishnan S Vimal, Gilbert John H.V., Sanatombi Devi Elsa
---

# Five-round progressive RCDP scenario structure pairing technical objectives with TeamSTEPPS team-performance objectives

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The IP-STAR scenario was segmented into five structured RCDP rounds, each with predetermined learning objectives: Round 1 recognition of arrest, calling for help, CPR initiation, role allocation and monitor attachment; Round 2 high-quality CPR and bag-mask ventilation; Round 3 epinephrine, rhythm checks and the PALS algorithm; Round 4 airway management and reversible causes; Round 5 post-resuscitation care and SBAR handover. Across all rounds, demonstration of TeamSTEPPS elements was the overarching objective, and each iteration recommenced from Round 1 to reinforce prior learning. Hard stops marked actions that must be performed in the recommended way; soft stops allowed performance variability.

## Design Implications

### Context
#### Requirements
- Debrief guidance pre-decided as hard stops and soft stops; progression to the next round only once learners demonstrate reasonable proficiency
#### Constraints
- Each iteration commences from Round 1, so later-round content is practiced only within restarted sequences

### Target Learners
- novice undergraduate medical and nursing learners

### Learning Goals
- technical resuscitation skills
- non-technical team performance behaviors

### Claims
- [Ipstar Rcdp Teamstepps Model](ipstar-rcdp-teamstepps-model.md) [+M]

## Patterns Used
- [Rapid-Cycle Deliberate Practice](../patterns/rapid-cycle-deliberate-practice.md): running resuscitation training as five escalating rounds where learners restart from Round 1 each iteration, hard stops interrupt errors for directive correction, and progression to the next round is gated on demonstrated proficiency

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Round 1 baseline run** (perform): [Simulation](../elements/simulation.md). Enter the IP-STAR resuscitation scenario to recognize the arrest, call for help, start CPR, allocate roles and attach the monitor.
2. **Escalating skill rounds** (practice): [Practice](../elements/practice.md). Work through rounds with predetermined objectives of increasing complexity, from ventilation to epinephrine, rhythm checks, airway management and reversible causes.
3. **Hard-stop correction** (correct): [Immediate Feedback](../elements/immediate-feedback.md). Have the run interrupted at hard stops when an action must be performed in the recommended way, receiving directive correction on the spot.
4. **Stop-point debrief** (reflect): [Debrief](../elements/debrief.md). Examine performance against debrief guidance pre-decided as hard stops and soft stops, with soft stops allowing performance variability.
5. **Proficiency gate** (assess): [Assess performance](../elements/assess-performance.md). Demonstrate reasonable proficiency in the current round before being allowed to progress to the next.
6. **Restart from Round 1** (reinforce): no wiki element named. Recommence each iteration from Round 1, re-performing the foundational sequence to reinforce prior learning.

## Related Designs
- 

## Examples
-

## Key Sources
- Kumar Manish, Mittal Mahima, Chavan Seema Shankarsingh, Krishnan S Vimal, Gilbert John H.V., Sanatombi Devi Elsa. (2025). Interprofessional simulation training in acute pediatrics using rapid cycle deliberate practice (ip-star). BMC Medical Education. https://doi.org/10.1186/s12909-025-08302-4
