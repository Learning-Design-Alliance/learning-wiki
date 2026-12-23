---
type: strategy
id: livelier-llm-sentence-simulation-strategy
title: Generate and modify in-class physics simulations by typing one sentence to an LLM, with the result placed on the slide in repositionable, click-revealed pieces
description: The teacher types one sentence into Livelier (for example, about a ball falling with air resistance, a drag slider, and a velocity graph); Livelier wraps it in the instructions an LLM needs, the teacher pastes the req...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: larry-engelhardt-2026
    resource: "https://arxiv.org/abs/2612.09064"
    title: "Larry Engelhardt, Francis Marion University, Florence, SC. (2026). Livelier: Presentation Slides, Simulations, Experimental Measurements, and Class Polls—All in One App and on Student Devices. Submitted to The Physics Teacher. https://arxiv.org/abs/2612.09064"
    author: Larry Engelhardt, Francis Marion University, Florence, SC
---

# Generate and modify in-class physics simulations by typing one sentence to an LLM, with the result placed on the slide in repositionable, click-revealed pieces

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The teacher types one sentence into Livelier (for example, about a ball falling with air resistance, a drag slider, and a velocity graph); Livelier wraps it in the instructions an LLM needs, the teacher pastes the request into any LLM and pastes the answer back, and the simulation appears on the slide in pieces that can be repositioned, resized, and faded in on separate clicks. Changing a simulation takes one more sentence, and the pieces keep their places. This works on a teacher's own simulations and on Open Source Physics simulations.

## Design Implications

### Context
#### Requirements
- The teacher must paste the wrapped request into an LLM's chat and paste the answer back; each simulation an LLM writes runs in a sandbox with no access to the presentation or the teacher's files
#### Constraints
- Credit travels with every simulation: a Credit button shows its maker, its license, whether AI helped, and any change from the original

### Target Learners
- physics teachers
- undergraduate physics students

### Target Learning Goals
- providing interactive simulations matched to the prediction being tested
- adding sliders or graphs to simulations a teacher already uses

## Claims

- [In one conference-audience poll, 26 of 46 people first said the normal force on a block decreases when a table is tilted; after running a simulation and talking to neighbors, 50 of 52 answered correctly](../claims/livelier-normal-force-prediction-simulation-sequence.md) [+W]

## Related Strategies

- [Use overlapping multi-slide windows and deck-level reconciliation rather than per-slide generation](overlapping-windows-deck-reconciliation-strategy.md)

## Examples
-

## Key Sources
- Larry Engelhardt, Francis Marion University, Florence, SC. (2026). Livelier: Presentation Slides, Simulations, Experimental Measurements, and Class Polls—All in One App and on Student Devices. Submitted to The Physics Teacher. https://arxiv.org/abs/2612.09064
