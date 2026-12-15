---
type: design
id: peer-instruction-vote-threshold-cycle
title: Peer Instruction as a real-time feedback cycle structured by vote proportions
description: "Peer Instruction, developed by Eric Mazur, is a student-centered approach in which class progression depends on real-time student responses to ConcepTests, described as \"multiple-choice conceptual questions\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: n-lasry-2004
    resource: "https://scholar.google.com/scholar?q=Peer+Instruction+Comparing+Clickers+to+Flashcards"
    title: "N. Lasry. (2004). Peer Instruction: Comparing Clickers to Flashcards. https://scholar.google.com/scholar?q=Peer+Instruction+Comparing+Clickers+to+Flashcards"
    author: N. Lasry
---

# Peer Instruction as a real-time feedback cycle structured by vote proportions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Peer Instruction, developed by Eric Mazur, is a student-centered approach in which class progression depends on real-time student responses to ConcepTests, described as "multiple-choice conceptual questions". The article's Figure 1 algorithm structures each question by the proportion of correct answers: below 35% the concept is revisited, between 35% and 80% students engage in 2-3 minutes of peer discussion trying to convince each other and then revote, and above 80% a brief lecture of about 10 minutes addresses remaining misconceptions. The approach "emphasizes basic concepts, has students commit to a conception, provides a setting for peer discussion and has instructors explicitly address misconceptions".

## Design Implications

### Context
#### Requirements
- Instructors must pose ConcepTests with peer discussion (3-4 per class in this study) and be willing to reshape instruction to focus on concepts
#### Constraints
- The vote-threshold branches (35% and 80%) are the article's own implementation heuristic, not a tested optimum

### Target Learners
- first-semester community college students in algebra-based physics

### Learning Goals
- conceptual understanding of mechanics
- addressing misconceptions

### Claims
- [Clickers No Added Learning Benefit Over Flashcards](../claims/clickers-no-added-learning-benefit-over-flashcards.md) [+M]

## Patterns Used
- [Peer Instruction](../patterns/peer-instruction.md): running each ConcepTest as an individual commit-to-an-answer vote, followed by 2-3 minutes of peer discussion and a revote, with the vote proportion deciding whether to revisit the concept or have the instructor address remaining misconceptions

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **ConcepTest vote** (commit): [ConcepTest](../elements/conceptest.md). Students individually commit to an answer on a multiple-choice conceptual question.
2. **Peer discussion** (convince): no wiki element named. Students spend 2-3 minutes trying to convince each other before voting again.
3. **Revote** (revise): [Reassessment](../elements/reassessment.md). Students revote on the same ConcepTest after discussion.
4. **Instructor response** (remediate): [Addressing Student Misconceptions](../elements/addressing-student-misconceptions.md). The vote proportion decides whether the concept is revisited or the instructor addresses remaining misconceptions.

## Principles Applied
- [Peer Discussion](../principles/peer-discussion.md)

## Related Designs
- 

## Examples
-

## Key Sources
- N. Lasry. (2004). Peer Instruction: Comparing Clickers to Flashcards. https://scholar.google.com/scholar?q=Peer+Instruction+Comparing+Clickers+to+Flashcards
