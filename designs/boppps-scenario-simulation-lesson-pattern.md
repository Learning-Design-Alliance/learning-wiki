---
type: design
id: boppps-scenario-simulation-lesson-pattern
title: BOPPPS lesson pattern integrating standardized-patient role-play, group-rotated examination, and ECG interpretation
description: "A lesson-level design pattern in which scenario simulation is embedded in the participatory-learning phase: the teacher acts as a standardized patient while one student takes the medical history, the observing group e..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: wu-bingshu-2025
    resource: "https://doi.org/10.1186/s12909-025-08244-x"
    title: "Wu Bingshu, Chen Tianran, Mei Xiaobin, Yue Wenqin, Wang Dan, Xu Maojin, Dong Yuchao, Hu Zhenli, Ying Mingzhen. (2025). Application of scenario simulation based on boppps model in physical diagnostics——a practical exploration of integrated teaching mode for cardiac physical examination and electrocardiogram. BMC Medical Education. https://doi.org/10.1186/s12909-025-08244-x"
    author: Wu Bingshu, Chen Tianran, Mei Xiaobin, Yue Wenqin, Wang Dan, Xu Maojin, Dong Yuchao, Hu Zhenli, Ying Mingzhen
---

# BOPPPS lesson pattern integrating standardized-patient role-play, group-rotated examination, and ECG interpretation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A lesson-level design pattern in which scenario simulation is embedded in the participatory-learning phase: the teacher acts as a standardized patient while one student takes the medical history, the observing group evaluates content, posture, language and doctor-patient communication, then roles rotate for cardiac physical examination and ECG operation, followed by whole-class ECG interpretation and teacher correction. The article reports that "the teacher acts as a standardized patient, and the student from Group A conducts the simulated medical history taking", with groups of 6–8 students.

## Design Implications

### Context
#### Requirements
- Students divided into two rotating groups (6–8 per group)
- Clinical typical cases with targeted case-related questions
- ECG of the standardized patient displayed via slides for group discussion
#### Constraints
- Requires a male teacher or male student as examination subject in the reported implementation

### Target Learners
- undergraduate clinical medicine students in groups of 6–8

### Learning Goals
- medical history taking
- cardiac physical examination technique
- ECG operation and interpretation
- doctor-patient communication

### Claims
- [Boppps Simulation Higher Summative Total Scores](../claims/boppps-simulation-higher-summative-total-scores.md) [+M]

## Patterns Used
- [BOPPPS (Bridge-In, Objectives, Pre-Assessment, Participatory Learning, Post-Assessment, Summary)](../patterns/boppps.md): structuring the whole lesson as a BOPPPS closed loop, with the scenario simulation embedded in the participatory-learning phase

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulated history taking** (simulate): [Role-Playing](../elements/role-playing.md). A student takes the medical history while the teacher acts as the standardized patient.
2. **Group evaluation** (evaluate): [Peer Review](../elements/peer-review.md). The observing group evaluates the history-taker's content, posture, language and doctor-patient communication.
3. **Rotated examination** (practice): [Practice](../elements/practice.md). Roles rotate so students perform the cardiac physical examination and ECG operation.
4. **Whole-class ECG interpretation** (interpret): [Class Discussion](../elements/class-discussion.md). The whole class discusses and interprets the standardized patient's ECG shown on slides.
5. **Teacher correction** (feedback): [Provide Feedback](../elements/provide-feedback.md). The teacher corrects the class's ECG interpretation.

## Related Designs

- [Clinical-scenario simulation practice with web-based preview and teacher-guided debriefing](sbme-clinical-scenario-practice-pattern.md)

## Examples
-

## Key Sources
- Wu Bingshu, Chen Tianran, Mei Xiaobin, Yue Wenqin, Wang Dan, Xu Maojin, Dong Yuchao, Hu Zhenli, Ying Mingzhen. (2025). Application of scenario simulation based on boppps model in physical diagnostics——a practical exploration of integrated teaching mode for cardiac physical examination and electrocardiogram. BMC Medical Education. https://doi.org/10.1186/s12909-025-08244-x
