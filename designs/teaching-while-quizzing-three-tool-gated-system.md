---
type: design
id: teaching-while-quizzing-three-tool-gated-system
title: Three-tool gated quiz system (AMES, CHAGS, QUICK) for large introductory physics courses
description: "The article describes an integrated program of three internet-based \"teaching-while-quizzing\" tools administered in sequence: AMES math quizzes first, then CHAGS homework grading and QUICK chapter quizzes, with \"a stu..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: david-toback-2004
    resource: "http://www.webct.com"
    title: "David Toback, Andreas Mershin, Irina Novikova. (2004). A Program for Integrating Math and Physics Internet-Based Teaching Tools into Large University Physics Courses. http://www.webct.com"
    author: David Toback, Andreas Mershin, Irina Novikova
---

# Three-tool gated quiz system (AMES, CHAGS, QUICK) for large introductory physics courses

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes an integrated program of three internet-based "teaching-while-quizzing" tools administered in sequence: AMES math quizzes first, then CHAGS homework grading and QUICK chapter quizzes, with "a student must get a perfect score on all questions in order to move on" to the next chapter's work. The gating structure forces remediation early and keeps students current. It was designed so instructors can adopt it "with modest effort" in lecture courses of typically 1,500 students per semester.

## Design Implications

### Context
#### Requirements
- Internet delivery system such as WebCT, problem pools, and test-bank items for quiz generation
- students must complete AMES, CHAGS and QUICK to pass the course
#### Constraints
- described for large, traditional, calculus-based lecture courses; the authors note they have not been able to widely implement Interactive Engagement methods

### Target Learners
- first-year engineering students in large university introductory calculus-based physics courses

### Learning Goals
- problem-solving skills including translating physical problems into symbolic variables and equations
- prerequisite mathematics facility
- keeping up with course content

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **AMES math quizzes** (practice prerequisites): [Quizzes](../elements/quizzes.md). Works AMES math quizzes on prerequisite mathematics before any chapter work.
2. **CHAGS homework** (graded homework): no wiki element named. Submits chapter homework for CHAGS to grade.
3. **QUICK chapter quiz** (assess mastery): [Assess performance](../elements/assess-performance.md). Takes the QUICK quiz covering the current chapter's content.
4. **Perfect-score gate** (gate advancement): [Mastery Progression](../elements/mastery-progression.md). Stays on the chapter until every question is perfect, which forces remediation early.

## Related Designs
- 

## Examples
-

## Key Sources
- David Toback, Andreas Mershin, Irina Novikova. (2004). A Program for Integrating Math and Physics Internet-Based Teaching Tools into Large University Physics Courses. http://www.webct.com
