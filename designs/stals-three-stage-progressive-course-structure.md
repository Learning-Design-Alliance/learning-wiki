---
type: design
id: stals-three-stage-progressive-course-structure
title: STALS three-stage progressive course structure integrating theory, practice, assessment, and feedback
description: The STALS course organizes laparoscopic training into three stages of progressively increasing difficulty, each combining online and offline components.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: liang-yao-2024
    resource: "https://doi.org/10.1186/s12909-024-06066-x"
    title: "Liang Yao, Huang Hua, Tan Yu-Bao, Li Tang, Huang Wan, Zhang Qing-Long, Liu Zhuo-Wei, Kuang Ming. (2024). Construction and implementation of a laparoscopic skill training course based on a smartphone application and virtual reality. BMC Medical Education. https://doi.org/10.1186/s12909-024-06066-x"
    author: Liang Yao, Huang Hua, Tan Yu-Bao, Li Tang, Huang Wan, Zhang Qing-Long, Liu Zhuo-Wei, Kuang Ming
---

# STALS three-stage progressive course structure integrating theory, practice, assessment, and feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The STALS course organizes laparoscopic training into three stages of progressively increasing difficulty, each combining online and offline components. The article states "Each stage incorporates both online and offline components, consisting of theory, practice, assessment, and feedback (Table 1)". Trainees must pass each stage's assessment before progressing, retaking a stage on failure, and complete a feedback questionnaire at each stage's end. Stage one uses box trainers, stage two the LapSim VR simulator, and stage three animal organ perfusion simulation.

## Design Implications

### Context
#### Requirements
- Assessment thresholds must be met before progression to the next stage; failed trainees retake the current stage
#### Constraints
- The extended learning cycle across all three stages poses a challenge due to the time-consuming nature of full implementation

### Target Learners
- surgical residents and fellows at varying experience levels

### Learning Goals
- laparoscopic skills progression from basic tasks toward operating-room practice

### Claims
- [Stals Stage One Pass Rates 85 100 No Batch Difference](../claims/stals-stage-one-pass-rates-85-100-no-batch-difference.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Stage theory** (teach concepts): no wiki element named. Starts each stage's online and offline components with its theory portion before hands-on work.
2. **Simulator practice** (build skills): [Practice](../elements/practice.md). Practices laparoscopic tasks at that stage's difficulty level, on box trainers, the LapSim VR simulator, or animal organ perfusion simulation.
3. **Stage assessment** (check mastery): [Assess performance](../elements/assess-performance.md). Takes the stage's assessment, which sets the threshold that must be met before moving on.
4. **Stage feedback** (give feedback): [Provide Feedback](../elements/provide-feedback.md). Receives the stage's feedback component and completes a feedback questionnaire at the stage's end.
5. **Advance or retake** (gate progression): [Mastery Progression](../elements/mastery-progression.md). Moves to the next, harder stage after passing, or retakes the current stage on failure.

## Related Designs
- 

## Examples
-

## Key Sources
- Liang Yao, Huang Hua, Tan Yu-Bao, Li Tang, Huang Wan, Zhang Qing-Long, Liu Zhuo-Wei, Kuang Ming. (2024). Construction and implementation of a laparoscopic skill training course based on a smartphone application and virtual reality. BMC Medical Education. https://doi.org/10.1186/s12909-024-06066-x
