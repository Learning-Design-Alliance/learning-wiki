---
type: design
id: rcdp-short-cycle-deliberate-practice-model
title: "Rapid cycle deliberate practice (RCDP): short practice–feedback–rewind cycles with immediate correction of performance gaps"
description: "RCDP is a simulation technique aligned with the principles of deliberate practice but characterized by shorter cycles of practice—feedback—\"scenario rewind\"—practice again."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: manetti-previero-bruno-2026
    resource: "https://doi.org/10.1093/atsscholar/aapaf003"
    title: "Manetti Previero Bruno, Spataru Ana, Pinto Ruxandra, Piquette Dominique. (2026). Rapid cycle deliberate practice: a complement to clinical exposure in critical care education. ATS Scholar. https://doi.org/10.1093/atsscholar/aapaf003"
    author: Manetti Previero Bruno, Spataru Ana, Pinto Ruxandra, Piquette Dominique
---

# Rapid cycle deliberate practice (RCDP): short practice–feedback–rewind cycles with immediate correction of performance gaps

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
RCDP is a simulation technique aligned with the principles of deliberate practice but characterized by shorter cycles of practice—feedback—"scenario rewind"—practice again. Unlike traditional manikin-based simulation, it immediately addresses performance gaps instead of waiting until the end of the scenario, interrupting scenarios with multiple pauses for brief, task-oriented feedback and repeated practice of the same scenario section until performance is adequate. In this article it was implemented as fellow-facilitated, low-fidelity small-group sessions during ICU rotations.

## Design Implications

### Context
#### Requirements
- Facilitators trained in the debriefing approach (here, a 60-minute interactive workshop plus paired supervision for first sessions) and a standardized debriefing script
#### Constraints
- The authors state the evidence base is inconsistent: not all studies comparing traditional and RCDP-based simulations demonstrated greater skill development, higher satisfaction, or confidence gains, and a meta-analysis highlighted inconsistencies in learning outcomes

### Target Learners
- non-critical care specialty residents
- medical students on ICU rotations

### Learning Goals
- key clinical tasks for initial care of acutely deteriorating inpatients, including airway management, hemodynamic instability, and hypoxia management

### Claims
- [Rcdp Psychological Safety High](../claims/rcdp-psychological-safety-high.md) [+M]
- [Rcdp High Acceptability Perceived Impact](../claims/rcdp-high-acceptability-perceived-impact.md) [+M]

## Patterns Used
- [Rapid-Cycle Deliberate Practice](../patterns/rapid-cycle-deliberate-practice.md): running ICU simulation sessions as short practice–feedback–rewind cycles in which facilitators interrupt at performance gaps, give immediate directive correction, and have residents repeat the scenario segment until adequate

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scenario practice** (perform): [Simulation](../elements/simulation.md). Runs a low-fidelity ICU scenario section in fellow-facilitated small-group sessions.
2. **Gap interruption** (correct): [Immediate Feedback](../elements/immediate-feedback.md). The facilitator interrupts at a performance gap with brief, task-oriented feedback instead of waiting until the end.
3. **Rewind and repeat** (drill): [Part-task practice](../elements/part-task-practice.md). The scenario rewinds and the same section is practiced again until performance is adequate.
4. **Debrief** (reflect): [Debrief](../elements/debrief.md). The facilitator closes the session with the standardized debriefing script.

## Principles Applied
- [Deliberate Practice](../principles/deliberate-practice.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Manetti Previero Bruno, Spataru Ana, Pinto Ruxandra, Piquette Dominique. (2026). Rapid cycle deliberate practice: a complement to clinical exposure in critical care education. ATS Scholar. https://doi.org/10.1093/atsscholar/aapaf003
