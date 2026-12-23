---
type: strategy
id: peer-assessment-autograding-scalable-programming-grading
title: Grade programming assignments by peer assessment plus automated unit testing to learn from peers and scale the course
description: "The course combined two grading channels for online programming assignments: \"programming assignments were graded by peers for sixty percent of the assignment grade; and for the remaining forty percent they were grade..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-17
sources:
  - id: robert-j-brunner-and-edward-j-kim-2016
    resource: "https://arxiv.org/abs/1604.07397"
    title: "Robert J. Brunner and Edward J. Kim. (2016). Teaching Data Science. arXiv preprint. https://arxiv.org/abs/1604.07397"
    author: Robert J. Brunner and Edward J. Kim
---

# Grade programming assignments by peer assessment plus automated unit testing to learn from peers and scale the course

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The course combined two grading channels for online programming assignments: "programming assignments were graded by peers for sixty percent of the assignment grade; and for the remaining forty percent they were graded automatically, except for some problems that were not amenable to unit testing." At least four students were assigned to evaluate each assignment using a rubric covering aspects such as correctness and readability. The authors believe there are "significant benefits to peer assessments, as students can learn from seeing various approaches to the same problem," and that this combination allows the course "to easily be scaled up."

## Design Implications

### Context
#### Requirements
- A grading rubric detailing point allocation across aspects such as correctness and readability
- Template code structured around unit-testable functions so most problems can be autograded
- Assignment of at least four peer evaluators per student's work
#### Constraints
- Some problems, notably a few visualization problems, are not amenable to unit testing and were not autograded

### Target Learners
- Online students without prior programming experience in large or scalable course offerings

### Target Learning Goals
- Programming practice; judging correctness and readability of code; learning from alternative solution approaches

## Claims

- [In a large online class, peer grades correlated highly with staff-assigned grades; in the second iteration 42.9% of students' grades were within 5% and 65.5% within 10% of the staff grade](../claims/peer-grades-correlate-highly-with-staff-grades-mooc.md) [+W]

## Related Strategies

- [Team assignments graded by teachers plus anonymous peer scoring within and across teams](tbl-team-assignments-anonymous-peer-scoring.md)
- [Use LLM grading with an instructor's model answer and rubric for formative assessment of writing in large science classes](llm-formative-grading-model-answer-rubric.md)
- [Combine autograded frequent quizzes with few gradetools-graded open-ended assignments when teaching staff is limited](combine-autograded-quizzes-with-few-open-ended-assignments.md)

## Examples
-

## Key Sources
- Robert J. Brunner and Edward J. Kim. (2016). Teaching Data Science. arXiv preprint. https://arxiv.org/abs/1604.07397
