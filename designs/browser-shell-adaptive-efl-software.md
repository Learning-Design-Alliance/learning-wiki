---
type: design
id: browser-shell-adaptive-efl-software
title: Browser-shell e-learning software with learning-style-based IF-Clauses content
description: "A client-server, browser-shell software developed to display learning scenes and record \"timer feedbacks incoming from mouse, keyboard, and screen activity recorders\" into a database for the Bayesian updater."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-03
sources:
  - id: burak-galip-aslan-2014
    resource: "https://doi.org/10.12738/estp.2014.3.1587"
    title: "Burak Galip Aslan, Özlem Öztürk, Mustafa Murat İnceoğlu. (2014). Effect of Bayesian Student Modeling on Academic Achievement in Foreign Language Teaching (University Level English Preparatory School Example). Educational Sciences: Theory & Practice, 14(3). https://doi.org/10.12738/estp.2014.3.1587"
    author: Burak Galip Aslan, Özlem Öztürk, Mustafa Murat İnceoğlu
---

# Browser-shell e-learning software with learning-style-based IF-Clauses content

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A client-server, browser-shell software developed to display learning scenes and record "timer feedbacks incoming from mouse, keyboard, and screen activity recorders" into a database for the Bayesian updater. The control group followed a 27-scene learning content, while the experimental group followed a 46-scene content drawn from a pool of 98 learning-styles-based scenes; both contents were pedagogically equivalent. Content presentation followed an adaptive content distribution approach supplying style-matched pre-generated scenes.

## Design Implications

### Context
#### Requirements
- Recording of mouse, keyboard and screen activity data per learning scene to feed the Bayesian updater
#### Constraints
- Content limited to the IF-Clauses EFL grammar topic due to the study's time and resource constraints

### Target Learners
- undergraduate and graduate university students learning English as a foreign language

### Learning Goals
- EFL grammar learning (IF-Clauses)

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Work through learning scenes** (present content): no wiki element named. Progresses through a fixed sequence of learning scenes on the IF-Clauses EFL grammar topic.
2. **Interact while activity is recorded** (capture activity): no wiki element named. Mouse, keyboard and screen activity is recorded for each learning scene the learner completes.
3. **Bayesian updater processes the data** (update model): no wiki element named. Recorded timer feedbacks are stored and fed to the Bayesian updater to update the learner model.
4. **Receive next style-matched scene** (adapt delivery): [Adaptive Learning](../elements/adaptive-learning.md). The system supplies the next pre-generated scene matched to the learner's learning style.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs

- [Bayesian student modeling middleware based on FSLSM with dynamic threshold updating](bayesian-student-modeling-middleware-fslsm.md)

## Examples
-

## Key Sources
- Burak Galip Aslan, Özlem Öztürk, Mustafa Murat İnceoğlu. (2014). Effect of Bayesian Student Modeling on Academic Achievement in Foreign Language Teaching (University Level English Preparatory School Example). Educational Sciences: Theory & Practice, 14(3). https://doi.org/10.12738/estp.2014.3.1587
