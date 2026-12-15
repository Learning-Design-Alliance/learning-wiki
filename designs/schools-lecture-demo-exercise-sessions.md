---
type: design
id: schools-lecture-demo-exercise-sessions
title: "Schools: interactive lecture-demonstration-exercise sessions embedded in the project timeline"
description: "Schools are the article's format for teaching base qualifications within the project."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: tobias-geger-2026
    resource: "https://arxiv.org/abs/2603.14529"
    title: "Tobias Geger, Dominique Briechle and Andreas Rausch. (2026). Bots and Blocks: Presenting a project-based approach for robotics education. https://arxiv.org/abs/2603.14529"
    author: Tobias Geger, Dominique Briechle and Andreas Rausch
---

# Schools: interactive lecture-demonstration-exercise sessions embedded in the project timeline

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Schools are the article's format for teaching base qualifications within the project. "Each school covers a different topic and always begins with a short lecture of around sixty minutes." After a live demonstration by a supervisor, students work on a matching exercise with instructor support, then present, reflect on and discuss results in the plenum, with critical parts addressed explicitly. Some schools are followed by tasks that feed the next session or an intermediate exam. In the robotics project, schools covered ROS/ROS2 and object detection with YOLO.

## Design Implications

### Context
#### Requirements
- A supervisor who gives a live demonstration of a minimal working example
- Exercises matched to the demonstrated concepts and plenum discussion of student results
#### Constraints
- School time is front-loaded: the first two weeks are reserved for schools, and school time decreases from weeks three to six as project work takes over

### Target Learners
- undergraduate project-team students in a robotics-focused computer science course

### Learning Goals
- base qualifications such as ROS programming, node and interface creation, and object detection with YOLO

### Claims

- [High school students report they learn best through interactive, hands-on projects, real-world applications, and discussions rather than lectures, note-taking, and worksheets](../claims/students-report-hands-on-learning-most-effective.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Opening lecture** (present): [Lectures](../elements/lectures.md). Opens each school with a roughly sixty-minute lecture on its topic.
2. **Live demonstration** (model): [Demonstration](../elements/demonstration.md). A supervisor demonstrates a minimal working example of the topic.
3. **Matching exercise** (practice): [Guided Practice](../elements/guided-practice.md). Students work on an exercise matched to the demonstrated concepts with instructor support.
4. **Plenum discussion** (discuss): [Class Discussion](../elements/class-discussion.md). Students present, reflect on and discuss their results in the plenum while critical parts are addressed explicitly.
5. **Follow-up tasks** (extend): [Practice](../elements/practice.md). Some schools assign tasks afterward that feed the next session or an intermediate exam.

## Related Designs
- 

## Examples
-

## Key Sources
- Tobias Geger, Dominique Briechle and Andreas Rausch. (2026). Bots and Blocks: Presenting a project-based approach for robotics education. https://arxiv.org/abs/2603.14529
