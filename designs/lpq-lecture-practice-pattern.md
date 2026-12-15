---
type: design
id: lpq-lecture-practice-pattern
title: "LPQ lecture practice: pre-study videos with unanswered quizzes plus 2-3 in-lecture polls every 15-20 minutes with live explanations"
description: "This lesson-level practice sends students pre-recorded videos and slides with quizzes (without answers) before each lecture for pre-study, then, as the article reports, \"During the lectures, 2-3 LPQs were conducted ev..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: xingyu-zhao-2023
    resource: "https://arxiv.org/abs/2309.12335"
    title: "Xingyu Zhao. (2023). The Impact of Live Polling Quizzes on Student Engagement and Performance in Computer Science Lectures. arXiv preprint arXiv:2309.12335. https://arxiv.org/abs/2309.12335"
    author: Xingyu Zhao
---

# LPQ lecture practice: pre-study videos with unanswered quizzes plus 2-3 in-lecture polls every 15-20 minutes with live explanations

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This lesson-level practice sends students pre-recorded videos and slides with quizzes (without answers) before each lecture for pre-study, then, as the article reports, "During the lectures, 2-3 LPQs were conducted every 15-20 minutes followed by live explanations and discussions of the answers". The LPQ questions are fact-based and formally defined with clear answers, rather than open-ended or opinion-based.

## Design Implications

### Context
#### Requirements
- A web-based live polling tool and devices for students to respond during lectures
- Pre-recorded videos and slides with the quizzes distributed before each lecture for pre-study
#### Constraints
- Only one polling software (itempool.com) was studied
- Questions were fact-based with clear answers rather than open-ended or opinion-based

### Target Learners
- final-year undergraduate Computer Science students

### Learning Goals
- checking understanding of factual lecture content
- real-time feedback to adjust teaching
- student engagement during lectures

### Claims
- [Lpq Aided Lecture Comprehension](../claims/lpq-aided-lecture-comprehension.md) [+M]
- [Lpq Kept Students Engaged Motivated](../claims/lpq-kept-students-engaged-motivated.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-study videos** (Deliver content): [Pre-Class Video/Lecture](../elements/pre-class-videolecture.md). Students watch pre-recorded videos and review slides before each lecture to pre-study the material.
2. **Unanswered pre-lecture quizzes** (Prime and probe): [Quizzes](../elements/quizzes.md). Students attempt quizzes distributed with the pre-study materials that deliberately give no answers.
3. **In-lecture LPQ polls** (Check understanding): [Formative Assessment](../elements/formative-assessment.md). Students answer fact-based LPQ questions via live polling every 15-20 minutes during the lecture.
4. **Live explanations and discussion** (Give feedback): [Provide Feedback](../elements/provide-feedback.md). The instructor follows each poll with live explanations and discussions of the answers.

## Related Designs
- 

## Examples
-

## Key Sources
- Xingyu Zhao. (2023). The Impact of Live Polling Quizzes on Student Engagement and Performance in Computer Science Lectures. arXiv preprint arXiv:2309.12335. https://arxiv.org/abs/2309.12335
