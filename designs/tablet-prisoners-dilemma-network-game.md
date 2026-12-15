---
type: design
id: tablet-prisoners-dilemma-network-game
title: Tablet-based experimental game theory protocol for mapping cooperative relationships among elementary students
description: "A video game implementing a modified Prisoner's Dilemma for mapping social relationships among elementary school students."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: candia-2022
    resource: "https://arxiv.org/abs/2203.05624"
    title: "Candia, C., Pulgar, J., Pinheiro, L. (2022). Interconnectedness in Education Systems. In: T. Yasseri (Ed.), Handbook of Computational Social Science. Edward Elgar Publishing Ltd. https://arxiv.org/abs/2203.05624"
    author: Candia, C., Pulgar, J., Pinheiro, L
---

# Tablet-based experimental game theory protocol for mapping cooperative relationships among elementary students

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 review), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A video game implementing a modified Prisoner's Dilemma for mapping social relationships among elementary school students. As printed: "The video game implements a modified Prisoner's Dilemma where students played anon-anonymous and simultaneous dyadic game once with each of their classmates." Students endowed with ten tokens decide how many to send; sent tokens double, creating a cooperation incentive. The protocol mitigates survey biases (social desirability, cognitive barriers) and captures pre-existing relationships through non-anonymous interaction.

## Design Implications

### Context
#### Requirements
- Non-anonymous interaction so students know their partner's identity, to capture pre-existing relationships
- A friendly tablet interface to boost engagement and mitigate cognitive barriers
#### Constraints
- Departs from standard anonymous game-theoretic protocols, so choices reflect relationship history and perceptions, not only intrinsic dispositions

### Target Learners
- elementary school students

### Learning Goals
- mapping cooperative and reciprocal social relationships
- linking social network position to academic performance

### Claims
- [High Gpa Strategic Cooperation](../claims/high-gpa-strategic-cooperation.md) [+M]
- [Reciprocal Relationships Faster Gpa Growth](../claims/reciprocal-relationships-faster-gpa-growth.md) [+M]
- [Hierarchy Cooperation Friendship Moderator](../claims/hierarchy-cooperation-friendship-moderator.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Known-partner match** (pair): no wiki element named. Plays with a classmate whose identity is visible, so choices draw on the real relationship.
2. **Token-sending decision** (decide): [Assessment Mechanic](../elements/assessment-mechanic.md). Chooses how many of ten endowed tokens to send, with doubling making cooperation the incentivized move.
3. **Round with every classmate** (repeat): no wiki element named. Repeats the same simultaneous dilemma once with each classmate to trace the web of cooperative ties.

## Related Designs
- 

## Examples
-

## Key Sources
- Candia, C., Pulgar, J., Pinheiro, L. (2022). Interconnectedness in Education Systems. In: T. Yasseri (Ed.), Handbook of Computational Social Science. Edward Elgar Publishing Ltd. https://arxiv.org/abs/2203.05624. [doi:10.48550/arxiv.2203.05624](https://doi.org/10.48550/arxiv.2203.05624)
