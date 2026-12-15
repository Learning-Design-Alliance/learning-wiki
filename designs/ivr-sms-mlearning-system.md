---
type: design
id: ivr-sms-mlearning-system
title: IVR mLearning system combining interactive voice response, SMS prompts, and spaced education on simple mobile phones
description: A prototype mLearning system built on open source technologies (FreeSWITCH for voice, Gammu for SMS, Moodle for quiz management) that delivered audio-recorded multiple choice questions and explanations to any type of...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: diedhiou-a-2015
    resource: "https://doi.org/10.9745/GHSP-D-14-00220"
    title: "Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R. (2015). Successful mLearning Pilot in Senegal: Delivering Family Planning Refresher Training Using Interactive Voice Response and SMS. Global Health: Science and Practice. https://doi.org/10.9745/GHSP-D-14-00220"
    author: Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R
---

# IVR mLearning system combining interactive voice response, SMS prompts, and spaced education on simple mobile phones

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A prototype mLearning system built on open source technologies (FreeSWITCH for voice, Gammu for SMS, Moodle for quiz management) that delivered audio-recorded multiple choice questions and explanations to any type of phone. Participants received a daily SMS prompt, texted back when ready, and answered questions via telephone keypad, hearing detailed explanations after each answer. The course used "a spaced-education approach in which questions and detailed explanations are spaced and repeated over time", retiring questions after two correct answers.

## Design Implications

### Context
#### Requirements
- Participants need a simple mobile phone with network reception; the system requires a telephony platform, SMS modem, and quiz management software
- A 3-hour orientation prepared participants to use the system
#### Constraints
- The medium does not permit clinical practice, demonstrations, instructor interaction, or display of images such as diagrams and graphs
- Reliability of cellular networks in remote areas remains a challenge

### Target Learners
- public-sector nurses and midwives in Senegal

### Learning Goals
- management of contraceptive side effects and misconceptions

### Claims
- 

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing its IVR quiz questions and explanations over time with daily SMS prompts, repeating items until they are retired after two correct answers

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Orientation** (prepare): no wiki element named. Attends a 3-hour orientation that prepares participants to use the phone-based system.
2. **Daily SMS prompt** (prompt): no wiki element named. Receives a daily SMS prompt and texts back when ready to start a session.
3. **IVR question answering** (practice): [Practice Testing](../elements/practice-testing.md). Answers audio-recorded multiple choice questions via telephone keypad.
4. **Heard explanations** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Hears detailed explanations after each answer.
5. **Spaced repetition to mastery** (repeat): [Spaced Learning](../elements/spaced-learning.md). Repeats questions and explanations over time, retiring each question after two correct answers.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R. (2015). Successful mLearning Pilot in Senegal: Delivering Family Planning Refresher Training Using Interactive Voice Response and SMS. Global Health: Science and Practice. https://doi.org/10.9745/GHSP-D-14-00220
