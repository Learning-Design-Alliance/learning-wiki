---
type: design
id: rule-based-in-game-adaptive-difficulty
title: Rule-based in-game adaptive difficulty mechanism keeping players in the flow corridor
description: "The article proposes a rule-based adaptive difficulty system that checks consecutive successful and unsuccessful moves and adjusts difficulty during ongoing play, aiming \"to keep the players in the golden path or opti..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: oguzcan-yildirim-2021
    resource: "https://doi.org/10.2196/25997"
    title: "Oguzcan Yildirim, Elif Surer. (2021). Developing Adaptive Serious Games for Children With Specific Learning Difficulties: A Two-phase Usability and Technology Acceptance Study. JMIR Serious Games. https://doi.org/10.2196/25997"
    author: Oguzcan Yildirim, Elif Surer
---

# Rule-based in-game adaptive difficulty mechanism keeping players in the flow corridor

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (1 for, 2 mixed, 1 against) · 2 studies (1 review, 1 design), `q2` · 0 of 2 report an effect size · 4 claims rest on one study

## Description
The article proposes a rule-based adaptive difficulty system that checks consecutive successful and unsuccessful moves and adjusts difficulty during ongoing play, aiming "to keep the players in the golden path or optimal game play corridor," drawing on the Flow study of Czikszentmihalyi as enhanced by Thomas and Young. For the Memory game, the letter display time changes by half a second after two consecutive correct or false answers; for the Space game, enemy spawn waiting time changes by 0.03 seconds based on the balance of crashes versus collected gems. The rule-based method was chosen over training-based methods because each student had only one play session per version, and changes were kept below about 10% so players would not notice them explicitly.

## Design Implications

### Context
#### Requirements
- Only one variable is changed per game to get meaningful results
- Changes must be small enough that students cannot realize the difference directly
- Adaptation must occur during the game, not between sessions, given single play sessions
#### Constraints
- Rule-based method was selected due to students' time constraints; methods that use training could not be used
- Only one variable was modified per game (enemy spawn frequency; question screen time)

### Target Learners
- children aged 7-11 with SpLD

### Learning Goals
- maintaining engagement and optimal challenge during game-based training

### Claims

- [Adaptive Difficulty Adjustment Frequency](../claims/adaptive-difficulty-adjustment-frequency.md) [+M]
- [Adaptive Memory Game Nonsignificant Better Performance](../claims/adaptive-memory-game-nonsignificant-better-performance.md) [~M]
- [Adaptive Space Game Mixed Wilcoxon Results](../claims/adaptive-space-game-mixed-wilcoxon-results.md) [~M]
- [Adaptivity is rarely implemented in serious games for professional competencies, no reviewed game adjusts difficulty down based on player actions, and none were found for cognitive skills](../claims/adaptivity-rare-in-serious-games.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Play session** (play): no wiki element named. The child plays a single session of the Memory or Space game, answering letters or collecting gems while dodging enemies.
2. **Move monitoring** (monitor performance): [Assess performance](../elements/assess-performance.md). While the child plays, the system counts consecutive correct or false answers, or crashes versus collected gems.
3. **Mid-game adjustment** (adjust difficulty): [Adaptive Difficulty](../elements/adaptive-difficulty.md). After two consecutive correct or false answers, or a crash/gem imbalance, the rule changes the one difficulty variable during ongoing play.
4. **Stay in flow** (sustain engagement): no wiki element named. Adjustments kept below about 10% go unnoticed, holding the player in the optimal challenge corridor.

## Related Designs
- 

## Examples
-

## Key Sources
- Oguzcan Yildirim, Elif Surer. (2021). Developing Adaptive Serious Games for Children With Specific Learning Difficulties: A Two-phase Usability and Technology Acceptance Study. JMIR Serious Games. https://doi.org/10.2196/25997
