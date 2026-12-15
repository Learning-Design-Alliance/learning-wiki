---
type: design
id: bypass-physics-introduce-quantum-via-linear-algebra
title: Bypass introductory quantum physics content and introduce quantum computing through linear algebra to reach a wider audience
description: "The article recommends that introductory quantum computing content be taught \"through linear algebra instead\", bypassing the physics route that makes the subject \"a relatively harder subject to grasp\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: özlem-salehi-2021
    resource: "https://arxiv.org/abs/2010.13552"
    title: "Özlem Salehi, Zeki Seskir, and Ilknur Tepe. (2021). A Computer Science-Oriented Approach to Introduce Quantum Computing to a New Audience. https://arxiv.org/abs/2010.13552"
    author: Özlem Salehi, Zeki Seskir, and Ilknur Tepe
---

# Bypass introductory quantum physics content and introduce quantum computing through linear algebra to reach a wider audience

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The article recommends that introductory quantum computing content be taught "through linear algebra instead", bypassing the physics route that makes the subject "a relatively harder subject to grasp". Quantum programming tasks are prepared in line with the content so that "task-based programming approach helps participants to learn through experience". The authors argue this facilitates people from diverse backgrounds entering the field and builds quantum awareness.

## Design Implications

### Context
#### Requirements
- participants with basic knowledge in linear algebra and introductory programming experience in Python
#### Constraints
- the approach leaves the correspondence between mathematical constructs and physical phenomena optional rather than taught
- knowledge gains measured correspond to the lowest level of Bloom's Taxonomy

### Target Learners
- STEM undergraduates without physics background
- high school students with prerequisites
- diverse adult workshop participants

### Learning Goals
- basic quantum computing concepts
- basic quantum programming skills
- quantum awareness

### Claims
- [Cs Oriented Quantum Workshop Significant Knowledge Gain](../claims/cs-oriented-quantum-workshop-significant-knowledge-gain.md) [+M]
- [No Background Difference Quantum Gain Scores](../claims/no-background-difference-quantum-gain-scores.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Concepts through linear algebra** (instruct): [Direct instruction](../elements/direct-instruction.md). Learners are taught introductory quantum computing content through linear algebra rather than the physics route.
2. **Quantum programming tasks** (practice): [Practice](../elements/practice.md). Learners work quantum programming tasks prepared in line with the content to learn through experience.

## Related Designs
- 

## Examples
-

## Key Sources
- Özlem Salehi, Zeki Seskir, and Ilknur Tepe. (2021). A Computer Science-Oriented Approach to Introduce Quantum Computing to a New Audience. https://arxiv.org/abs/2010.13552
