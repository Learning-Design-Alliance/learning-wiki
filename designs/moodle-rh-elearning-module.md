---
type: design
id: moodle-rh-elearning-module
title: Moodle-based interactive reproductive health e-learning module with lesson quizzes, pre/post module quizzes and online interaction tools
description: An open-source Moodle course covering the Reproductive Health section of the Public Health curriculum, containing four modules (Measurement of health, Maternal health program, Family planning program, Child health car...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: abdelhai-r-2012
    resource: "https://doi.org/10.1186/1472-6920-12-11"
    title: "Abdelhai R, Yassin S, Ahmad MF, Fors UGH. (2012). An e-learning reproductive health module to support improved student learning and interaction: a prospective interventional study at a medical school in Egypt. BMC Medical Education. https://doi.org/10.1186/1472-6920-12-11"
    author: Abdelhai R, Yassin S, Ahmad MF, Fors UGH
---

# Moodle-based interactive reproductive health e-learning module with lesson quizzes, pre/post module quizzes and online interaction tools

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
An open-source Moodle course covering the Reproductive Health section of the Public Health curriculum, containing four modules (Measurement of health, Maternal health program, Family planning program, Child health care) with 45 lessons of about one hour each. Each lesson "is followed by a lesson quiz with multiple choice questions (MCQ) and extended matching questions" and the CMS environment offers "student-student as well as student-teacher communication via a chat room (open 24 hours), forum discussions". Material was based on the required textbook and intended learning outcomes, complemented by new visuals, animations and interactive materials; completion averaged five weeks with facilitators spending 20-25 hours weekly in forums.

## Design Implications

### Context
#### Requirements
- A 70% passing grade on each lesson quiz is required to move to the next lesson
- Course facilitators (two senior and one junior staff) participating about 20-25 hours a week in forums and answering questions
- Deadlines for completion of each module set by course facilitators
#### Constraints
- Modules were written in English; students requested sections in Arabic
- The university provided no computer and internet connection facilities for students, limiting access for non-participants

### Target Learners
- Fourth-year undergraduate medical students in a large-enrollment Public Health course

### Learning Goals
- Reproductive health knowledge: maternal and child health, the family planning program in Egypt, and indicators to measure health

### Claims
- [E Learning Group Higher Knowledge Scores](../claims/e-learning-group-higher-knowledge-scores.md) [+M]
- [E Learning Module Pre Post Quiz Gains](../claims/e-learning-module-pre-post-quiz-gains.md) [+M]
- [E Learning Higher Ceq Good Teaching Goals Workload](../claims/e-learning-higher-ceq-good-teaching-goals-workload.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Module pre-quiz** (diagnose baseline): [Quizzes](../elements/quizzes.md). Takes a pre-module quiz before starting the module's lessons.
2. **Lesson study** (present content): no wiki element named. Works through the hour-long Moodle lesson built from the required textbook with visuals, animations and interactive materials.
3. **Lesson quiz gate** (check mastery): [Assess performance](../elements/assess-performance.md). Scores at least 70% on the lesson quiz of MCQs and extended matching questions to unlock the next lesson.
4. **Chat and forum interaction** (discuss online): [Peer Interaction](../elements/peer-interaction.md). Talks with fellow students and facilitators in the 24-hour chat room and forum discussions while facilitators answer questions.
5. **Module post-quiz** (measure gains): [Summative Assessment](../elements/summative-assessment.md). Completes the post-module quiz by the facilitator-set deadline for finishing the module.

## Related Designs

- [Interactive COPD e-learning module with virtual patient, quizzes, and interactive interfaces (iSpring Suite on Moodle)](interactive-copd-elearning-module-ispring-lmmu.md)

## Examples
-

## Key Sources
- Abdelhai R, Yassin S, Ahmad MF, Fors UGH. (2012). An e-learning reproductive health module to support improved student learning and interaction: a prospective interventional study at a medical school in Egypt. BMC Medical Education. https://doi.org/10.1186/1472-6920-12-11
