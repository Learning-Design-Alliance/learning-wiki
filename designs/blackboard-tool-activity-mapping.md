---
type: design
id: blackboard-tool-activity-mapping
title: Mapped set of Blackboard tools (Syllabus, Content, Calendar, Self Test, Quiz, Drop Box) each tied to specific student learning activities
description: The article enumerates a set of Blackboard tools and maps each to the student learning activities it supports, presented in Table 1.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-16
sources:
  - id: hao-shi-2010
    resource: "https://doi.org/10.5121/ijmit.2010.2202"
    title: "Hao Shi. (2010). Redesigning a Software Development Course for Student-Centred e-Learning Using Blackboard. International Journal of Machine Intelligence and Information Technology. https://doi.org/10.5121/ijmit.2010.2202"
    author: Hao Shi
---

# Mapped set of Blackboard tools (Syllabus, Content, Calendar, Self Test, Quiz, Drop Box) each tied to specific student learning activities

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article enumerates a set of Blackboard tools and maps each to the student learning activities it supports, presented in Table 1. It states: "Blackboard tools, such as Syllabus, Course Content, Calendar, Self Test, Quiz and Assignments, are used to support different e-Learning activities as listed in Table 1." For example, self-test questions per module "test the knowledge and learning objectives for that module and provide immediate feedback", the Quiz tool automates marking of multiple-choice formal assessment, and the Drop Box handles electronic submission of assignments and the final project.

## Design Implications

### Context
#### Requirements
- Module-level practice questions aligned with each module's knowledge and learning objectives
- Laboratory-hour scheduling for quizzes to enable automated multiple-choice marking and immediate feedback
#### Constraints
- Tool descriptions reflect the Blackboard Learning System functionality available to the author in 2010

### Target Learners
- Undergraduate computing students studying in mixed mode across multiple campuses

### Learning Goals
- Self-evaluation and self-review with instant feedback
- Meeting assessment deadlines through planning tools
- Formal module-level assessment

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Orient to the course** (orientation): no wiki element named. Use the Syllabus and Course Content tools that support the module's e-Learning activities.
2. **Plan deadlines** (planning): no wiki element named. Track assessment deadlines with the Calendar planning tool.
3. **Module self-test** (practice): no wiki element named. Answer module-level practice questions that test the module's knowledge and learning objectives with immediate feedback.
4. **Formal quiz** (assessment): [Assess performance](../elements/assess-performance.md). Sit scheduled multiple-choice quizzes that are automatically marked as formal module assessment.
5. **Submit coursework** (submission): [Submission](../elements/submission.md). Hand in assignments and the final project electronically through the Drop Box.

## Related Designs

- [Mapping an online tutoring environment onto Bandura's four requirements](esylvan-mapping-to-bandura-requirements.md)

## Examples
-

## Key Sources
- Hao Shi. (2010). Redesigning a Software Development Course for Student-Centred e-Learning Using Blackboard. International Journal of Machine Intelligence and Information Technology. https://doi.org/10.5121/ijmit.2010.2202
