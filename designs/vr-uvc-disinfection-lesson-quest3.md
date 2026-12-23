---
type: design
id: vr-uvc-disinfection-lesson-quest3
title: Three-part VR lesson on UV-C water disinfection (Meta Quest 3, Unreal Engine 5.4)
description: An immersive lesson developed in Unreal Engine 5.4 and deployed on Meta Quest 3 headsets with controller-based interaction over Wi-Fi 6.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: petru-iulian-grigore-2026
    resource: "https://doi.org/10.3390/info17040382"
    title: "Petru-Iulian Grigore, Corneliu Octavian Turcu, Andrei Zaharia, Valentin Nedeff. (2026). A Crossover Study on VR and Traditional Instruction in Engineering Education. Information 2026, 17(4), 382. https://doi.org/10.3390/info17040382"
    author: Petru-Iulian Grigore, Corneliu Octavian Turcu, Andrei Zaharia, Valentin Nedeff
---

# Three-part VR lesson on UV-C water disinfection (Meta Quest 3, Unreal Engine 5.4)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
An immersive lesson developed in Unreal Engine 5.4 and deployed on Meta Quest 3 headsets with controller-based interaction over Wi-Fi 6. It comprises three sequenced parts: a virtual-classroom introduction with "a guided drone gave them AI-generated narration" plus animated diagrams and 3D models; a controller-based assembly stage of the disinfection system (UV lamp, UV chamber, pump, sensors); and a system simulation with an interactive dashboard for UV intensity and flow rate and "A real-time dose calculator showed how well the microbes were being killed". The article used it as the VR condition in the crossover study.

## Design Implications

### Context
#### Requirements
- Meta Quest 3 headsets with controller-based interaction and a Wi-Fi 6 network for wireless streaming
#### Constraints
- The article notes differences in modality, instructor presence, and novelty of immersive interaction mean complete equivalence with the traditional lesson cannot be assumed

### Target Learners
- undergraduate environmental engineering students

### Learning Goals
- understanding of UV-C water disinfection concepts, system components, and operation

### Claims
- [Vr Lesson Higher Perceived Flow Crossover](../claims/vr-lesson-higher-perceived-flow-crossover.md) [+M]
- [Vr Lesson Higher Perceived Engagement Crossover](../claims/vr-lesson-higher-perceived-engagement-crossover.md) [+M]
- Vr Sus Acceptable To Excellent Ratings [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Virtual-classroom introduction** (introduce): no wiki element named. Learners receive a guided drone's AI-generated narration over animated diagrams and 3D models in a virtual classroom.
2. **Assembly stage** (build): no wiki element named. Learners assemble the disinfection system (UV lamp, UV chamber, pump, sensors) using controllers.
3. **System simulation** (simulate): [Provide Feedback](../elements/provide-feedback.md). Learners adjust UV intensity and flow rate on an interactive dashboard while a real-time dose calculator shows how well the microbes are being killed.

## Related Designs
- 

## Examples
-

## Key Sources
- Petru-Iulian Grigore, Corneliu Octavian Turcu, Andrei Zaharia, Valentin Nedeff. (2026). A Crossover Study on VR and Traditional Instruction in Engineering Education. Information 2026, 17(4), 382. https://doi.org/10.3390/info17040382
