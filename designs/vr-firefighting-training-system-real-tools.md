---
type: design
id: vr-firefighting-training-system-real-tools
title: VR firefighting training system with four sensor-instrumented real firefighting tools and walk-in-place locomotion
description: The article describes a VR system in which a player rescues an isolated person from the basement of a commercial establishment, with random dangerous events such as electrical short circuits and flashover.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: seunggon-jeon-2021
    resource: "https://doi.org/10.3390/s21217193"
    title: "Seunggon Jeon, Seungwon Paik, Ungyeon Yang, Patrick C. Shih, and Kyungsik Han. (2021). The More, the Better? Improving VR Firefighting Training System with Realistic Firefighter Tools as Controllers. Sensors 2021, 21(21), 7193. https://doi.org/10.3390/s21217193"
    author: Seunggon Jeon, Seungwon Paik, Ungyeon Yang, Patrick C. Shih, and Kyungsik Han
---

# VR firefighting training system with four sensor-instrumented real firefighting tools and walk-in-place locomotion

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (1 for, 1 mixed, 2 against) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The article describes a VR system in which a player rescues an isolated person from the basement of a commercial establishment, with random dangerous events such as electrical short circuits and flashover. The authors state: "We designed and developed four real firefighting tools (i.e., fire hose, fire axe, flashlight, and air pressure gauge) and integrated them into the VR firefighting training system." Each tool is instrumented (rotary encoder on the hose nozzle, VIVE tracker on the axe, Arduino-connected flashlight switch, 3D-printed pressure gauge), and locomotion uses walk-in-place detection via VIVE trackers on the waist and feet with a movement threshold of about 15% of HMD height.

## Design Implications

### Context
#### Requirements
- HTC VIVE PRO HMD, Unity 3D, Arduino sensors and VIVE trackers; a five-minute tutorial on tool use before the scenario
#### Constraints
- VR training sessions were capped at a maximum of 15 minutes to limit VR-related side effects such as motion sickness and headache
- the system supports single-person interaction only, whereas firefighters usually move in pairs

### Target Learners
- novice firefighters and trainees

### Learning Goals
- firefighting rescue procedures
- safe use of core firefighting tools in smoke-filled underground environments

### Claims

- [In VR firefighting training, a hybrid condition (one real tool plus one standard VR controller) yields higher overall perceived presence than two standard VR controllers, comparable to four real tools](../claims/hybrid-vr-controller-higher-presence.md) [+W]
- [Using four real firefighting tools produces significantly higher overall cognitive load than both the hybrid condition and two standard VR controllers](../claims/four-real-tools-higher-cognitive-load.md) [-W]
- [A pilot study found that using multiple real tools in VR induces high cognitive load because users must learn, transport, and replace the tools](../claims/pilot-multiple-tools-cognitive-load.md) [-W]
- [Having more realistic VR control devices does not necessarily guarantee a higher level of user experience](../claims/more-realism-not-guarantee-better-ux.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tool tutorial** (prepare): [Provide guidance](../elements/provide-guidance.md). Learners get a five-minute tutorial on using the four instrumented firefighting tools before entering the scenario.
2. **Rescue scenario** (practice): [Problem Scenario](../elements/problem-scenario.md). Learners rescue an isolated person from a basement while handling random dangerous events such as electrical short circuits and flashover.

## Related Designs
- 

## Examples
-

## Key Sources
- Seunggon Jeon, Seungwon Paik, Ungyeon Yang, Patrick C. Shih, and Kyungsik Han. (2021). The More, the Better? Improving VR Firefighting Training System with Realistic Firefighter Tools as Controllers. Sensors 2021, 21(21), 7193. https://doi.org/10.3390/s21217193
