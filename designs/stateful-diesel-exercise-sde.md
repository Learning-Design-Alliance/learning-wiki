---
type: design
id: stateful-diesel-exercise-sde
title: "Stateful Diesel Exercise (SDE): an adaptive gamified thermodynamics exercise on the Diesel cycle"
description: "The SDE is a single extensive Stateful exercise describing the thermodynamics of a four-stroke Diesel engine, built from \"review loops from the prototypal shapes in Fig."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: matti-harjula-2024
    resource: "https://arxiv.org/abs/2403.04424"
    title: "Matti Harjula, Ville Havu, Inkeri Kontro, Kimmo Kulmala, Jarmo Malinen, and Petri Salo. (2024). Student behaviour and engagement with adaptive exercises on a thermodynamics course. A PREPRINT. https://arxiv.org/abs/2403.04424"
    author: Matti Harjula, Ville Havu, Inkeri Kontro, Kimmo Kulmala, Jarmo Malinen, and Petri Salo
---

# Stateful Diesel Exercise (SDE): an adaptive gamified thermodynamics exercise on the Diesel cycle

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The SDE is a single extensive Stateful exercise describing the thermodynamics of a four-stroke Diesel engine, built from "review loops from the prototypal shapes in Fig. 2" only. Its "overall structure of the exercise is linear, but elaborative feedback in the form of hints help the student forward": on a wrong answer the student enters a review loop of MCQs and then retries a modified main scene with the loop's results available. A "simplistic grading logic" awarded one point per successful transition to the C-scenes, six points in total, shown as a cumulative real-time score.

## Design Implications

### Context
#### Requirements
- Elaborative feedback administered after incorrect answers, which the article notes previous studies show is beneficial for learning
#### Constraints
- The article notes the exercise is far too restricted to be regarded as a true e-learning game
- Time-stamp intervals must be interpreted cautiously since presence and focus are unknown

### Target Learners
- first-year university mechanical and civil engineering students in thermodynamics

### Learning Goals
- understanding of the Diesel cycle and thermodynamic processes: adiabatic, isobaric, and isochoric processes, heat, work, and efficiency

### Claims
- 

## Patterns Used
- [Game-Based Mastery Learning](../patterns/game-based-mastery-learning.md): structuring the exercise as attempt-feedback-retry cycles in which a wrong answer on a main scene triggers a review loop of MCQ hints before the student retries a modified scene, with a cumulative point score rewarding successful transitions

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Main scenes** (apply): [Practice](../elements/practice.md). Move through the linear exercise's main scenes, answering questions on the thermodynamics of the four-stroke Diesel cycle.
2. **Review loop** (remediate): [Quizzes](../elements/quizzes.md). After a wrong answer, enter a review loop of multiple-choice questions.
3. **Elaborative hints** (guide): [Provide Feedback](../elements/provide-feedback.md). Receive elaborative feedback in the form of hints that help the student forward.
4. **Modified retry** (reapply): [Reassessment](../elements/reassessment.md). Retry a modified main scene with the review loop's results available.
5. **Score progression** (assess): [Assess performance](../elements/assess-performance.md). Earn one point per successful transition to the C-scenes, shown as a cumulative real-time score.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- [SOM clustering of logged Stateful paths identifies three major student behavioural groups A, B, and C covering 76% of the student population](../claims/som-clustering-three-stateful-student-groups.md) [~M]
## Examples
-

## Key Sources
- Matti Harjula, Ville Havu, Inkeri Kontro, Kimmo Kulmala, Jarmo Malinen, and Petri Salo. (2024). Student behaviour and engagement with adaptive exercises on a thermodynamics course. A PREPRINT. https://arxiv.org/abs/2403.04424
