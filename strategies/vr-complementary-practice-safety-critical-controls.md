---
type: strategy
id: vr-complementary-practice-safety-critical-controls
title: Use commercial off-the-shelf VR as a complementary practice device for safety-critical control training, prioritizing interaction design for complex controls over adding vibrotactile feedback
description: The article recommends deploying consumer VR simulations of safety-critical interactive spaces as a complement to conventional physical training, because roughly equivalent performance and error rates can be expected.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: stefan-auer-2023
    resource: "https://doi.org/10.1145/3626481"
    title: "Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter. 2023. Aircraft Cockpit Interaction in Virtual Reality with Visual, Auditive, and Vibrotactile Feedback. Proc. ACM Hum.-Comput. Interact. 7, ISS, Article 445 (December 2023), 24 pages. https://doi.org/10.1145/3626481"
    author: Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter
---

# Use commercial off-the-shelf VR as a complementary practice device for safety-critical control training, prioritizing interaction design for complex controls over adding vibrotactile feedback

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (3 for, 1 mixed, 2 against) · 3 studies (3 causal), `q3` · 0 of 3 report an effect size · 3 claims rest on one study

## Description
The article recommends deploying consumer VR simulations of safety-critical interactive spaces as a complement to conventional physical training, because roughly equivalent performance and error rates can be expected. It advises that "better interaction designs are necessary to improve the manipulation of more complex controls in VR, e.g., simulated dial knobs" and that simply adding rudimentary vibrotactile feedback "will most likely not result in relevant improvements". Slower hand movements and task completion in VR must be expected and planned for.

## Design Implications

### Context
#### Requirements
- Better interaction designs for complex controls such as simulated dial knobs, since resulting frustration negatively influences the learning outcome
#### Constraints
- Increased movement time and slower task completion in VR have to be expected even if dial knob problems are reduced; increased simulator sickness relative to physical simulators was observed

### Target Learners
- pilot trainees and learners in other safety-critical control domains such as railway and car simulation

### Target Learning Goals
- basic control manipulation skills and muscle memory that transfers to the real-world environment

## Claims

- [VR and physical cockpit training produce equivalent error rates and equivalent Raw TLX subscales except frustration](../claims/vrfs-pfs-equivalent-error-workload.md) [+W]
- [Rudimentary vibrotactile feedback from a commercial data glove does not significantly affect manipulation time compared with acoustic feedback](../claims/vibrotactile-feedback-irrelevant-cockpit-vr.md) [+W]
- [Adding haptic feedback to visual feedback does not significantly improve VR skill learning compared to visual feedback alone](../claims/haptic-adds-no-learning-benefit-over-visual.md) [+W]
- [Most participants prefer the physical simulator over VR, and post-exposure simulator sickness moves from minimal to significant symptoms in VR, driven mainly by three participants](../claims/pfs-preference-simulator-sickness-vr.md) [-W]
- [Hand movement time toward cockpit targets is significantly slower in VR than in the physical simulator, especially for easily reachable upper and middle cockpit areas](../claims/slower-hand-movements-vr-cockpit.md) [-W]
- [Manipulation time is significantly higher in VR than in the physical cockpit for dial knobs but not for push buttons and rocker switches](../claims/vr-dial-knob-manipulation-slower.md) [~W]

## Related Strategies

- [Develop portable low-cost COTS-based simulators to enable ubiquitous training and presurgical warm-up in minimally invasive surgery](low-cost-portable-cots-simulators-ubiquitous-mis-training.md)
- [Design and implement VS teaching with simplified interfaces, multimodal feedback, multilingual diverse case libraries, pre-training, and controlled VR session lengths](vs-design-recommendations-strategy.md)
- [Design virtual simulations with ease-of-use features, haptic technology, moderate immersion, and postscenario feedback](vs-design-features-strategy.md)
- [Add tactile/haptic feedback channels (vibration, force, thermal, vibrotactile pulsation cues) to simulation training, potentially integrated with existing AR/VR settings](haptic-feedback-simulation-strategy.md)

## Examples
-

## Key Sources
- Stefan Auer, Christoph Anthes, Harald Reiterer, and Hans-Christian Jetter. 2023. Aircraft Cockpit Interaction in Virtual Reality with Visual, Auditive, and Vibrotactile Feedback. Proc. ACM Hum.-Comput. Interact. 7, ISS, Article 445 (December 2023), 24 pages. https://doi.org/10.1145/3626481
