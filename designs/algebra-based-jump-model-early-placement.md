---
type: design
id: algebra-based-jump-model-early-placement
title: Introduce jumping physics with a model solvable using only constant-acceleration equations so it fits algebra-based courses
description: "The article argues the jump model's pedagogical value lies in its algebraic accessibility: \"the motion can be calculated using only the constant acceleratio n equations, making the example suitable for algebra-based p..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: chris-l-lin-2021
    resource: "https://doi.org/10.1088/1361-6404/abc85f"
    title: "Chris L. Lin. (2021). Simple Model of a Standing Vertical Jump. European Journal of Physics. https://doi.org/10.1088/1361-6404/abc85f"
    author: Chris L. Lin
---

# Introduce jumping physics with a model solvable using only constant-acceleration equations so it fits algebra-based courses

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article argues the jump model's pedagogical value lies in its algebraic accessibility: "the motion can be calculated using only the constant acceleratio n equations, making the example suitable for algebra-based physics." Because collisions are traditionally taught after Newton's 3rd law and constant acceleration, Appendix A rederives the locking velocity Eq. (2) via a constant force impulse approximation (a large force F′ acting over a vanishing distance ǫ), so "the model can be introduced earlier" in the course.

## Design Implications

### Context
#### Requirements
- The Appendix A impulse approximation, in which the attractive force F′ is made very large while the distance ǫ is made very small so their product is unchanged, to avoid collision equations
#### Constraints
- Accurate biomechanical models with many rigid bodies "resists any attempts at an analytic solution", and spring-based analytic models "require the solving of diﬀerential equations"; this model is a simplified "budget model against which more so phisticated models can be compared"

### Target Learners
- Algebra-based introductory physics students

### Learning Goals
- Apply Newton's 3rd law and constant-acceleration kinematics to a realistic biomechanical scenario

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Early model introduction** (introduce): no wiki element named. Introduces the jump model early in the course, before collisions are taught, because it needs only constant-acceleration algebra.
2. **Jump scenario** (situate): [Problem Scenario](../elements/problem-scenario.md). Engages learners with a realistic biomechanical jumping scenario to analyze with Newton's 3rd law and kinematics.
3. **Algebra-only calculation** (calculate): no wiki element named. Calculates the motion using only the constant-acceleration equations, with no differential equations required.
4. **Locking velocity via impulse** (rederive): no wiki element named. Obtains the locking velocity through a constant force impulse approximation instead of collision equations.

## Related Designs
- 

## Examples
-

## Key Sources
- Chris L. Lin. (2021). Simple Model of a Standing Vertical Jump. European Journal of Physics. https://doi.org/10.1088/1361-6404/abc85f
