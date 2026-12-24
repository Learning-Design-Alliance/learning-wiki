---
type: design
id: four-stage-flipped-classroom-blended-edu-model
title: Four-stage flipped classroom model implemented through the Blended Edu platform
description: The article structures its blended intervention around a four-stage flipped classroom model.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: balganova-m-2026
    resource: "https://doi.org/10.3389/feduc.2026.1737786"
    title: "Balganova M, Adylbekova E, Baimakhanova G, Tuleyeva K, Myrzakhmetova B, Bulbul HI and Suleimenova L (2026) Enhancing professional competencies of pre-service computer science teachers through blended learning: a quantitative study. Front. Educ. 11:1737786. https://doi.org/10.3389/feduc.2026.1737786"
    author: Balganova M, Adylbekova E, Baimakhanova G, Tuleyeva K, Myrzakhmetova B, Bulbul HI and Suleimenova L
---

# Four-stage flipped classroom model implemented through the Blended Edu platform

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article structures its blended intervention around a four-stage flipped classroom model. The article states that "Training according to the "Flipped Classroom" model consists of 4 stages": Stage 1, preliminary preparation, where students receive basic theoretical materials online via the Blended edu platform and prepare questions in advance; Stage 2, discussion and practice in the auditorium, where students apply knowledge through group work and discussion; Stage 3, practical task performance, where students consolidate knowledge through tests and tasks with automated assessment that develops self-assessment skills; and Stage 4, final analysis and reflection, where students analyze their work, understand mistakes, and receive individual teacher advice via the feedback system. The model is implemented in web-programming teacher-education courses.

## Design Implications

### Context
#### Requirements
- The Blended Edu platform hosting video lectures, interactive tasks, automated assessment, and a feedback system
- Teacher organization of classroom discussion, practice, and reflection stages
#### Constraints
- Implemented in the subjects Fundamentals of Web Programming and Electronic Learning on the Web Platform within a teacher-education programme in Kazakhstan

### Target Learners
- Pre-service computer science teachers in higher education

### Learning Goals
- Understanding of theoretical material in web programming
- Applied practice and self-assessment of programming tasks
- Preparation for and reflection on classroom learning

### Claims
- 

## Patterns Used
- [Blended Learning](../patterns/blended-learning.md): splits the four-stage sequence across modes by what each does best: basic theory is delivered online via the Blended Edu platform before class, in-person auditorium time is devoted to group discussion and practice, and automated assessment plus individual teacher feedback online support consolidation, self-assessment and reflection

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Preliminary preparation** (pre-class preparation): [Pre-Seminar Preparation](../elements/pre-seminar-preparation.md). Students receive basic theoretical materials online via the Blended Edu platform and prepare questions in advance.
2. **Discussion and practice in the auditorium** (application): [In-Class Activities](../elements/in-class-activities.md). Students apply knowledge through group work and discussion.
3. **Practical task performance** (consolidation): [Assess performance](../elements/assess-performance.md). Students consolidate knowledge through tests and tasks with automated assessment that develops self-assessment skills.
4. **Final analysis and reflection** (reflection): [Provide Feedback](../elements/provide-feedback.md). Students analyze their work, understand mistakes, and receive individual teacher advice via the feedback system.

## Principles Applied
- [Flipped Learning](../principles/flipped-learning.md)

## Related Designs
- [Blended Edu Five Effective Use Methods Strategy](../strategies/blended-edu-five-effective-use-methods-strategy.md)

## Examples
-

## Key Sources
- Balganova M, Adylbekova E, Baimakhanova G, Tuleyeva K, Myrzakhmetova B, Bulbul HI and Suleimenova L (2026) Enhancing professional competencies of pre-service computer science teachers through blended learning: a quantitative study. Front. Educ. 11:1737786. https://doi.org/10.3389/feduc.2026.1737786
