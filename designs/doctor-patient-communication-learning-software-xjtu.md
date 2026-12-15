---
type: design
id: doctor-patient-communication-learning-software-xjtu
title: Doctor-patient communication learning software with random, scenario, and patient-satisfaction modules
description: "A web-based learning software built in PHP with a MySQL backend and HTML5 front end, hosted on Sina cloud, designed to \"transform the traditional model of communication skills training for Chinese medical students\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: sun-chao-2020
    resource: "https://doi.org/10.1186/s12909-019-1917-z"
    title: "Sun Chao, Zou Junkai, Zhao Lanbo, Wang Qing, Zhang Shaozhi, Ulain Qurat, Song Qing, Li Qiling. (2020). New doctor-patient communication learning software to help interns succeed in communication skills. BMC Medical Education. https://doi.org/10.1186/s12909-019-1917-z"
    author: Sun Chao, Zou Junkai, Zhao Lanbo, Wang Qing, Zhang Shaozhi, Ulain Qurat, Song Qing, Li Qiling
---

# Doctor-patient communication learning software with random, scenario, and patient-satisfaction modules

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A web-based learning software built in PHP with a MySQL backend and HTML5 front end, hosted on Sina cloud, designed to "transform the traditional model of communication skills training for Chinese medical students". The "random module teaches students theoretical knowledge of doctor-patient communication skills", drawing 25 of 100 questions per session with standard answers and repeatable practice. The scenario module presents 4 sets of clinical-case questions scored without standard answers, and questionnaires generated from answers are emailed to friends or family "who could play the role of the patient". A patient satisfaction questionnaire provides interns with feedback from the patient's point of view.

## Design Implications

### Context
#### Requirements
- Content requires curated clinical cases and expert review; test questions were reviewed by training experts from the First Affiliated Hospital of Xi'an Jiaotong University
#### Constraints
- The authors state limitations of "fewer test questions and inadequate variety of the subjects"

### Target Learners
- medical interns

### Learning Goals
- doctor-patient communication skills

### Claims
- [Software Training Most Skills No Improvement](../claims/software-training-most-skills-no-improvement.md) [~M]
- [Software Training Psychosocial Factor Identification](../claims/software-training-psychosocial-factor-identification.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Theory question practice** (Teach theory): [Practice Testing](../elements/practice-testing.md). Answer randomly drawn questions on doctor-patient communication theory with standard answers.
2. **Repeatable drilling** (Build fluency): [Drill & Practice](../elements/drill-practice.md). Repeat question sessions of 25 drawn from a 100-question bank.
3. **Clinical-case scenarios** (Apply to cases): [Case-Based Learning](../elements/case-based-learning.md). Work through four sets of clinical-case questions scored without standard answers.
4. **Patient-role questionnaire** (Simulate patient): [Role-Playing](../elements/role-playing.md). Answer questionnaires emailed to friends or family who take the patient's role.
5. **Satisfaction feedback** (Give feedback): [Provide Feedback](../elements/provide-feedback.md). Receive patient-satisfaction questionnaire results as feedback from the patient's perspective.

## Related Designs
- 

## Examples
-

## Key Sources
- Sun Chao, Zou Junkai, Zhao Lanbo, Wang Qing, Zhang Shaozhi, Ulain Qurat, Song Qing, Li Qiling. (2020). New doctor-patient communication learning software to help interns succeed in communication skills. BMC Medical Education. https://doi.org/10.1186/s12909-019-1917-z
