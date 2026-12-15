---
type: design
id: predict-test-measure-revise-explain-cycle
title: Predict–test–measure–revise–explain learning cycle for simulation-based investigation
description: Each guided investigation follows a recurring cycle in which students commit to a prediction before the simulation reveals the outcome, then test, measure, revise, and explain.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: carl-ziegler-2026
    resource: "https://gravitas-sim.online"
    title: "Carl Ziegler. (2026). Gravitas: A Browser-Based Astrophysics Laboratory for Prediction, Measurement, and Discovery. https://gravitas-sim.online"
    author: Carl Ziegler
---

# Predict–test–measure–revise–explain learning cycle for simulation-based investigation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each guided investigation follows a recurring cycle in which students commit to a prediction before the simulation reveals the outcome, then test, measure, revise, and explain. "The prediction gives the result something to challenge; the measurement makes the conclusion auditable; and the final explanation requires the student to say why the result occurred." The design is intended to limit passive watching, and predictions are recorded but not graded for correctness so that a wrong prediction can become the most useful part of the activity.

## Design Implications

### Context
#### Requirements
- Simulation scenarios with prepared scenes, task-specific measurement instruments, and locally saved progress
#### Constraints
- Predictions are deliberately not graded for correctness; the cycle is aimed at introductory astronomy activities

### Target Learners
- introductory astronomy students

### Learning Goals
- forming and testing predictions
- connecting measurements to physical ideas
- controlled experimentation

### Claims
- Gravitas Astrophysics Simulation Environment [+M]

## Patterns Used
- [Predict–Observe–Explain (POE) Cycle](../patterns/predict-observe-explain-cycle.md): structuring each guided simulation investigation as a recurring cycle in which students commit to an ungraded prediction before the simulation reveals the outcome, observe/test the actual result, and explain why it occurred, reconciling their original prediction with the measured evidence

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Predict** (commit): [Prediction](../elements/prediction.md). Commit to a recorded, ungraded prediction before the simulation reveals the outcome.
2. **Test** (observe): [Simulation](../elements/simulation.md). Run the simulation scenario to observe and test the actual result against the prediction.
3. **Measure** (quantify): no wiki element named. Take task-specific measurements that make the conclusion auditable.
4. **Revise** (reconcile): no wiki element named. Revise their original prediction in light of the measured evidence.
5. **Explain** (justify): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Explain why the result occurred, grounding the account in the measurement.

## Related Designs
- Evidence Notebook Export Assessment

## Examples
-

## Key Sources
- Carl Ziegler. (2026). Gravitas: A Browser-Based Astrophysics Laboratory for Prediction, Measurement, and Discovery. https://gravitas-sim.online
