---
type: design
id: vr-fire-safety-training-element-quest2-unity
title: VR fire-safety training session (Meta Quest 2, Unity-based single-user scenario with pre-briefing, facilitation, and PEARLS-type debriefing)
description: A researcher-developed single-user immersive fire-safety scenario delivered via Meta Quest 2 headsets with handheld controllers and a Unity-based application.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: ibrahim-fm-2026
    resource: "https://doi.org/10.1186/s41077-026-00440-z"
    title: "Ibrahim FM, Al Faouri I, Dabou EAR. (2026). Feasibility, usability, and preliminary knowledge outcomes of a virtual-reality fire-safety training for undergraduate nursing students: a quasi-experimental study. Advances in Simulation. https://doi.org/10.1186/s41077-026-00440-z"
    author: Ibrahim FM, Al Faouri I, Dabou EAR
---

# VR fire-safety training session (Meta Quest 2, Unity-based single-user scenario with pre-briefing, facilitation, and PEARLS-type debriefing)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A researcher-developed single-user immersive fire-safety scenario delivered via Meta Quest 2 headsets with handheld controllers and a Unity-based application. The scenario "emphasized hazard recognition, first-response actions using the RACE sequence", fire-extinguisher operation using the PASS technique, and safe egress strategies. Each learner completed one session of approximately 30–45 minutes (including pre-briefing and debriefing) with a faculty facilitator present, delivered twice weekly over four weeks. Sessions followed the Healthcare Simulation Standards of Best Practice with a standardized facilitator script and fidelity checklist.

## Design Implications

### Context
#### Requirements
- One learner per headset with faculty facilitation; headset orientation and motion-sickness mitigation; scheduled sessions around headset availability
#### Constraints
- Not a multiplayer environment; sessions delivered in small numbers at a time, increasing staffing and scheduling demands compared with a single lecture

### Target Learners
- Undergraduate nursing students in a UAE baccalaureate program

### Learning Goals
- Hazard recognition, RACE and PASS actions, extinguisher selection, evacuation route decisions, and alarm/communication procedures

### Claims
- [Vr Group Larger Proportion Good Knowledge 89 Vs 62](../claims/vr-group-larger-proportion-good-knowledge-89-vs-62.md) [+M]
- Vr Fire Safety System High Sus Usability 84 6 [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): Structures each VR fire-safety session as a pre-briefing on objectives and equipment, enactment of the single-user VR fire scenario with a facilitator present, and a PEARLS-type structured debrief, following Healthcare Simulation Standards

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-briefing** (orient): [Prebriefing](../elements/prebriefing.md). Orients the learner to the session's objectives and the VR equipment before the scenario.
2. **VR scenario enactment** (practice): [Simulation](../elements/simulation.md). Enacts the single-user immersive fire-safety scenario (hazard recognition, RACE, PASS, egress) with a faculty facilitator present.
3. **Debrief** (reflect): [Debrief](../elements/debrief.md). Leads a PEARLS-type structured debrief of the session following Healthcare Simulation Standards.

## Related Designs
- 

## Examples
-

## Key Sources
- Ibrahim FM, Al Faouri I, Dabou EAR. (2026). Feasibility, usability, and preliminary knowledge outcomes of a virtual-reality fire-safety training for undergraduate nursing students: a quasi-experimental study. Advances in Simulation. https://doi.org/10.1186/s41077-026-00440-z
