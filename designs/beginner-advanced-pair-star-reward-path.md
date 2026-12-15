---
type: design
id: beginner-advanced-pair-star-reward-path
title: Variable learning path with beginner-advanced game pairs and a star-based reward system
description: "The eight games are organized into four modules of two games each, with a Beginner game that must be completed before its optional Advanced counterpart, forming \"This variable path through the eight games\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: gehua-tong-2022
    resource: "https://github.com/imr-framework/vs-tabletop"
    title: "Gehua Tong, Rishi Ananth, John Thomas Vaughan, Jr., Sairam Geethanath. (2022). Virtual Scanner Games: expanding access to Magnetic Resonance (MR) education through interactive web tutorials. https://github.com/imr-framework/vs-tabletop"
    author: Gehua Tong, Rishi Ananth, John Thomas Vaughan, Jr., Sairam Geethanath
---

# Variable learning path with beginner-advanced game pairs and a star-based reward system

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The eight games are organized into four modules of two games each, with a Beginner game that must be completed before its optional Advanced counterpart, forming "This variable path through the eight games". A reward system asks players to answer multiple choice questions and perform tasks, awarding stars for correct answers and successful task completion. Games cover basic imaging parameters, imaging anatomy and flow, MR physics, and projections to bridge high school curricula to the imaging process.

## Design Implications

### Context
#### Requirements
- Students are expected to complete the Beginner game before moving onto its optional Advanced counterpart
#### Constraints
- 

### Target Learners
- students at or above the educational background of a US high-schooler

### Learning Goals
- build a bridge from high school curricula to the imaging process

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Beginner game** (build foundations): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Completes a module's required Beginner game before its harder counterpart.
2. **Answer and task** (assess performance): [Assess performance](../elements/assess-performance.md). Answers multiple choice questions and performs tasks posed by the reward system.
3. **Earn stars** (reward): no wiki element named. Collects stars awarded for correct answers and successful task completion.
4. **Advanced game** (extend): no wiki element named. Plays the module's optional Advanced counterpart once the Beginner game is complete.
5. **Next module** (progress): no wiki element named. Moves along the variable path through the four modules toward the imaging process.

## Related Designs
- 

## Examples
-

## Key Sources
- Gehua Tong, Rishi Ananth, John Thomas Vaughan, Jr., Sairam Geethanath. (2022). Virtual Scanner Games: expanding access to Magnetic Resonance (MR) education through interactive web tutorials. https://github.com/imr-framework/vs-tabletop
