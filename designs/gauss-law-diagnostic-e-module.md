---
type: design
id: gauss-law-diagnostic-e-module
title: "Diagnostic e-module for Symmetry and Gauss's Law with about 650 tagged True/False questions"
description: "A diagnostic e-module that divides Symmetry and Gauss's Law into concept categories and tests each with randomly drawn True/False questions."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-16
sources:
  - id: mittal-2011
    title: "Mittal, A. K. (2011). Developing a diagnostic e-module for testing conceptual understanding of Symmetry and Gauss's Law."
    author: Mittal, A. K
---

# Diagnostic e-module for Symmetry and Gauss's Law with about 650 tagged True/False questions

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 2 studies (2 design), `q1`–`q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
A diagnostic e-module that divides Symmetry and Gauss's Law into concept categories and tests each with randomly drawn True/False questions. The article states "In our diagnostic module there are about 650 questions with at least 50 questions in each concept category", so repeated attempts present fresh question sets and prevent memorization. Questions are presented one at a time with immediate feedback, and a student must answer all seven drawn questions in a category correctly to be diagnosed as understanding it.

## Design Implications

### Context
#### Requirements
- Each question must be answerable using only the concepts of its one category and tagged to a unique concept category.
- A large question bank per category (at least fifty) so retakes present fresh sets.
#### Constraints
- The module does not directly offer any instruction; it diagnoses deficiencies and directs remediation.

### Target Learners
- undergraduate students in an Electricity and Magnetism course

### Learning Goals
- conceptual understanding of Symmetry and Gauss's Law

### Claims

- [Seven Tf Questions Per Category Guessing Below One Percent](../claims/seven-tf-questions-per-category-guessing-below-one-percent.md) [+M]
- [MCQ format is unsatisfactory for diagnosis because fixed options combine concepts and permit erroneous inferences](../claims/mcq-unsatisfactory-for-diagnosis.md) [+W]
- [Participants found the true/false quizzes relatively easy but the detailed descriptions difficult because they contained many technical words, and sentences were too long](../claims/ebm-elearning-quizzes-easy-explanations-technical-words-difficult.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Category question set** (test): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Works through randomly drawn True/False questions from one concept category.
2. **Answer with immediate feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Answers each question as it is presented and receives immediate feedback.
3. **Mastery diagnosis** (diagnose): [Assess performance](../elements/assess-performance.md). Must answer all seven drawn questions correctly to be diagnosed as understanding the category.
4. **Fresh-set retake** (retry): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Retakes the category with a newly drawn question set until diagnosed as understanding it.
5. **Remediation direction** (remediate): no wiki element named. Is directed to remediation for the deficiencies the module diagnosed.

## Related Designs
- 

## Examples
-

## Key Sources
- Mittal, A. K. (2011). Developing a diagnostic e-module for testing conceptual understanding of Symmetry and Gauss's Law. [doi:10.48550/arxiv.1106.0441](https://doi.org/10.48550/arxiv.1106.0441)
