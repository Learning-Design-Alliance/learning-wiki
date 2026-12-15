---
type: design
id: 802x-first-edx-physics-mooc
title: "8.02x: MITx's first introductory physics MOOC on the edX platform (Spring 2013)"
description: "8.02x is a Massive Open Online Course offered through edX in Spring 2013, centered on recorded video lectures of MIT's Introductory Physics II broken into roughly 5-10 segments with interspersed machine-graded multipl..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: saif-rayyan-2013
    resource: "https://arxiv.org/abs/1310.3173"
    title: "Saif Rayyan, Daniel T. Seaton, John Belcher, David E. Pritchard, Isaac Chuang. (2013). Participation And performance In 8.02x Electricity And Magnetism: The First Physics MOOC From MITx. arXiv. https://arxiv.org/abs/1310.3173"
    author: Saif Rayyan, Daniel T. Seaton, John Belcher, David E. Pritchard, Isaac Chuang
---

# 8.02x: MITx's first introductory physics MOOC on the edX platform (Spring 2013)

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
8.02x is a Massive Open Online Course offered through edX in Spring 2013, centered on recorded video lectures of MIT's Introductory Physics II broken into roughly 5-10 segments with interspersed machine-graded multiple choice questions. Other components include "machine graded weekly homework sets", TEAL simulations with concept questions, videotaped problem solving sessions, an e-Textbook, three midterm exams and a final exam, and a threaded discussion board. Certification is granted for scores greater than 60%.

## Design Implications

### Context
#### Requirements
- Certification requires scores greater than 60%
#### Constraints
- The course ran for 16 weeks from February 2013 to June 2013, equivalent in length to a semester long course at MIT

### Target Learners
- Worldwide adult learners of introductory physics, including college-aged students and advanced degree holders

### Learning Goals
- Introductory electricity and magnetism (Introductory Physics II)

### Claims
- 802X Enrollment 43758 84 Percent Male [+M]

## Patterns Used
- [Interactive Video Lecture](../patterns/interactive-video-lecture.md): delivering the electricity-and-magnetism lectures as 5-10 minute recorded segments interrupted by machine-graded multiple-choice questions, with weekly homework sets as the follow-up application

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch lecture segments** (instruct): [Pre-Class Video/Lecture](../elements/pre-class-videolecture.md). Watch recorded Introductory Physics II lectures delivered as short recorded segments.
2. **Answer embedded questions** (check): [Quizzes](../elements/quizzes.md). Answer machine-graded multiple choice questions interspersed within the lecture segments.
3. **Study the e-Textbook** (read): [Assigned Readings](../elements/assigned-readings.md). Read the course e-Textbook to build on the lecture content.
4. **Explore TEAL simulations** (explore): [Simulation](../elements/simulation.md). Interact with TEAL simulations and answer their concept questions.
5. **Watch problem-solving sessions** (model): [Demonstration](../elements/demonstration.md). Observe experts solving problems in videotaped problem solving sessions.
6. **Complete weekly homework** (apply): [Assess performance](../elements/assess-performance.md). Work through machine-graded weekly homework sets as follow-up application of the lectures.
7. **Take exams** (certify): [Summative Assessment](../elements/summative-assessment.md). Sit three midterm exams and a final exam, scoring above 60% to earn certification.
8. **Discuss on the board** (discuss): [Class Discussion](../elements/class-discussion.md). Converse with other learners on the course's threaded discussion board.

## Related Designs
- 

## Examples
-

## Key Sources
- Saif Rayyan, Daniel T. Seaton, John Belcher, David E. Pritchard, Isaac Chuang. (2013). Participation And performance In 8.02x Electricity And Magnetism: The First Physics MOOC From MITx. arXiv. https://arxiv.org/abs/1310.3173
