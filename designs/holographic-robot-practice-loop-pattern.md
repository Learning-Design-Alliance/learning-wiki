---
type: design
id: holographic-robot-practice-loop-pattern
title: "Game-like holographic robot practice loop: modeled pronunciation, spoken answers with feedback, and a reward animation"
description: "A reusable lesson-level design in which a holographic virtual teacher models each word's pronunciation, asks children to say it aloud, gives immediate correct/incorrect feedback via speech recognition, and ends each m..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: rebeca-cerezo-2017
    resource: "https://play.google.com/store/apps/details?id=com.cromero.hi2"
    title: "Rebeca Cerezo, Vicente Calderón, Cristóbal Romero. (2017). A holographic mobile-based application for practicing pronunciation of basic English vocabulary for Spanish speaking children. https://play.google.com/store/apps/details?id=com.cromero.hi2"
    author: Rebeca Cerezo, Vicente Calderón, Cristóbal Romero
---

# Game-like holographic robot practice loop: modeled pronunciation, spoken answers with feedback, and a reward animation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A reusable lesson-level design in which a holographic virtual teacher models each word's pronunciation, asks children to say it aloud, gives immediate correct/incorrect feedback via speech recognition, and ends each mode with a motivating reward. The authors state: "We added an animation of Arturito singing and dancing at the end of each mode to encourage the children to pay attention and listen to him model the pronunciation of the target words." The goal was a fun, game-based environment encouraging children to work towards a goal without worrying about making mistakes.

## Design Implications

### Context
#### Requirements
- Speech recognition via the Android Speech API, prerecorded native-speaker pronunciation files, and the holographic stage or smartphone screen for displaying the robot and word images
#### Constraints
- In the study only the random (not adaptive) practice order was used; the holographic version requires the HolograFX stage and a dark background

### Target Learners
- Pre-school children aged 4-5 learning English as a foreign language

### Learning Goals
- Correct pronunciation of basic English vocabulary words

### Claims
- [Holographic App Outperforms Traditional Pronunciation Practice](../claims/holographic-app-outperforms-traditional-pronunciation-practice.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pronunciation modeling** (Model): [Demonstration](../elements/demonstration.md). The holographic robot teacher models the pronunciation of each target word for the children.
2. **Spoken answer** (Practice): [Drill & Practice](../elements/drill-practice.md). Children say the target word aloud in response to the robot's prompt.
3. **Speech-recognition feedback** (Feedback): [Immediate Feedback](../elements/immediate-feedback.md). The app judges the child's spoken attempt and tells them right away whether it was correct or incorrect.
4. **Reward animation** (Motivate): no wiki element named. Each mode ends with Arturito singing and dancing to reward the children and keep them attending to the robot.

## Principles Applied
- [Gamification](../principles/gamification.md)
- [Immediate Feedback](../principles/immediate-feedback.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Rebeca Cerezo, Vicente Calderón, Cristóbal Romero. (2017). A holographic mobile-based application for practicing pronunciation of basic English vocabulary for Spanish speaking children. https://play.google.com/store/apps/details?id=com.cromero.hi2
