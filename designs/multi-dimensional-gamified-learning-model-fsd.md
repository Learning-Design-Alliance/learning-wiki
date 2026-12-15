---
type: design
id: multi-dimensional-gamified-learning-model-fsd
title: Multi-dimensional gamified learning model combining instructor feedback, scored quizzes, and live coding
description: "The article's learning model integrates three interlocking game-based components: Kahoot!"
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-02
sources:
  - id: fotaris-p-2016
    title: "Fotaris P, Mastoras T, Leinfellner R and Rosunally Y. (2016). Climbing Up the Leaderboard: An Empirical Study of Applying Gamification Techniques to a Computer Programming Class. The Electronic Journal of e-Learning Volume 14 Issue 2, pp94-110. www.ejel.org"
    author: Fotaris P, Mastoras T, Leinfellner R and Rosunally Y
---

# Multi-dimensional gamified learning model combining instructor feedback, scored quizzes, and live coding

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's learning model integrates three interlocking game-based components: Kahoot! formative-assessment cycles (micro-lecture, game, discussion), a collaborative WWTBAM revision seminar, and Codecademy's interactive Python exercises with points, badges, and leaderboards. The authors describe it as "a gamified, multi -dimensional, problem-based learning approach" applied to an entry-level Python course, grounded in Self-Determination Theory principles of relatedness, competence, and autonomy. It was designed to counter declining lecture attention spans by delivering "a fully interactive learning experience" similar to a quality game experience.

## Design Implications

### Context
#### Requirements
- Instructor authoring of weekly game questions (540 Python MC questions for WWTBAM; three Kahoot! games per week)
- A virtual learning environment (Blackboard) to host public leaderboards and distribute materials
- Student devices or class desktops with browser access to the platforms
#### Constraints
- The authors note the limited length of multiple-choice questions and answers made authoring challenging
- Some Codecademy lessons were not a good fit to the FSD syllabus and had unclear instructions and vague error messages

### Target Learners
- higher education students in an entry-level Python programming course

### Learning Goals
- Python programming concepts including loops, functions, object-oriented programming, GUI applications
- problem solving, critical thinking, and collaboration skills

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Micro-lecture** (Deliver content): [Conceptual Overviews](../elements/conceptual-overviews.md). Presents the week's Python concepts in a short lecture before the game cycle begins.
2. **Kahoot! game** (Assess playfully): [Quizzes](../elements/quizzes.md). Students answer instructor-authored multiple-choice questions in weekly Kahoot! games.
3. **Discussion** (Consolidate together): no wiki element named. The class discusses the game's questions and answers to close the formative-assessment cycle.
4. **WWTBAM revision seminar** (Revise collaboratively): [Retrieval Practice](../elements/retrieval-practice.md). Students collaboratively answer a large bank of Python multiple-choice questions in a game-show-style revision seminar.
5. **Codecademy exercises** (Practice coding): [Gamification](../elements/gamification.md). Students work through interactive Python exercises earning points, badges, and leaderboard standings.

## Principles Applied
- [Gamification](../principles/gamification.md)
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Fotaris P, Mastoras T, Leinfellner R and Rosunally Y. (2016). Climbing Up the Leaderboard: An Empirical Study of Applying Gamification Techniques to a Computer Programming Class. The Electronic Journal of e-Learning Volume 14 Issue 2, pp94-110. www.ejel.org
