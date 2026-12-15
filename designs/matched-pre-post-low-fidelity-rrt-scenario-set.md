---
type: design
id: matched-pre-post-low-fidelity-rrt-scenario-set
title: Matched pre/post low-fidelity simulation scenario set with scenario-specific scoring sheets for studying time constraints
description: The study used fourteen low-fidelity simulated clinical scenarios of acutely decompensating patients, targeted at junior (PGY-1 to early PGY-2) or senior (late PGY-2 to PGY-3) levels, each performed first without and...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: collins-candace-2025
    resource: "https://doi.org/10.1186/s12909-025-07865-6"
    title: "Collins Candace, Parr Madeline F. E., Lozy Tara, Chirico Amy. (2025). The effect of time constraints on resident performance in pediatric mock scenarios. BMC Medical Education. https://doi.org/10.1186/s12909-025-07865-6"
    author: Collins Candace, Parr Madeline F. E., Lozy Tara, Chirico Amy
---

# Matched pre/post low-fidelity simulation scenario set with scenario-specific scoring sheets for studying time constraints

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The study used fourteen low-fidelity simulated clinical scenarios of acutely decompensating patients, targeted at junior (PGY-1 to early PGY-2) or senior (late PGY-2 to PGY-3) levels, each performed first without and then with a disclosed time constraint ranging "from seven to 14 min". Scenario-specific scoring sheets awarded two points for leader-completed items and one for assistant-completed items, covering evaluation, diagnostics, interventions, appropriate activation, and time to activation. Videos were recorded via Zoom and scored independently by three investigators.

## Design Implications

### Context
#### Requirements
- Scenarios proctored by a single pediatric critical care attending physician to reduce execution variability, with videos re-reviewed before matched post sessions to ensure uniformity
#### Constraints
- Low-fidelity mannequin models may affect scenario realism, and results from simulated scenarios may be difficult to extrapolate to real-life patient care

### Target Learners
- Pediatric residents (PGY-1 to PGY-3)

### Learning Goals
- Recognition of acutely decompensating patients, activation of the pediatric RRT or code team, and patient management until the responding team arrives

### Claims
- [Time Constraint Medium Large Effect Resident Scenario Performance](../claims/time-constraint-medium-large-effect-resident-scenario-performance.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Untimed scenario** (baseline performance): [Simulation](../elements/simulation.md). Perform a low-fidelity simulated clinical scenario of an acutely decompensating patient without any time limit.
2. **Timed scenario** (timed performance): [Simulation](../elements/simulation.md). Perform the matched scenario again under a disclosed time constraint of seven to 14 minutes.
3. **Scored performance** (assessment): [Assess performance](../elements/assess-performance.md). Have the recorded performance scored on scenario-specific sheets covering evaluation, diagnostics, interventions, and activation.

## Related Designs
- 

## Examples
-

## Key Sources
- Collins Candace, Parr Madeline F. E., Lozy Tara, Chirico Amy. (2025). The effect of time constraints on resident performance in pediatric mock scenarios. BMC Medical Education. https://doi.org/10.1186/s12909-025-07865-6
