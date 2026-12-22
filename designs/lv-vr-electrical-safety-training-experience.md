---
type: design
id: lv-vr-electrical-safety-training-experience
title: "LV VR training experience: four-session immersive low-voltage electrical safety training on Meta Quest 2"
description: An immersive VR trainer built in the Unity gaming engine for Meta Quest 2 that guides participants through safe practice with low-voltage equipment by performing electrical isolation for pump motor removal.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: hans-stefan-2024
    resource: "https://doi.org/10.1016/j.jsr.2024.06.002"
    title: "Hans Stefan, Michael Mortimer, Ben Horan, Scott McMillan. (2024). How effective is virtual reality for electrical safety training? Evaluating trainees' reactions, learning, and training duration. Journal of Safety Research 90, 48-61. https://doi.org/10.1016/j.jsr.2024.06.002"
    author: Hans Stefan, Michael Mortimer, Ben Horan, Scott McMillan
---

# LV VR training experience: four-session immersive low-voltage electrical safety training on Meta Quest 2

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
An immersive VR trainer built in the Unity gaming engine for Meta Quest 2 that guides participants through safe practice with low-voltage equipment by performing electrical isolation for pump motor removal. "The VR trainer comprises four sessions, each featuring distinct virtual environments": a theory presentation room, safety preparation room, electrical room, and pump room, with an avatar trainer, in-VR questions, and LOTO and voltage-testing procedures. It yielded a mean SUS score of 79.22 and a mean aggregate IPQ score of 4.21, which the authors describe as acceptable, good usability and a high sense of presence.

## Design Implications

### Context
#### Requirements
- A Meta Quest 2 HMD with controllers; participants need instruction in the four main interactions (grabbing, selecting, teleporting, menu navigation) before starting
#### Constraints
- Mechanical isolation of the pump and the replacement process are excluded from the training scope
- Sessions are structured so an error in one session does not require restarting the entire training

### Target Learners
- Nonelectrical workers such as field workers, safety officers, and management who need basic electrical safety knowledge

### Learning Goals
- Understanding low-voltage electrical hazards (electric shock and arc flash)
- Performing safe electrical isolation procedures including PPE selection, LOTO, and voltage testing

### Claims
- [Vr Lv Electrical Knowledge Gain](../claims/vr-lv-electrical-knowledge-gain.md) [+M]
- Vr Lv Positive Trainee Reactions [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Controls orientation** (prebrief): [Prebriefing](../elements/prebriefing.md). Teach the four Quest 2 controller interactions before the immersion starts.
2. **Theory presentation room** (instruct): [Provide guidance](../elements/provide-guidance.md). Present low-voltage hazard theory (electric shock and arc flash) in a virtual lecture room with an avatar trainer.
3. **Safety preparation room** (prepare): [Practice](../elements/practice.md). Have learners select PPE and get ready to carry out safe isolation.
4. **Electrical room** (practice): no wiki element named. Drill the LOTO and voltage-testing procedures on low-voltage equipment.
5. **Pump room** (apply): no wiki element named. Perform the full electrical isolation for pump motor removal as the culminating task.
6. **In-VR questions** (assess): no wiki element named. Check learners' knowledge and performance with questions embedded in the sessions.

## Principles Applied
- [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Hans Stefan, Michael Mortimer, Ben Horan, Scott McMillan. (2024). How effective is virtual reality for electrical safety training? Evaluating trainees' reactions, learning, and training duration. Journal of Safety Research 90, 48-61. https://doi.org/10.1016/j.jsr.2024.06.002
