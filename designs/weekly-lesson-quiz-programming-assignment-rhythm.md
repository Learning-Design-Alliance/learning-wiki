---
type: design
id: weekly-lesson-quiz-programming-assignment-rhythm
title: "Weekly online-course rhythm: introduction video, three lessons with required and optional readings, ten-question lesson assessments, a forty-question weekly quiz, and a programming assignment in Jupyter notebook templates"
description: "This pattern organizes an online course into a repeated weekly cycle: \"each week began with an introduction video\" summarizing topics and demonstrating example code, \"Each week’s material was organized into three less..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: robert-j-brunner-and-edward-j-kim-2016
    resource: "https://arxiv.org/abs/1604.07397"
    title: "Robert J. Brunner and Edward J. Kim. (2016). Teaching Data Science. arXiv preprint. https://arxiv.org/abs/1604.07397"
    author: Robert J. Brunner and Edward J. Kim
---

# Weekly online-course rhythm: introduction video, three lessons with required and optional readings, ten-question lesson assessments, a forty-question weekly quiz, and a programming assignment in Jupyter notebook templates

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
This pattern organizes an online course into a repeated weekly cycle: "each week began with an introduction video" summarizing topics and demonstrating example code, "Each week’s material was organized into three lessons" with required and optional readings, each lesson ending in a "short lesson assessment with ten multiple-choice questions," and a "comprehensive quiz with forty multiple-choice questions" at week's end. Programming assignments in weeks two through fourteen used Jupyter notebook templates, and no midterm or final exam was given. The pattern was used in the fifteen-week Introduction to Data Science course.

## Design Implications

### Context
#### Requirements
- Delivered fully online via a course platform (Moodle) plus GitHub-hosted notebooks so materials, communication and submission are all online
- Reading lists and short assessments available for each of the three weekly lessons
#### Constraints
- The authors report there was no midterm or final exam in this course; difficulty and workload consistency across assembled sources was hard to maintain

### Target Learners
- Undergraduate and graduate students with no assumed programming experience across diverse disciplines

### Learning Goals
- Broad exposure to data science topics: data, storage, visualization, probability and statistics, cloud and high-performance computing

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introduction video** (Orient): [Pre-Class Video/Lecture](../elements/pre-class-videolecture.md). Watch a weekly introduction video summarizing the topics and demonstrating example code.
2. **Lessons and readings** (Instruct): [Assigned Readings](../elements/assigned-readings.md). Work through the week's three lessons with their required and optional readings.
3. **Lesson assessment** (Check): [Quizzes](../elements/quizzes.md). Complete a short ten-question multiple-choice assessment at the end of each lesson.
4. **Weekly quiz** (Assess): no wiki element named. Take the comprehensive forty-question multiple-choice quiz at week's end.
5. **Programming assignment** (Apply): [Submission](../elements/submission.md). Complete the weekly programming assignment in the Jupyter notebook template and submit it online.

## Related Designs
- 

## Examples
-

## Key Sources
- Robert J. Brunner and Edward J. Kim. (2016). Teaching Data Science. arXiv preprint. https://arxiv.org/abs/1604.07397
