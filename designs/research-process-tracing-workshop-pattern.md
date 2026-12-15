---
type: design
id: research-process-tracing-workshop-pattern
title: "Research-process-tracing workshop pattern: set a question, analyze quantitatively, build a hypothesis, verify with a simple model"
description: A three-section workshop design in which beginners trace the fundamental research process rather than merely observing a phenomenon.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: makito-miyazaki-2022
    resource: "https://arxiv.org/abs/2107.00356"
    title: "Makito Miyazaki, Yosuke Yamazaki, and Yamato Hasegawa. (2022). Analysis of Brownian Motion by Elementary School Students. arXiv. https://arxiv.org/abs/2107.00356"
    author: Makito Miyazaki, Yosuke Yamazaki, and Yamato Hasegawa
---

# Research-process-tracing workshop pattern: set a question, analyze quantitatively, build a hypothesis, verify with a simple model

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A three-section workshop design in which beginners trace the fundamental research process rather than merely observing a phenomenon. Students analyze Brownian-particle movies in Tracker, run a dice-game random-walk experiment to test the collision hypothesis, then connect the result to protein dynamics in cells. The authors state students learned "by tracing the fundamental research process: setting a problem, doing quantitative analysis, building a hypothesis, and verifying the hypothesis using a simple model." They judge this preferable to the typical situation where students only observe random motion and are told it reflects thermal fluctuation.

## Design Implications

### Context
#### Requirements
- Motivated participants recruited voluntarily; teaching assistants supporting subgroups via online chat; parents assisting with software installation and data upload
#### Constraints
- Requires a personal computer for every participant; weak internet connections caused schedule delays in lectures and practice

### Target Learners
- motivated elementary school students in grades 4-6

### Learning Goals
- understanding the mechanism of Brownian motion
- experiencing the scientific research process
- connecting microscopic motion to protein dynamics in cells

### Claims
- [Difficult But Interesting Workshop Ratings](../claims/difficult-but-interesting-workshop-ratings.md) [+M]

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): making the invisible, probabilistic collision mechanism behind Brownian motion experienceable by having students play a dice-game random walk whose outcomes they compare against the Tracker movies and then map onto molecular motion and protein dynamics in cells

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set a problem** (orient): [Question Formulation](../elements/question-formulation.md). Beginners set the research problem they will pursue through the workshop.
2. **Quantitative analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Students analyze Brownian-particle movies in Tracker to examine random motion quantitatively.
3. **Build a hypothesis** (hypothesize): no wiki element named. Students form a collision hypothesis to explain the observed Brownian motion.
4. **Verify with a simple model** (verify): [Experimentation](../elements/experimentation.md). Students run a dice-game random-walk experiment to test their hypothesis.
5. **Connect to cells** (transfer): no wiki element named. Students connect the random-walk result to protein dynamics in cells.

## Related Designs
- 

## Examples
-

## Key Sources
- Makito Miyazaki, Yosuke Yamazaki, and Yamato Hasegawa. (2022). Analysis of Brownian Motion by Elementary School Students. arXiv. https://arxiv.org/abs/2107.00356
