---
type: strategy
id: xr-partial-replacement-training-day
title: Implement XR-based ultrasound training as partial replacement of standard training during a dedicated training day
description: "The authors recommend implementing the XR application \"as a partial replacement of standard training during a dedicated ultrasound training day—either in small group sessions or as a blended, asynchronous component th..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-04
sources:
  - id: mulder-tessa-a-2026
    resource: "https://doi.org/10.1186/s12909-026-08897-2"
    title: "Mulder Tessa A., Jacobs Robin C., Zuurmond Manon S., Qaddoumi Adel, Regeer Madelien V., Dekker Friedo W., Bauer Martijn P., Srámek Alexandr, Langers Alexandra M.J., Hierck Beerend P. (2026). Augmedicine: Ultrasound: Training in ultrasound using XR – a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-08897-2"
    author: Mulder Tessa A., Jacobs Robin C., Zuurmond Manon S., Qaddoumi Adel, Regeer Madelien V., Dekker Friedo W., Bauer Martijn P., Srámek Alexandr, Langers Alexandra M.J., Hierck Beerend P
---

# Implement XR-based ultrasound training as partial replacement of standard training during a dedicated training day

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (3 for, 2 against) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
The authors recommend implementing the XR application "as a partial replacement of standard training during a dedicated ultrasound training day—either in small group sessions or as a blended, asynchronous component that students can complete in their own time". This approach leverages the application's capacity for autonomous, repeated practice with feedback to enhance student-directed learning and curriculum flexibility.

## Design Implications

### Context
#### Requirements
- XR hardware (HoloLens 2) and the Augmedicine application
- A morning lecture and group-based practical session preceding the XR component
#### Constraints
- Applicable in the early stages of training; the authors note XR cannot fully replace POCUS training as clinical competence also requires experience with real anatomical variation, artefacts, and patient interaction
- Further validation is required before broader implementation, including optimal training duration, long-term skill retention, and transfer to clinical practice

### Target Learners
- Medical students in early clerkship training

### Target Learning Goals
- Basic cardiac ultrasound image acquisition
- Independent practice with automated feedback

## Claims

- [XR-based POCUS training is non-inferior to standard training for EPSS measurement accuracy](../claims/xr-training-non-inferior-epss.md) [+W]
- [XR-based POCUS training is non-inferior to standard training for TAPSE measurement accuracy](../claims/xr-training-non-inferior-tapse.md) [+W]
- [Image quality scores are slightly higher in the XR training group compared to the standard group](../claims/xr-training-higher-image-quality.md) [+W]
- [Time to visualize the PLAX view is longer in the XR training group than the standard group](../claims/xr-training-slower-plax-acquisition.md) [-W]
- [Approximately one quarter of XR-group participants reported cybersickness complaints](../claims/xr-cybersickness-complaints.md) [-W]

## Related Patterns
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): carries out Practice (rehearse with feedback): Simulation

## Related Strategies

- [Use VR simulation as a complementary, not competing, component of hazardous-drug spill-management training](vr-complementary-hazardous-drug-training.md)
- [Blended Learning](blended_learning.md)
- [Tiered ECE implementation: virtual and case-based learning first, then simulated patient interaction, then supervised real patient contact](tiered-ece-implementation-strategy.md)
- [Scale simulator-based POCUS training to large cohorts through blended strategies](blended-scaling-pocus-training-large-cohorts.md)

## Examples
-

## Key Sources
- Mulder Tessa A., Jacobs Robin C., Zuurmond Manon S., Qaddoumi Adel, Regeer Madelien V., Dekker Friedo W., Bauer Martijn P., Srámek Alexandr, Langers Alexandra M.J., Hierck Beerend P. (2026). Augmedicine: Ultrasound: Training in ultrasound using XR – a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-08897-2
