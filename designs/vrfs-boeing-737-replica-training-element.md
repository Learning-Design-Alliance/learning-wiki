---
type: design
id: vrfs-boeing-737-replica-training-element
title: Off-the-shelf VR flight simulator replica of a Boeing 737-800NG cockpit with visual, acoustic, and vibrotactile feedback
description: "A consumer-grade VR flight simulator built from an HTC Vive Pro HMD, Manus Prime II Haptic data gloves for finger tracking outside the HMD's field of view, and a Unity-based identical virtual cockpit model of the Boei..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: stefan-auer-2023
    resource: "https://doi.org/10.1145/3626481"
    title: "Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter. 2023. Aircraft Cockpit Interaction in Virtual Reality with Visual, Auditive, and Vibrotactile Feedback. Proc. ACM Hum.-Comput. Interact. 7, ISS, Article 445 (December 2023), 24 pages. https://doi.org/10.1145/3626481"
    author: Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter
---

# Off-the-shelf VR flight simulator replica of a Boeing 737-800NG cockpit with visual, acoustic, and vibrotactile feedback

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (5 for, 1 against) · 3 studies (2 causal, 1 associational), `q2`–`q3` · 0 of 3 report an effect size · 4 claims rest on one study

## Description
A consumer-grade VR flight simulator built from an HTC Vive Pro HMD, Manus Prime II Haptic data gloves for finger tracking outside the HMD's field of view, and a Unity-based identical virtual cockpit model of the Boeing 737-800NG. Visual highlighting of touched controls was present in every condition, with acoustic, vibrotactile, or combined feedback. In the study it served as a "cost-eﬀective and portable training supplement for safety-critical procedures without risking real-world accidents or occupying a high-end physical /f_light simulators".

## Design Implications

### Context
#### Requirements
- A consumer-grade stereoscopic HMD with positional tracking, finger-tracking data gloves leaving fingertips uncovered, and a VR application running at a minimum of 90 frames per second
#### Constraints
- The physical interactions and feedback of real controls must be technologically mediated in VR; the study kept the simulated aircraft motionless and used only basic cockpit manipulation tasks

### Target Learners
- pilot trainees and flight simulator novices without active pilot licenses

### Learning Goals
- basic cockpit manipulation tasks such as operating push buttons, rocker switches, and dial knobs during flight deck preparation check procedures

### Claims

- [Vrfs Pfs Equivalent Error Workload](../claims/vrfs-pfs-equivalent-error-workload.md) [+M]
- [Vr Dial Knob Manipulation Slower](../claims/vr-dial-knob-manipulation-slower.md) [-M]
- [Rudimentary vibrotactile feedback from a commercial data glove does not significantly affect manipulation time compared with acoustic feedback](../claims/vibrotactile-feedback-irrelevant-cockpit-vr.md) [+W]
- [Hand movement time toward cockpit targets is significantly slower in VR than in the physical simulator, especially for easily reachable upper and middle cockpit areas](../claims/slower-hand-movements-vr-cockpit.md) [+M]
- [The HTC Vive Pro was rated the most compatible HMD with eyeglasses among the three finalist devices](../claims/vive-pro-most-compatible-with-glasses.md) [+W]
- [Users found the HTC Vive Pro slightly more comfortable than the Samsung Odyssey+ and Oculus Rift S, reporting the fewest discomfort complaints](../claims/vive-pro-slightly-more-comfortable-fewest-discomfort-reports.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the virtual cockpit** (immerse): [Simulation](../elements/simulation.md). Wear the HMD and finger-tracking data gloves to enter a Unity-based virtual replica of the 737-800NG flight deck.
2. **Practice cockpit manipulations** (practice): [Simulation](../elements/simulation.md). Carry out basic cockpit manipulation tasks during flight deck preparation check procedures.
3. **Multimodal feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). See touched controls highlighted and receive acoustic, vibrotactile, or combined feedback on each manipulation.

## Related Designs

- [MR remote assembly training system with four recordable-replayable instruction cues](mr-volumetric-assembly-training-system.md)

## Examples
-

## Key Sources
- Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter. 2023. Aircraft Cockpit Interaction in Virtual Reality with Visual, Auditive, and Vibrotactile Feedback. Proc. ACM Hum.-Comput. Interact. 7, ISS, Article 445 (December 2023), 24 pages. https://doi.org/10.1145/3626481
