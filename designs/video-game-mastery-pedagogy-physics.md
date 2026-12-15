---
type: design
id: video-game-mastery-pedagogy-physics
title: Video-game model of physics learning based on balancing skill and challenge, clear goals and feedback, and repetition without penalty
description: "The article proposes a pedagogical model that has students work on learning physics the way they work at video games, drawing on the observation that good games \"require focus, a balance of skill level and challenge,..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: david-toback-2004
    resource: "http://faculty.physics.tamu.edu/toback/218/quiz/AMES_Brochure.pdf"
    title: "David Toback, Andreas Mershin, Irina Novikova. (2004). New Pedagogy for Using Internet-Based Teaching Tools in Physics Course. http://faculty.physics.tamu.edu/toback/218/quiz/AMES_Brochure.pdf"
    author: David Toback, Andreas Mershin, Irina Novikova
---

# Video-game model of physics learning based on balancing skill and challenge, clear goals and feedback, and repetition without penalty

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes a pedagogical model that has students work on learning physics the way they work at video games, drawing on the observation that good games "require focus, a balance of skill level and challenge, clear goals and feedback, as well as the opportunity to repeat the task at hand until it is no longer difficult." It is operationalized through three principles: balancing skill level and challenge, providing clear goals and feedback at every stage, and allowing repetition without penalty. In practice this means defining what it means to reach the next level, giving unlimited attempts at a perfect score with slightly changed problems, giving feedback along the way, and rewarding winning with guaranteed high scores and bonus points for on-time 100%.

## Design Implications

### Context
#### Requirements
- Unlimited attempts without penalty, with problems changed slightly on each attempt
- Clear definition of what it means to get to the next level
- Feedback provided along the way
- Guaranteed high scores toward the final grade so that winning is worth the students' time
#### Constraints
- The stringent requirement that every student pass all homework assignments at 100% imposes a restriction on the difficulty level of the problems, as the authors state

### Target Learners
- Undergraduate engineering students in first-year calculus-based introductory physics courses

### Learning Goals
- Mathematical toolkit for physics problems
- Symbolic closed-form problem solving
- Conceptual understanding and problem-solving skills in mechanics and electricity and magnetism

### Claims
- [Ames Completion First Exam Grade Distribution](../claims/ames-completion-first-exam-grade-distribution.md) [~M]
- [Mini Practice Exam Second Exam Grade Distribution](../claims/mini-practice-exam-second-exam-grade-distribution.md) [~M]

## Patterns Used
- [Game-Based Mastery Learning](../patterns/game-based-mastery-learning.md): structuring its physics homework as leveled mastery checks: students get unlimited attempt-feedback-retry cycles on slightly varied problems until they pass at 100%, with clear next-level criteria and grade points paid for accuracy rather than activity

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter a level** (set goals): no wiki element named. The learner starts a level whose success criteria — what it takes to reach the next level — are defined up front.
2. **Attempt the problems** (practice): [Practice](../elements/practice.md). The learner works physics homework problems pitched to keep skill level and challenge in balance.
3. **Read the feedback** (inform): [Provide Feedback](../elements/provide-feedback.md). The learner receives feedback while working, not only at the end.
4. **Retry without penalty** (repeat): [Drill & Practice](../elements/drill-practice.md). The learner re-attempts the task on slightly changed problems, as many times as needed, until it is no longer difficult.
5. **Master and win the level** (certify mastery): no wiki element named. The learner passes the assignment at 100%, advancing to the next level and earning guaranteed high scores plus bonus points for on-time completion.

## Principles Applied
- [Game-based Learning](../principles/game-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- David Toback, Andreas Mershin, Irina Novikova. (2004). New Pedagogy for Using Internet-Based Teaching Tools in Physics Course. http://faculty.physics.tamu.edu/toback/218/quiz/AMES_Brochure.pdf
