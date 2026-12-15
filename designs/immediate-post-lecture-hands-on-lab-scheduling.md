---
type: design
id: immediate-post-lecture-hands-on-lab-scheduling
title: Immediate post-lecture 75-minute hands-on lab scheduling pattern
description: The course pairs each weekly topic with a 75-minute hands-on lab section carried out immediately after the topic is discussed in class.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: janche-sang-2025
    resource: "https://arxiv.org/abs/2308.14002"
    title: "Janche Sang, Chansu Yu. (2025). Hands-on Quantum Programming Labs for EECS Students. arXiv. https://arxiv.org/abs/2308.14002"
    author: Janche Sang, Chansu Yu
---

# Immediate post-lecture 75-minute hands-on lab scheduling pattern

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course pairs each weekly topic with a 75-minute hands-on lab section carried out immediately after the topic is discussed in class. The authors state that "Performing a lab immediately after the topic is taught ensures that the information is still fresh in students' minds" and that real-time observation of results gives instant feedback that lets students identify and correct misconceptions. Labs run in a Linux cluster lab with pre-installed Python 3, Qiskit, and Jupyter in a virtual environment.

## Design Implications

### Context
#### Requirements
- A weekly class session of 3 consecutive hours with a lab section available immediately afterward
- Workstations with pre-installed software packages such as Python 3, Qiskit, and Jupyter
#### Constraints
- 

### Target Learners
- EECS senior undergraduate students

### Learning Goals
- quantum computing concepts
- quantum programming skills

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Weekly topic class session** (teach): no wiki element named. Attend the weekly class session where the topic is discussed.
2. **Immediate hands-on lab** (apply): [Practice](../elements/practice.md). Carry out a 75-minute hands-on lab on the just-taught topic.
3. **Real-time observation** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Observe lab results as they run and receive instant feedback.
4. **Misconception correction** (revise): [Model Revision](../elements/model-revision.md). Use the instant feedback to identify and correct misconceptions while the topic is still fresh.

## Principles Applied
- [Active Learning](../principles/active-learning.md)

## Related Designs
- [Active Learning](../principles/active-learning.md)

## Examples
-

## Key Sources
- Janche Sang, Chansu Yu. (2025). Hands-on Quantum Programming Labs for EECS Students. arXiv. https://arxiv.org/abs/2308.14002
