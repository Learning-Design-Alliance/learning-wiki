---
type: design
id: mbcl-deep-learning-triangle
title: "MBCL deep learning triangle: visible thinking enables timely instructor advice that promotes additional cooperative study toward deep learning"
description: "The authors propose an MBCL deep learning model in which students' cooperative study progress is visible in real time on LiveBoard electronic whiteboards, the instructor captures that visible thinking and advises stud..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: zhou-c-2021
    resource: "https://doi.org/10.1002/bmb.21496"
    title: "Zhou C, Lewis M. (2021). A mobile technology‐based cooperative learning platform for undergraduate biology courses in common college classrooms. Biochem Mol Biol Educ. https://doi.org/10.1002/bmb.21496"
    author: Zhou C, Lewis M
---

# MBCL deep learning triangle: visible thinking enables timely instructor advice that promotes additional cooperative study toward deep learning

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The authors propose an MBCL deep learning model in which students' cooperative study progress is visible in real time on LiveBoard electronic whiteboards, the instructor captures that visible thinking and advises students instantly, and students then engage in additional cooperative study to achieve deep learning in knowledge integration and synthesis. The article states that "Visible thinking has been recognized as one of the critical requirements for effective, scaffolded knowledge integration," positioning the model as coherent with existing findings. The cycle "dynamically integrates students and the instructor toward an instructor‐guided in‐depth learning process" (Figure 7).

## Design Implications

### Context
#### Requirements
- A shared, instantly updated electronic whiteboard so student study progress is visible to the instructor in real time
- An instructor who monitors the shared whiteboards and provides timely, insightful advice without giving expected answers
#### Constraints
- Presented as a proposed model in a proof-of-principle study, not independently tested as a mechanism

### Target Learners
- undergraduate biology students in regular college classrooms

### Learning Goals
- knowledge integration
- knowledge synthesis
- deep learning

### Claims

- [Mbcl Groups Outperform Conventional Method Cooperative Learning](../claims/mbcl-groups-outperform-conventional-method-cooperative-learning.md) [+M]
- [Mbcl Table Grades Increase Over Semester](../claims/mbcl-table-grades-increase-over-semester.md) [+M]
- [Students approved the MBCL platform, with survey mean scores ranging from 3.47 to 4.17 on a 5-point Likert scale](../claims/mbcl-student-approval-survey.md) [+W]

## Patterns Used
- [Just-in-Time Teaching Feedback Loop](../patterns/just-in-time-teaching-feedback-loop.md): the design runs the feedback loop in real time: students' cooperative study progress on shared whiteboards surfaces their thinking, the instructor reviews it instantly to diagnose difficulties and give targeted advice, and students then do additional cooperative study that revisits and applies the ideas

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Visible cooperative study** (surface thinking): [Virtual Whiteboards](../elements/virtual-whiteboards.md). Students study cooperatively with their progress visible in real time on shared LiveBoard electronic whiteboards.
2. **Instructor advice** (advise instantly): [Provide guidance](../elements/provide-guidance.md). The instructor monitors the shared whiteboards, captures the visible thinking, and gives timely advice without giving expected answers.
3. **Additional cooperative study** (deepen learning): no wiki element named. Students do further cooperative study that revisits and applies the ideas toward knowledge integration and synthesis.

## Related Designs

- [MBCL platform: iPad, Apple Pencil, LiveBoard, Google Forms, Google Drive, and Blackboard for in-class cooperative learning](mbcl-platform.md)

## Examples
-

## Key Sources
- Zhou C, Lewis M. (2021). A mobile technology‐based cooperative learning platform for undergraduate biology courses in common college classrooms. Biochem Mol Biol Educ. https://doi.org/10.1002/bmb.21496
