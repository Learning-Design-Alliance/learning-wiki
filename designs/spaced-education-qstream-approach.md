---
type: design
id: spaced-education-qstream-approach
title: "Spaced education: content spaced out and repeated over time as questions with detailed explanations"
description: "The article defines spaced education as \"an approach to distance learning in which content is spaced out and repeated over time in the form of multiple choice questions and detailed explanations\"."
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

# Spaced education: content spaced out and repeated over time as questions with detailed explanations

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article defines spaced education as "an approach to distance learning in which content is spaced out and repeated over time in the form of multiple choice questions and detailed explanations". Spacing and the testing effects inherent in the approach have been found, citing prior randomized trials, to increase retention of clinical knowledge and skills. The Senegal pilot operationalized this with 20 questions answered up to 4 per day, repeated until answered correctly twice, then retired.

## Design Implications

### Context
#### Requirements
- Material must be delivered over time; the authors caution that substantially shortening the course may not yield the same knowledge improvements
#### Constraints
- Optimal course duration and question count may vary by content and learner preferences; 55% of pilot participants found the 8-week duration too long

### Target Learners
- health workers in low-resource settings

### Learning Goals
- retention of clinical knowledge through repeated testing

### Claims
- 

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing clinical-knowledge questions across an 8-week schedule, repeating each item over time until answered correctly twice

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Receive spaced questions** (deliver): [Spaced Learning](../elements/spaced-learning.md). Receives clinical-knowledge questions distributed across an 8-week schedule rather than massed together.
2. **Answer daily questions** (retrieve): [Practice Testing](../elements/practice-testing.md). Answers up to 4 multiple-choice questions per day.
3. **Read explanations** (feedback): [Provide Feedback](../elements/provide-feedback.md). Reads the detailed explanation that follows each question.
4. **Repeat until mastered** (repeat): [Continuous Review](../elements/continuous-review.md). Repeats each question until answering it correctly twice, after which it is retired.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R. (2015). Successful mLearning Pilot in Senegal: Delivering Family Planning Refresher Training Using Interactive Voice Response and SMS. Global Health: Science and Practice. https://doi.org/10.9745/GHSP-D-14-00220
