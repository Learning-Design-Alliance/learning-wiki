---
type: design
id: rpbl-random-group-problem-based-learning
title: "Random Problem-Based Learning: random teams solving randomly selected problems within a blended lecture-plus-PBL course"
description: RPBL is a course-level learning management system for Vector Dynamics that blends traditional lecturing with PBL.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: luciano-fleischfresser-2013
    title: Luciano Fleischfresser. (2013). Random Group Problem-Based Learning in Engineering Dynamics.
    author: Luciano Fleischfresser
---

# Random Problem-Based Learning: random teams solving randomly selected problems within a blended lecture-plus-PBL course

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
RPBL is a course-level learning management system for Vector Dynamics that blends traditional lecturing with PBL. Its defining feature is that "a random selection of 3-4 students to form teams to solve a randomly selected problem during examinations" occurs on exam day, with desks rearranged as learning centers. Student polls rate problem difficulty, and teams present problems orally at semester's end.

## Design Implications

### Context
#### Requirements
- A problem set with exercises rated by difficulty (easy, intermediate, hard) and enough exercises per set to attain perceived fairness across students
#### Constraints
- Students expressed discomfort with random group selection and prefer choosing their own teammates

### Target Learners
- sophomore non-mechanical engineering majors in a Vector Dynamics course

### Learning Goals
- rigid-body dynamics problem-solving skills
- peer cooperative learning

### Claims
- 

## Patterns Used
- [Direct Problem-Based Learning (DPBL)](../patterns/direct-problem-based-learning.md): The course interleaves traditional lecturing (direct teaching of Vector Dynamics content) with small-group problem-solving on selected problems, so instruction precedes and supports application rather than replacing it

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lecture** (instruct): no wiki element named. Receive direct teaching of Vector Dynamics content before applying it.
2. **Random teaming** (group): no wiki element named. Are randomly selected into teams of 3-4 students on exam day.
3. **Team problem-solving** (apply): [Collaborative Problem-Solving](../elements/collaborative-problem-solving.md). Solve a randomly selected problem together at desk-arranged learning centers.
4. **Difficulty polling** (assess): no wiki element named. Rate the difficulty of problems through student polls.
5. **Oral presentation** (present): no wiki element named. Present their problems orally at the end of the semester.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Luciano Fleischfresser. (2013). Random Group Problem-Based Learning in Engineering Dynamics.
