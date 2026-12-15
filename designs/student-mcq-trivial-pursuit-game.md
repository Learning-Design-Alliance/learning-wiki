---
type: design
id: student-mcq-trivial-pursuit-game
title: Hybrid Trivial-Pursuit/Millionaire game played on a repository of instructor-reviewed student-generated MCQs
description: A classroom knowledge game in which teams answer multiple-choice questions drawn from a repository of student-authored, instructor-reviewed MCQs on a Trivial Pursuit board.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: enrique-abad-2019
    resource: "https://arxiv.org/abs/1501.06439v3"
    title: "Enrique Abad, Pilar Suárez, Julia Gil. (2019). A game-based educational method relying on student-generated questions. https://arxiv.org/abs/1501.06439v3"
    author: Enrique Abad, Pilar Suárez, Julia Gil
---

# Hybrid Trivial-Pursuit/Millionaire game played on a repository of instructor-reviewed student-generated MCQs

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A classroom knowledge game in which teams answer multiple-choice questions drawn from a repository of student-authored, instructor-reviewed MCQs on a Trivial Pursuit board. "The game was played on a Trivial Pursuit board, each color of the spaces in the wheel-like track corresponding to a diﬀerent course chapter." Each MCQ had one correct answer and three distractors, Millionaire-style; teams of two or three competed, with a five-correct-answers-in-a-row limit and a pseudorandom question draw.

## Design Implications

### Context
#### Requirements
- The instructor must first review student-generated MCQs, discard unsuitable ones and amend potentially suitable ones, then make the repository and answer key available to students before playing
#### Constraints
- With limited human resources the method can only be applied to small groups of students, because it requires comprehensive revision of a large number of questions; the class game was limited to two hours, with a wedge-count tie-breaking rule

### Target Learners
- 2nd-year Telematics Engineering undergraduates in higher education

### Learning Goals
- revising course content across all chapters in preparation for the exam MCQ test
- stimulating social interaction in the classroom and enhancing motivation

### Claims
- [Student Mcq Repository Quality](../claims/student-mcq-repository-quality.md) [+M]
- [Survey Positive Attitudes Mcq Authoring](../claims/survey-positive-attitudes-mcq-authoring.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Question bank access** (prepare): no wiki element named. Receive the instructor-reviewed repository of student-generated MCQs and its answer key before playing.
2. **Team up** (organize): no wiki element named. Compete in teams of two or three.
3. **Answer drawn MCQs** (retrieve): [Multiple-choice retrieval practice questions with competitive alternatives](../elements/multiple-choice-retrieval-questions-with-competitive-alternatives.md). Answer pseudorandomly drawn questions by picking the one correct answer among three distractors, Millionaire-style.
4. **Race the board** (progress): no wiki element named. Advance along Trivial Pursuit spaces whose colors correspond to course chapters under a five-correct-answers-in-a-row limit.
5. **Tie-break** (conclude): no wiki element named. Settle ties by wedge count when the two-hour game ends.

## Related Designs
- 

## Examples
-

## Key Sources
- Enrique Abad, Pilar Suárez, Julia Gil. (2019). A game-based educational method relying on student-generated questions. https://arxiv.org/abs/1501.06439v3
