---
type: design
id: spaced-education-spacing-testing-effect-model
title: Spaced education model combining the spacing effect and the testing effect
description: "The article describes spaced education (SE) as \"a novel, evidence-based form of online education demonstrated to improve knowledge acquisition in randomized trials\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: matos-jason-2017
    resource: "https://doi.org/10.1371/journal.pone.0181418"
    title: "Matos Jason, Petri Camille R., Mukamal Kenneth J., Vanka Anita. (2017). Spaced education to improve competency in medical knowledge. PLoS ONE. https://doi.org/10.1371/journal.pone.0181418"
    author: Matos Jason, Petri Camille R., Mukamal Kenneth J., Vanka Anita
---

# Spaced education model combining the spacing effect and the testing effect

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes spaced education (SE) as "a novel, evidence-based form of online education demonstrated to improve knowledge acquisition in randomized trials". Its classical protocol "involves a spacing effect and testing effect": repeated exposure over time reinforces and consolidates retention, and testing improves learner performance. This study implemented a modified version focused on the spacing effect via email reinforcement.

## Design Implications

### Context
#### Requirements
- Requires repeated scheduled exposure of content over a given time period, typically paired with multiple-choice questions
#### Constraints
- This study's variant omitted immediate feedback and regimented question repetition, so it did not use a typical SE protocol

### Target Learners
- medical residents and interns

### Learning Goals
- retention of core medical knowledge from didactic sessions

### Claims
- [Spaced Education Benefit Interns Only](../claims/spaced-education-benefit-interns-only.md) [+M]
- [Spaced Education No Overall Benefit Housestaff](../claims/spaced-education-no-overall-benefit-housestaff.md) [~M]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing repeated scheduled exposure of didactic content over time via email reinforcement, so residents' retention benefits from spaced rather than massed review

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Didactic sessions** (teach): no wiki element named. Encounter core medical knowledge in didactic sessions that the program then reinforces.
2. **Scheduled email reinforcement** (reinforce): [Spaced Learning](../elements/spaced-learning.md). Receive repeated scheduled exposure of didactic content over time via email reinforcement.
3. **Multiple-choice questions** (retrieve): no wiki element named. Answer multiple-choice questions paired with the scheduled exposures.

## Related Designs
- 

## Examples
-

## Key Sources
- Matos Jason, Petri Camille R., Mukamal Kenneth J., Vanka Anita. (2017). Spaced education to improve competency in medical knowledge. PLoS ONE. https://doi.org/10.1371/journal.pone.0181418
