---
type: design
id: rapid-cycle-deliberate-practice-afio-framework
title: Rapid-cycle deliberate practice as a framework for high-acuity, low-occurrence procedural training
description: Rapid-cycle deliberate practice is an educational framework using repeated practice cycles with continuous instructor input, in which learners are stopped, redirected, and instructed to restart the procedure whenever...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: haas-d-2026
    resource: "https://doi.org/10.5811/westjem.50778"
    title: "Haas D, Fredette J, Murphy KA, Deitchman A, Anderson J, Blodgett M. (2026). Novel Simulation-based Awake Fiberoptic Intubation Curriculum: Pilot Study. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.50778"
    author: Haas D, Fredette J, Murphy KA, Deitchman A, Anderson J, Blodgett M
---

# Rapid-cycle deliberate practice as a framework for high-acuity, low-occurrence procedural training

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Rapid-cycle deliberate practice is an educational framework using repeated practice cycles with continuous instructor input, in which learners are stopped, redirected, and instructed to restart the procedure whenever a predefined step is not completed to mastery. This optimizes time on challenging steps while minimizing repetition of correctly performed ones. The article applied it with 1:1 supervision on a manikin and bronchoscopy simulator to teach awake fiberoptic intubation, a novel application in emergency medicine.

## Design Implications

### Context
#### Requirements
- 1:1 instructor supervision during practice sessions
- A procedural checklist defining mastery-level steps for restarting the procedure
#### Constraints
- Requires simulation equipment and instructor time; the article notes the curriculum needs study among a broader range of instructors to ensure reliability

### Target Learners
- Emergency medicine residents and attending physicians

### Learning Goals
- Awake fiberoptic intubation procedural skill

### Claims
- [Rcdp Simulation Improves Afio Grs](../claims/rcdp-simulation-improves-afio-grs.md) [+M]
- [Rcdp Simulation Decreases Afio Simulator Time](../claims/rcdp-simulation-decreases-afio-simulator-time.md) [+M]

## Patterns Used
- [Rapid-Cycle Deliberate Practice](../patterns/rapid-cycle-deliberate-practice.md): Structuring awake fiberoptic intubation training as repeated short practice cycles on a manikin and bronchoscopy simulator, with 1:1 instructor interruption and restart at any non-mastered step until the performance criterion is met

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulator attempt** (perform): [Simulation](../elements/simulation.md). Attempts awake fiberoptic intubation on a manikin and bronchoscopy simulator under 1:1 supervision.
2. **Stop on missed step** (correct): [Provide Feedback](../elements/provide-feedback.md). Is stopped and redirected by the instructor whenever a predefined step is not completed to mastery.
3. **Restart cycle** (repeat): [Drill & Practice](../elements/drill-practice.md). Restarts the procedure, repeating practice cycles with instructor input until each step is completed to mastery.
4. **Challenging-step focus** (refine): no wiki element named. Spends cycle time on the challenging steps rather than repeating correctly performed ones.

## Principles Applied
- [Deliberate Practice](../principles/deliberate-practice.md)

## Related Designs

- [Three-hour simulation-based tourniquet training program (ATLS/TCCC/STB-based)](three-hour-tourniquet-simulation-training-program.md)

## Examples
-

## Key Sources
- Haas D, Fredette J, Murphy KA, Deitchman A, Anderson J, Blodgett M. (2026). Novel Simulation-based Awake Fiberoptic Intubation Curriculum: Pilot Study. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.50778
