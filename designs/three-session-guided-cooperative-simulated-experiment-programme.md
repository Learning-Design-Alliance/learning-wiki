---
type: design
id: three-session-guided-cooperative-simulated-experiment-programme
title: Three-session simulated-experiment programme combining cooperative and guided learning
description: "A lesson-level instructional pattern that organizes a computational practice into three scheduled sessions: a theoretical lecture with a worked example, a spreadsheet session introducing the open-source tool, and a si..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: roberto-serrano-lópez-2013
    resource: "https://arxiv.org/abs/1310.6160"
    title: "Roberto Serrano-López, Santiago Cuesta-López, Oscar Tapia-Júdez, Jorge Fradera. (2013). Physics of non-steady state diffusion of lightweight atoms in a heavy atom matrix. Introducing an open-source tool for simulated-experiments in fluid mechanics. arXiv preprint. https://arxiv.org/abs/1310.6160"
    author: Roberto Serrano-López, Santiago Cuesta-López, Oscar Tapia-Júdez, Jorge Fradera
---

# Three-session simulated-experiment programme combining cooperative and guided learning

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A lesson-level instructional pattern that organizes a computational practice into three scheduled sessions: a theoretical lecture with a worked example, a spreadsheet session introducing the open-source tool, and a simulation-plus-validation session. The article states it presents "a teaching plan organized in three sessions that combine cooperative with guided learning methodologies", with students in small groups of 2-3 per computer terminal guided step by step through exercises. Planning is deliberately not constrained to the classroom, since free open-source codes let students install tools on their own desks and continue work off campus.

## Design Implications

### Context
#### Requirements
- Free and open-source codes so students can install and run the tools on their own desktops, ensuring "the accessibility and repeatability of sessions"
- A meditated session structure that sequences prior knowledge, new knowledge, and the skills and attitudes to be developed
#### Constraints
- The OpenFOAM code's UNIX-based structure means that part of the lessons "has to be carefully step-by-step oriented" for learner comprehension

### Target Learners
- undergraduate engineering students

### Learning Goals
- understanding non-steady-state diffusion and Fick's second law
- validation procedures for computational codes

### Claims
- Openfoam Simulated Experiment Validates Hydrogen Diffusion [+M]
- Error Function Spreadsheet Prediction Error [+M]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): Its three sessions run the pattern's arc—students first ground in diffusion theory via a lecture with a worked example, then generate predicted results (spreadsheet error-function solutions), then run the OpenFOAM simulation and validate it against those predictions, adapting the authentication phase from a physical experiment to code validation against the analytical benchmark

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Theory grounding** (ground): [Worked Examples](../elements/worked-examples.md). Attend a theoretical lecture with a worked example to ground in diffusion theory.
2. **Spreadsheet prediction** (predict): [Prediction](../elements/prediction.md). Generate predicted error-function solutions in a spreadsheet while being introduced to the open-source tool.
3. **Simulation & validation** (simulate & validate): [Simulation](../elements/simulation.md). Run the OpenFOAM simulation and validate the code against the spreadsheet predictions.

## Related Designs
- 

## Examples
-

## Key Sources
- Roberto Serrano-López, Santiago Cuesta-López, Oscar Tapia-Júdez, Jorge Fradera. (2013). Physics of non-steady state diffusion of lightweight atoms in a heavy atom matrix. Introducing an open-source tool for simulated-experiments in fluid mechanics. arXiv preprint. https://arxiv.org/abs/1310.6160
