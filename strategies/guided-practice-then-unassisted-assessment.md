---
type: strategy
id: guided-practice-then-unassisted-assessment
title: Provide real-time multimodal feedback during early training, then withdraw guidance for unassisted assessment to prevent over-reliance
description: "The IMR-SS provided \"concurrent real-time multimodal feedback (visual warnings, auditory prompts, and haptic cues) during training, allowing participants to immediately recognize and correct mistakes,\" which the autho..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-06
sources:
  - id: qian-he-2025
    resource: "https://doi.org/10.1186/s12909-025-07978-y"
    title: "Qian He, Jiahao Li, Ye Xiao, Jingjing Tian, Ningbo Mao, Sheng Lu, Yu Zhang, Yu Zhao. (2025). An immersive mixed reality surgical self-training system for precise pedicle screw placement: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-07978-y"
    author: Qian He, Jiahao Li, Ye Xiao, Jingjing Tian, Ningbo Mao, Sheng Lu, Yu Zhang, Yu Zhao
---

# Provide real-time multimodal feedback during early training, then withdraw guidance for unassisted assessment to prevent over-reliance

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The IMR-SS provided "concurrent real-time multimodal feedback (visual warnings, auditory prompts, and haptic cues) during training, allowing participants to immediately recognize and correct mistakes," which the authors note is especially beneficial for novices. Because some studies caution that excessive navigational cues may cause over-reliance, the design deliberately removed the headset for the assessment session; the IMR group retained significantly better freehand accuracy than controls even without guidance. The authors describe a phased reduction of visual aids through hierarchical instructional design so skills transfer from virtual to real-world application.

## Design Implications

### Context
#### Requirements
- Real-time spatial tracking of instrument poses against expert-defined thresholds; an assessment phase in which trainees operate unaided
#### Constraints
- The authors state future refinements should explore optimized multimodal interactions to minimize cognitive overload

### Target Learners
- novices learning complex psychomotor procedures

### Target Learning Goals
- accurate skill performance without navigational aids
- transfer of trained skill to unassisted contexts

### Affordances
- [Imr Ss Modular Framework](../designs/imr-ss-modular-framework.md)

## Claims

- [IMR-SS trainees made significantly fewer procedural errors than digital-textbook trainees; safety breaches were fewer but not significantly so](../claims/imr-ss-fewer-errors-assessment.md) [+W]
- [IMR-SS trainees achieve significantly higher pedicle screw placement completion rates than digital-textbook trainees in an unassisted assessment session](../claims/imr-ss-higher-completion-rate-assessment.md) [+W]
- [IMR-SS trainees show significantly smaller transverse screw placement angles in the unassisted assessment session](../claims/imr-ss-smaller-transverse-angle-assessment.md) [+W]

## Related Patterns
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): carries out Practice

## Related Strategies

- [Embed immediate corrective feedback in virtual simulation practice sessions](real-time-corrective-feedback-virtual-simulation.md)
- [Provide additional guidance tools such as intraoperative fluoroscopy during a trainee's first 20 CT-navigated THA cases](additional-tools-first-20-navigated-cases.md)
- [Real-time HRV monitoring with individual thresholds to trigger expert support and prevent work-overload events](realtime-hrv-threshold-monitoring-strategy.md)
- [Develop more sensitive laparoscopic instruments that allow accurate haptic feedback during training](sensitive-instruments-haptic-feedback-laparoscopic-training.md)
- [Progressively wean trainees off virtual guidance aids during simulator training](wean-trainees-off-virtual-guides.md)
- [Provide real-time visual warnings when grip force exceeds a threshold during instrument practice](real-time-grip-force-warning-strategy.md)
- [Deliver real-time, parameter-specific feedback at the learner's line of sight during live physical-skill practice, then test unassisted](in-situ-ar-guidance-live-skill-training-strategy.md)
- [Guided-then-unassisted three-attempt simulation protocol with expert reference postures for hands-on procedural skills](guided-unassisted-three-attempt-protocol.md)
- [Provide visual cues or guiding audio to support trainees during immersive emergency drill training](visual-cues-or-guiding-audio-for-drill-training.md)

## Examples
-

## Key Sources
- Qian He, Jiahao Li, Ye Xiao, Jingjing Tian, Ningbo Mao, Sheng Lu, Yu Zhang, Yu Zhao. (2025). An immersive mixed reality surgical self-training system for precise pedicle screw placement: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-07978-y
