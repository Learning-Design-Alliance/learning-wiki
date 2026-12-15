---
type: design
id: crush-team-competition-gamified-pocus-workshop
title: "CRUSH: team-based competition gamification layered over a conventional 2-day POCUS workshop"
description: "The CRUSH (Competition-based Rapid Ultrasound in Shock and Hypotension) design is a team-competition gamification layer over a 2-day POCUS workshop: \"Points (or known as e Xperience Points, XP) were allocated for each..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-04
sources:
  - id: aaron-kuo-huo-lai-2020
    resource: "https://doi.org/10.1186/s12909-020-02173-7"
    title: "Aaron Kuo Huo Lai, Abdul Muhaimin bin Noor Azhar, Aidawati binti Bustam, Xun Ting Tiong, Hiang Chuan Chan, Rashidi bin Ahmad and Keng Sheng Chew. (2020). A comparison between the effectiveness of a gamified approach with the conventional approach in point-of-care ultrasonographic training. BMC Medical Education. https://doi.org/10.1186/s12909-020-02173-7"
    author: Aaron Kuo Huo Lai, Abdul Muhaimin bin Noor Azhar, Aidawati binti Bustam, Xun Ting Tiong, Hiang Chuan Chan, Rashidi bin Ahmad and Keng Sheng Chew
---

# CRUSH: team-based competition gamification layered over a conventional 2-day POCUS workshop

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The CRUSH (Competition-based Rapid Ultrasound in Shock and Hypotension) design is a team-competition gamification layer over a 2-day POCUS workshop: "Points (or known as e Xperience Points, XP) were allocated for each correct answer and the score was tabulated on a live leader board", with level progression, virtual badges, Jeopardy-style FlipQuiz quizzes and hands-on games replacing individual practice.

## Design Implications

### Context
#### Requirements
- Team-based grouping with live quizzes interspersed between lecture modules
- Simulated patients and ultrasound machines for the hands-on game stations
- Training materials validated by a modified Delphi expert panel
#### Constraints
- The XPs points collected would not be carried into the calculation of the pre-test or post-test
- A team answering after another team's miss could only attain half the value of XPs even if correct

### Target Learners
- junior doctors with 2 to 4 years of clinical experience

### Learning Goals
- theoretical knowledge of POCUS and the RUSH protocol
- hands-on psychomotor ultrasound skills such as image acquisition and interpretation

### Claims
- [Gamified Conventional No Interaction Pocus](../claims/gamified-conventional-no-interaction-pocus.md) [+M]
- [Crush Participants Positive Gamification Perceptions](../claims/crush-participants-positive-gamification-perceptions.md) [+M]

## Patterns Used
- [Gamified Team Competition](../patterns/gamified-team-competition.md): structures the 2-day POCUS workshop as an inter-team tournament: lecture modules brief content, persistent teams earn XP through sequenced quiz and hands-on game challenges, and a live leaderboard keeps standings publicly visible

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Team lecture modules** (instruct): no wiki element named. Receive POCUS and RUSH protocol teaching in fixed teams, with quiz rounds breaking up the lectures.
2. **Live quiz rounds** (assess): [Quizzes](../elements/quizzes.md). Compete as a team in Jeopardy-style FlipQuiz rounds between lecture modules.
3. **XP and leaderboard race** (motivate): [Gamification](../elements/gamification.md). Earn XPs for correct answers and watch the live leaderboard, with half value for stealing after a miss.
4. **Hands-on game stations** (practice): [Practice](../elements/practice.md). Acquire and interpret ultrasound images on simulated patients through competitive game stations.
5. **Pre/post-test** (measure): [Assess performance](../elements/assess-performance.md). Sit the pre-test and post-test, kept separate from accumulated XP.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Aaron Kuo Huo Lai, Abdul Muhaimin bin Noor Azhar, Aidawati binti Bustam, Xun Ting Tiong, Hiang Chuan Chan, Rashidi bin Ahmad and Keng Sheng Chew. (2020). A comparison between the effectiveness of a gamified approach with the conventional approach in point-of-care ultrasonographic training. BMC Medical Education. https://doi.org/10.1186/s12909-020-02173-7
