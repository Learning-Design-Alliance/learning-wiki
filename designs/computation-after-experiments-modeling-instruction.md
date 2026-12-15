---
type: design
id: computation-after-experiments-modeling-instruction
title: Computational assignments following in-class experiments in Modeling Instruction force and motion
description: "The article describes a suite of VPython computational assignments that complement and enhance Modeling Instruction's force and motion treatment, covering constant velocity, constant acceleration, balanced forces, and..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: john-m-aiken-2012
    resource: "https://vpython.org"
    title: "John M. Aiken, Marcos D. Caballero, Scott S. Douglas, John B. Burk, Erin M. Scanlon, Brian D. Thoms, Michael F. Schatz. (2012). Understanding Student Computational Thinking with Computational Modeling. https://vpython.org"
    author: John M. Aiken, Marcos D. Caballero, Scott S. Douglas, John B. Burk, Erin M. Scanlon, Brian D. Thoms, Michael F. Schatz
---

# Computational assignments following in-class experiments in Modeling Instruction force and motion

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article describes a suite of VPython computational assignments that complement and enhance Modeling Instruction's force and motion treatment, covering constant velocity, constant acceleration, balanced forces, and unbalanced forces models. "Computational as signments followed in-class experiments and problem-solving sessions": students graphed wind-up car data, then built a computational model to reproduce the data and make predictions. All activities used Euler-Cromer integration and updated velocity with net force divided by mass.

## Design Implications

### Context
#### Requirements
- In-class experiments and problem-solving sessions precede the computational assignments
#### Constraints
- Exercises confined to the four Modeling Instruction force and motion models described by Newton's 2nd Law

### Target Learners
- 9th-grade high school physics students

### Learning Goals
- Developing computational models of physical phenomena
- Using numerical computation to solve physics problems

### Claims
- [Third Of Ninth Graders Succeed Vpython Proctored Model](../claims/third-of-ninth-graders-succeed-vpython-proctored-model.md) [+M]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): after in-class experiments, students build explicit VPython computational models of the force and motion models, check them against the collected data (reproducing the wind-up car graphs), and use them to generate predictions, running the construct–compare–predict cycle computationally within Modeling Instruction

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **In-class experiments** (collect data): [Experimentation](../elements/experimentation.md). Students run in-class experiments, such as collecting wind-up car data, before any computational work.
2. **Problem-solving sessions** (apply concepts): [In-Class Activities](../elements/in-class-activities.md). Students work through force and motion problem-solving sessions in class.
3. **Graph the data** (analyze data): [Data Analysis](../elements/data-analysis.md). Students graph the wind-up car data from their experiments.
4. **Build the computational model** (model): [Simulation](../elements/simulation.md). Students build a VPython model, using Euler-Cromer integration, that reproduces their graphed data.
5. **Predict with the model** (predict): [Prediction](../elements/prediction.md). Students use the finished computational model to make predictions about motion.

## Related Designs
- 

## Examples
-

## Key Sources
- John M. Aiken, Marcos D. Caballero, Scott S. Douglas, John B. Burk, Erin M. Scanlon, Brian D. Thoms, Michael F. Schatz. (2012). Understanding Student Computational Thinking with Computational Modeling. https://vpython.org
