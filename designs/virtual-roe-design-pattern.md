---
type: design
id: virtual-roe-design-pattern
title: "Virtual Room of Error design pattern: 360-degree hazard-embedded scene with gamification, shared notebook, and real-time interprofessional teams"
description: A reusable session-level design in which interprofessional teams of about five enter a hazard-embedded virtual patient room simultaneously and operate independently to identify and document patient safety hazards unde...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: spielmann-v-2026
    resource: "https://journals.publisso.de/en/journals/jme/volume43/zma001818"
    title: "Spielmann V, Ebinger M, Jaki C. (2026). Development of a digital application to train and debrief situational awareness in interprofessional teams: A simulation-based approach to mitigate patient safety hazards with a virtual room of error. GMS J Med Educ 43(2):Doc24. https://journals.publisso.de/en/journals/jme/volume43/zma001818"
    author: Spielmann V, Ebinger M, Jaki C
---

# Virtual Room of Error design pattern: 360-degree hazard-embedded scene with gamification, shared notebook, and real-time interprofessional teams

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 3 studies (2 review, 1 design), `q2` · 0 of 3 report an effect size · 5 claims rest on one study

## Description
A reusable session-level design in which interprofessional teams of about five enter a hazard-embedded virtual patient room simultaneously and operate independently to identify and document patient safety hazards under time pressure. "The room features 13 errors linked to patient safety hazards"; a red-flashing countdown in the final minute heightens stress, and a shared digital notebook with notifications supports real-time collaborative documentation across professional boundaries.

## Design Implications

### Context
#### Requirements
- Teams must be interprofessionally mixed (automatic or manual assignment via drag-and-drop) and communicate verbally during the session.
- Realistic hazard-embedded scenarios aligned with patient safety competency catalogues.
#### Constraints
- Designed to avoid specialized equipment such as VR/AR; the scene uses 360-degree high-resolution images rather than full immersion.

### Target Learners
- interprofessional teams of healthcare students and professionals

### Learning Goals
- situational awareness
- error detection under time pressure
- interprofessional collaboration

### Claims

- [A prototype virtual Room of Error pilot with 14 interprofessional students was positively received, with all participants reporting benefit from interprofessional exchange and 86% finding the hazards relevant](../claims/virtual-roe-prototype-pilot-positive-reception.md) [+W]
- [Prior physical Room of Error evaluations found participants detected fewer than half of embedded hazards, with interprofessional group interaction enhancing error detection](../claims/physical-roe-hazard-detection-under-half.md) [+W]
- [Interprofessional teams identified pressure ulcer risks better than individuals in a simulation study](../claims/interprofessional-teams-better-pressure-ulcer-hazard-identification.md) [+W]
- [Medical students and interns poorly identified pressure ulcer risk in a patient-safety simulation](../claims/poor-pressure-ulcer-risk-identification-room-of-horrors.md) [+W]
- [ISS used to assess performance and identify risks: eighteen studies, mostly observational, reported positive benefits for identifying hazards, latent safety threats and guideline non-adherence](../claims/iss-assessment-identifies-risks.md) [+W]

## Patterns Used
- [Error-Embedded Simulation (Room of Horrors)](../patterns/error-embedded-simulation.md): The session's core sequence runs the pattern's phases: interprofessional teams enter a realistic virtual patient room with 13 deliberately planted safety hazards, hunt and document the errors under time pressure, then consolidate learning around the underlying patient-safety principles

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Form the interprofessional team** (assemble): no wiki element named. Mix learners into interprofessionally composed teams of about five who will communicate verbally during the session.
2. **Enter the virtual patient room** (immerse): [Simulation](../elements/simulation.md). Have the whole team step into the 360-degree hazard-embedded room at once and operate independently of other teams.
3. **Hunt the embedded errors** (detect): [Learning Mechanic](../elements/learning-mechanic.md). Send teams racing through the scene to spot the planted patient-safety hazards before time runs out.
4. **Document findings together** (document): no wiki element named. Log hazards live in the shared notebook, with notifications keeping documentation in sync across professional boundaries.
5. **Final-minute countdown** (pressure): no wiki element named. Heighten stress as the red-flashing countdown marks the last minute of the hunt.

## Related Designs
- Virtual Roe Web Application Sa Training Debriefing

## Examples
-

## Key Sources
- Spielmann V, Ebinger M, Jaki C. (2026). Development of a digital application to train and debrief situational awareness in interprofessional teams: A simulation-based approach to mitigate patient safety hazards with a virtual room of error. GMS J Med Educ 43(2):Doc24. https://journals.publisso.de/en/journals/jme/volume43/zma001818
