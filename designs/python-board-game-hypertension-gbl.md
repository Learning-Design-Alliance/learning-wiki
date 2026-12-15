---
type: design
id: python-board-game-hypertension-gbl
title: Custom Python board game for hypertension pharmacotherapy with three difficulty levels
description: The GBL intervention was a board game format consisting of multiple-choice practical questions developed in Python 3.9, presenting questions randomly from a predefined question bank.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: amini-mahtab-2026
    resource: "https://doi.org/10.1186/s12909-026-09754-y"
    title: "Amini Mahtab, Amini Shahideh, Alizadeh Maryam. (2026). Flipped classroom showdown: game-based vs. case-based learning in pharmacy education. BMC Medical Education. https://doi.org/10.1186/s12909-026-09754-y"
    author: Amini Mahtab, Amini Shahideh, Alizadeh Maryam
---

# Custom Python board game for hypertension pharmacotherapy with three difficulty levels

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 associational), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The GBL intervention was a board game format consisting of multiple-choice practical questions developed in Python 3.9, presenting questions randomly from a predefined question bank. Students could choose among three difficulty levels: Level 1 involved "the recollection of facts (Knowledge)", Level 2 "comprehending information (Comprehension)", and Level 3 "solving problems related to their clinical practice (Application & Analysis)". Questions and scenarios were standardized with input from three clinical pharmacy specialists.

## Design Implications

### Context
#### Requirements
- Game design and standardization steps documented in Additional file 1; questions standardized with input from three clinical pharmacy specialists
#### Constraints
- The game was designed for this specific course, so comparison with other GBL interventions requires caution

### Target Learners
- fourth-year PharmD students

### Learning Goals
- hypertension pharmacotherapy knowledge and clinical application

### Claims

- [In one German secondary-school chemistry test, multiple-choice single-select items were less difficult than open-ended items, and delayed perceived task difficulty ratings related more strongly to relative item difficulty for open-ended items](../claims/answer-format-availability-affects-difficulty-and-ratings.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Choose difficulty level** (calibrate challenge): no wiki element named. Picks one of three difficulty levels before play, from fact recall up to clinical problem solving.
2. **Answer randomized questions** (answer questions): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Answers multiple-choice practical questions presented randomly from a predefined question bank.
3. **Level 3 clinical problems** (apply knowledge): [Application of Knowledge](../elements/application-of-knowledge.md). At the hardest level, solves problems related to their clinical practice.

## Principles Applied
- [Game-based Learning](../principles/game-based-learning.md)

## Related Designs

- [PsychCare Quest: a purpose-designed 72-square spiral board game for psychiatric nursing internships](psychcare-quest-board-game.md)
- [Three purpose-built board games for problem-solving competency: Control Wave, Yes/No Organ, and P.W. Mastery](three-board-games-problem-solving-stem.md)

## Examples
-

## Key Sources
- Amini Mahtab, Amini Shahideh, Alizadeh Maryam. (2026). Flipped classroom showdown: game-based vs. case-based learning in pharmacy education. BMC Medical Education. https://doi.org/10.1186/s12909-026-09754-y
