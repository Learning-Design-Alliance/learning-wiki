---
type: design
id: three-section-progression-course-structure
title: Three-section progression structure for a short course on computational modelling
description: The course uses progression as its guiding design principle, moving from familiar to advanced material across three three-hour lectures.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: luc-t-paoli-2023
    resource: "https://arxiv.org/abs/2310.13234"
    title: "Luc T. Paoli, Pavan K. Inguva, Andrew J. Haslam, and Pierre J. Walker. (2023). Confronting the thermodynamics knowledge gap: A short course on computational thermodynamics in Julia. https://arxiv.org/abs/2310.13234"
    author: Luc T. Paoli, Pavan K. Inguva, Andrew J. Haslam, and Pierre J. Walker
---

# Three-section progression structure for a short course on computational modelling

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The course uses progression as its guiding design principle, moving from familiar to advanced material across three three-hour lectures. "The course is divided into three sections, each of which is delivered in a three-hour lecture (including two ten-minute breaks)." Section one refreshes thermodynamics and numerical-methods fundamentals; section two introduces five classes of thermodynamic models ordered from more-familiar (ideal gas, ideal solution) to more-advanced (SAFT, empirical); section three builds on both to cover computational problems such as root-finding, stability analysis and flash algorithms.

## Design Implications

### Context
#### Requirements
- Content and exercises are structured such that they progressively reach the required level of complexity and sophistication
#### Constraints
- With three three-hour lectures, students had a harder time concentrating by the final hour of each day

### Target Learners
- advanced undergraduate students
- graduate students

### Learning Goals
- computational thermodynamics
- thermodynamic modelling
- numerical methods

### Claims
- [Progression Principle Well Received](../claims/progression-principle-well-received.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Refresh fundamentals** (reactivate prior knowledge): no wiki element named. Refreshes thermodynamics and numerical-methods fundamentals before new material.
2. **Introduce model classes** (present new content): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Introduces five classes of thermodynamic models ordered from more-familiar to more-advanced.
3. **Tackle computational problems** (build and apply): no wiki element named. Builds on both earlier sections to cover computational problems.

## Principles Applied
- [Sequencing](../principles/sequencing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Luc T. Paoli, Pavan K. Inguva, Andrew J. Haslam, and Pierre J. Walker. (2023). Confronting the thermodynamics knowledge gap: A short course on computational thermodynamics in Julia. https://arxiv.org/abs/2310.13234
