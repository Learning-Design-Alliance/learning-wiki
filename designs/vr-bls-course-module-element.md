---
type: design
id: vr-bls-course-module-element
title: "VR-BLS course module: two-part virtual reality Basic Life Support training with active participation and compression feedback"
description: A standardized 35-min VR Basic Life Support course developed in cooperation between Universitätsklinikum Hamburg Eppendorf and VIREED, used as the intervention for first-year medical students.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-06
sources:
  - id: issleib-m-2021
    resource: "https://doi.org/10.1186/s13049-021-00836-y"
    title: "Issleib M, Kromer A, Pinnschmidt HO, Süss-Havemann C, Kubitz JC. (2021). Virtual reality as a teaching method for resuscitation training in undergraduate first year medical students: a randomized controlled trial. Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine. https://doi.org/10.1186/s13049-021-00836-y"
    author: Issleib M, Kromer A, Pinnschmidt HO, Süss-Havemann C, Kubitz JC
---

# VR-BLS course module: two-part virtual reality Basic Life Support training with active participation and compression feedback

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A standardized 35-min VR Basic Life Support course developed in cooperation between Universitätsklinikum Hamburg Eppendorf and VIREED, used as the intervention for first-year medical students. In its first part, "a correct BLS scenario is demonstrated to the participant over several steps with involving him actively in the process", progressing from passive spectator to independent BLS provider. Its second part focuses on chest compression technique on a Laerdal QCPR manikin connected to the VR system, giving visual feedback on compression quality.

## Design Implications

### Context
#### Requirements
- VR glasses and controller hardware, a connected QCPR manikin with the same torso and haptics as in the practical test, and a short teaching module on how to use the VR technology before the course
#### Constraints
- The technique of bag-mask-ventilation could not be implemented sufficiently in the VR module and required a supervised demonstration and short training session afterwards
- An integration of a real AED into the VR surrounding was not possible; AED use was only simulated

### Target Learners
- first-year undergraduate medical students

### Learning Goals
- Basic Life Support knowledge and skills according to ERC Guidelines
- confidence to detect a cardiac arrest and provide BLS

### Claims
- [Vr Bls Higher Csa Learning Gain](../claims/vr-bls-higher-csa-learning-gain.md) [+M]
- Vr Bls Longer No Flow Time [-M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VR orientation** (prepare): [Provide guidance](../elements/provide-guidance.md). Complete a short teaching module on how to use the VR technology before the course.
2. **Guided BLS scenario** (model): [Demonstration](../elements/demonstration.md). Watch a correct BLS scenario demonstrated over several steps while being actively involved in the process.
3. **Taking over the scenario** (fade): [Fading](../elements/fading.md). Progress from passive spectator to independent BLS provider as the scenario steps advance.
4. **Compression practice with feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Practice chest compressions on the QCPR manikin while visual feedback reports compression quality.
5. **Bag-mask supplement** (supplement): [Guided Practice](../elements/guided-practice.md). Train bag-mask ventilation in a supervised demonstration and short training session after the VR module.

## Related Designs
- [First-year medical students rated the VR BLS module highly usable, with 96% wanting to use it more frequently](../claims/vr-bls-high-system-usability.md) [+M]
## Examples
-

## Key Sources
- Issleib M, Kromer A, Pinnschmidt HO, Süss-Havemann C, Kubitz JC. (2021). Virtual reality as a teaching method for resuscitation training in undergraduate first year medical students: a randomized controlled trial. Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine. https://doi.org/10.1186/s13049-021-00836-y
