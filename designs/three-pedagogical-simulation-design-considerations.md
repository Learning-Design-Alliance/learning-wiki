---
type: design
id: three-pedagogical-simulation-design-considerations
title: "Three pedagogical design considerations for physics simulations: consistent world view, multiple representations, and game for concept testing"
description: "The article enumerates three design insights that emerged as pushing the simulation's usefulness: (1) a simulation world view consistent with pen-and-paper representation, with velocity vectors pointing right even for..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
sources:
  - id: loo-kang-wee-2015
    resource: "http://iwant2study.org/ospsg/index.php/interactive-resources/physics/02-newtonian-mechanics/02-dynamics/46-one-dimension-collision-js-model"
    title: "Loo Kang WEE. (2015). One-Dimensional Collision Carts Computer Model and its Design Ideas for Productive Experiential Learning. http://iwant2study.org/ospsg/index.php/interactive-resources/physics/02-newtonian-mechanics/02-dynamics/46-one-dimension-collision-js-model"
    author: Loo Kang WEE
---

# Three pedagogical design considerations for physics simulations: consistent world view, multiple representations, and game for concept testing

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 2 studies (2 design), `q1` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The article enumerates three design insights that emerged as pushing the simulation's usefulness: (1) a simulation world view consistent with pen-and-paper representation, with velocity vectors pointing right even for negative values and clear color association for the carts; (2) a data table, scientific graphs and symbolic mathematical representations for ease of data collection and multiple representational visualizations, with symbolic hints showing "????" before collision to elicit predictive thinking; and (3) a game for simple concept testing with input fields and feedback text. The author states these insights "emerged as being able to push the effectiveness of the tool to be even more useful to students".

## Design Implications

### Context
#### Requirements
- customization of the simulation so representations match classroom pen-and-paper conventions (e.g. velocities always pointing right as positive)
#### Constraints
- the author presents the list as "though not exhaustive" design insights, not an exhaustively validated set

### Target Learners
- secondary and junior-college physics students

### Target Goals
- interpreting multiple representations of momentum and kinetic energy
- predicting collision outcomes
- concept testing through game feedback

### Claims

- [After a guided-inquiry lesson with the collision-carts simulation, students' self-reported knowledge of the physics increased and most rated the lesson enjoyable and valuable](../claims/collision-carts-simulation-lesson-positive-student-feedback.md) [+M]
- [Some students found the guided-inquiry worksheet activities insufficiently thought-provoking and the data exchange troublesome](../claims/students-criticize-inquiry-worksheets-low-thinking.md) [~W]
- [Students reported that the virtual-lab lesson made learning fun, helped them figure out concepts themselves, and supported thinking like real scientists](../claims/students-report-simulation-lesson-fun-and-concept-figuring.md) [+W]

## Patterns Used
- [Linked Multiple Representations](../patterns/linked-multiple-representations.md): the collision-carts simulation runs an animated world view of cart collisions alongside synchronized data tables, graphs, and symbolic equations, with '????' symbolic hints before each collision eliciting predictions so students translate across representations to interpret momentum and kinetic energy

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Consistent world view** (explore): [Simulation](../elements/simulation.md). Run cart collisions in a world view matching classroom pen-and-paper conventions.
2. **Predict before collision** (predict): [Prediction](../elements/prediction.md). Commit to a collision outcome while the symbolic hint still shows '????'.
3. **Multiple representations** (interpret): [Data Analysis](../elements/data-analysis.md). Collect data and interpret momentum and kinetic energy across the table, graphs, and symbolic equations.
4. **Game concept test** (test): [Provide Feedback](../elements/provide-feedback.md). Type answers into the game's input fields and read the feedback text to check their concepts.

## Related Designs

- [Simple pendulum simulation with parameter sliders, analytical-overlay graph, and enhanced large-angle version](ai-generated-pendulum-simulation.md)

## Related Patterns

- [Three Practices for Ontological Alignment in Computational Modeling](three-practices-for-ontological-alignment-in-computational-modeling.md)
- [Four-category design pattern for implicit scaffolding in simulations](../principles/productive-usage-guaranteed-by-design.md)

## Examples

- [Add a game mode with input fields and customized feedback to a physics simulation for concept testing](../strategies/simulation-game-mode-concept-testing-feedback.md)

## Key Sources
- Loo Kang WEE. (2015). One-Dimensional Collision Carts Computer Model and its Design Ideas for Productive Experiential Learning. http://iwant2study.org/ospsg/index.php/interactive-resources/physics/02-newtonian-mechanics/02-dynamics/46-one-dimension-collision-js-model
