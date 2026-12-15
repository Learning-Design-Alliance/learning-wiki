---
type: design
id: uganda-radio-ussd-mobile-learning-course
title: Radio and USSD phone-based mobile learning course on simple machines for out-of-school Ugandan youth
description: A nonprofit-facilitated mobile learning course (August 11 to December 28, 2022, Northern Uganda) teaching out-of-school youth the science of simple machines and engineering mindsets.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: darren-butler-2025
    resource: "https://doi.org/10.1145/3706468.3706505"
    title: "Darren Butler, Conrad Borchers, Michael W. Asher, Yongmin Lee, Sonya Karnataki, Sameeksha Dangi, Samyukta Athreya, John Stamper, Amy Ogan, and Paulo F. Carvalho. 2025. Does the Doer Effect Exist Beyond WEIRD Populations? Toward Analytics in Radio and Phone-Based Learning. In LAK25: The 15th International Learning Analytics and Knowledge Conference (LAK 2025). ACM. https://doi.org/10.1145/3706468.3706505"
    author: Darren Butler, Conrad Borchers, Michael W. Asher, Yongmin Lee, Sonya Karnataki, Sameeksha Dangi, Samyukta Athreya, John Stamper, Amy Ogan, and Paulo F. Carvalho
---

# Radio and USSD phone-based mobile learning course on simple machines for out-of-school Ugandan youth

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 2 studies (1 causal, 1 associational), `q2` · 1 of 2 report an effect size · 2 claims rest on one study

## Description
A nonprofit-facilitated mobile learning course (August 11 to December 28, 2022, Northern Uganda) teaching out-of-school youth the science of simple machines and engineering mindsets. As the article describes it, "Passive learning involves listening to live radio lectures, while active learning involves phone-based multiple-choice quizzes that provide immediate feedback for until learners select the correct answer." Quiz interactions were logged via a USSD text message protocol; each week featured three radio broadcasts and corresponding assessments with 2-4 questions, and learners chose when to engage. The dataset identified 4,135 user profiles, 2,407 enrolled learners, and 332 final exam takers.

## Design Implications

### Context
#### Requirements
- Learners need access to a basic mobile phone with USSD service and reception of community radio broadcasts; the course relies on a database logging USSD interactions.
#### Constraints
- The authors note design and evaluation limitations of basic phones such as screen size, keypad interactions, and cellular service fees, and that multiple broadcasts made it challenging to directly observe when, whether, and which broadcast learners listened to.

### Target Learners
- Out-of-school youth in Northern Uganda who may not have completed secondary education

### Learning Goals
- Science of simple machines
- Engineering mindsets

### Claims

- [Doer Effect Radio Phone Uganda](../claims/doer-effect-radio-phone-uganda.md) [+M]
- [Amount of listening time while active was not significantly related to End-of-Unit exam performance](../claims/listening-time-not-significantly-related-to-exam-score.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Radio lecture** (present content): no wiki element named. Listens to live radio broadcasts teaching the science of simple machines.
2. **USSD quiz** (practice): [Practice Testing](../elements/practice-testing.md). Answers the week's corresponding multiple-choice assessment via the USSD text message protocol.
3. **Feedback loop** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Receives immediate feedback and retries until selecting the correct answer.
4. **Final exam** (certify mastery): [Summative Assessment](../elements/summative-assessment.md). Takes the end-of-course final exam.

## Principles Applied
- [Active Learning](../principles/active-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Darren Butler, Conrad Borchers, Michael W. Asher, Yongmin Lee, Sonya Karnataki, Sameeksha Dangi, Samyukta Athreya, John Stamper, Amy Ogan, and Paulo F. Carvalho. 2025. Does the Doer Effect Exist Beyond WEIRD Populations? Toward Analytics in Radio and Phone-Based Learning. In LAK25: The 15th International Learning Analytics and Knowledge Conference (LAK 2025). ACM. https://doi.org/10.1145/3706468.3706505
