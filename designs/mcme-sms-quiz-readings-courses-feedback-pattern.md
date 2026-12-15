---
type: design
id: mcme-sms-quiz-readings-courses-feedback-pattern
title: "mCME intervention pattern: daily SMS quiz plus linked readings, online courses, and individual and peer performance feedback"
description: "The mCME V.2.0 intervention combined four components delivered by mobile phone: \"a daily multiple-choice quiz question pertaining to a specific module within the Hanoi Medical University (HMU) online courses, daily li..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-02
sources:
  - id: anna-larson-williams-2019
    resource: "https://doi.org/10.2196/12058"
    title: "Anna Larson Williams, Andrew Hawkins, Lora Sabin, Nafisa Halim, Bao Le Ngoc, Viet Ha Nguyen, Tam Nguyen, Rachael Bonawitz, Christopher Gill. (2019). Motivating HIV Providers in Vietnam to Learn: A Mixed-Methods Analysis of a Mobile Health Continuing Medical Education Intervention. JMIR Medical Education. https://doi.org/10.2196/12058"
    author: Anna Larson Williams, Andrew Hawkins, Lora Sabin, Nafisa Halim, Bao Le Ngoc, Viet Ha Nguyen, Tam Nguyen, Rachael Bonawitz, Christopher Gill
---

# mCME intervention pattern: daily SMS quiz plus linked readings, online courses, and individual and peer performance feedback

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The mCME V.2.0 intervention combined four components delivered by mobile phone: "a daily multiple-choice quiz question pertaining to a specific module within the Hanoi Medical University (HMU) online courses, daily linked readings to additional information, regular reminders to access the HMU online courses, and feedback on their individual performance versus their peers’ performance." The authors found it was "the unique combination of these multiple components" — cues to action plus links to self-study resources — that appealed to participants; when asked which component was most useful, nearly half chose all three rather than one. The pattern is framed as a behavior change intervention rather than a knowledge transfer intervention.

## Design Implications

### Context
#### Requirements
- Requires SMS infrastructure, vetted linked readings and online courses aligned to quiz topics, and a mechanism for individual and peer-comparative performance feedback
#### Constraints
- Control group received courses and nonmedical messages only; the article notes content without practical training is not sufficient for health professionals, and HMU course quality, format, and loading time limited use

### Target Learners
- HIV clinicians and community-based health providers in low- and middle-income countries

### Learning Goals
- Improved medical knowledge, self-study behaviors, and continuing medical education engagement

### Claims
- [Sms Daily Quizzes Motivate Cme Study](../claims/sms-daily-quizzes-motivate-cme-study.md) [+M]
- [Daily Readings Low Utilization 18 Percent](../claims/daily-readings-low-utilization-18-percent.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Daily SMS quiz** (Prompt retrieval): [Quizzes](../elements/quizzes.md). Answer a daily multiple-choice quiz question tied to a specific module of the HMU online courses.
2. **Linked readings** (Extend information): [Assigned Readings](../elements/assigned-readings.md). Read daily linked readings providing additional information on the quiz topic.
3. **Course reminders** (Direct to study): no wiki element named. Receive regular reminders to access the HMU online courses for self-study.
4. **Performance feedback** (Compare performance): [Provide Feedback](../elements/provide-feedback.md). Receive feedback comparing their individual performance against their peers' performance.

## Related Designs
- 

## Examples
-

## Key Sources
- Anna Larson Williams, Andrew Hawkins, Lora Sabin, Nafisa Halim, Bao Le Ngoc, Viet Ha Nguyen, Tam Nguyen, Rachael Bonawitz, Christopher Gill. (2019). Motivating HIV Providers in Vietnam to Learn: A Mixed-Methods Analysis of a Mobile Health Continuing Medical Education Intervention. JMIR Medical Education. https://doi.org/10.2196/12058
