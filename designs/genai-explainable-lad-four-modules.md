---
type: design
id: genai-explainable-lad-four-modules
title: GenAI-supported explainable learning analytics dashboard with four SRL-grounded modules
description: "A learning analytics dashboard for human-AI collaborative academic abstract writing with four modules: preparation (radar-chart target setting), writing progress monitoring (bar charts scored by a backend DeepSeek-R1..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: angxuan-chen-2024
    resource: "https://scholar.google.com/scholar?q=When+learning+analytics+dashboard+is+explainable"
    title: "Angxuan Chen. (2024). When learning analytics dashboard is explainable: An exploratory study on the effect of GenAI-supported learning analytics dashboard. https://scholar.google.com/scholar?q=When+learning+analytics+dashboard+is+explainable"
    author: Angxuan Chen
---

# GenAI-supported explainable learning analytics dashboard with four SRL-grounded modules

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A learning analytics dashboard for human-AI collaborative academic abstract writing with four modules: preparation (radar-chart target setting), writing progress monitoring (bar charts scored by a backend DeepSeek-R1 model), reflection (scores overlaid with initial targets), and AI dialogue quality monitoring. The dashboard is "specifically designed to support students in human -AI collaborative academic writing tasks" and was evaluated with thirty-nine randomly assigned university students.

## Design Implications

### Context
#### Requirements
- Requires a backend large language model (DeepSeek-R1) with task-specific prompts to automate progress evaluation and scoring
- Requires a source paper with its abstract removed so students co-write the abstract with a GenAI
#### Constraints
- Evaluated with non-native English-speaking university students on a single academic abstract writing task

### Target Learners
- non-native English-speaking university students

### Learning Goals
- academic abstract writing
- self-regulated learning in writing

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Preparation** (target setting): no wiki element named. Sets targets for the abstract-writing task on a radar chart before writing begins.
2. **Writing progress monitoring** (monitored practice): [Assess performance](../elements/assess-performance.md). Co-writes the abstract with a GenAI while bar charts scored by a backend DeepSeek-R1 model track writing progress.
3. **Reflection** (reflection): no wiki element named. Overlays progress scores with the initial targets to judge their own writing progress.
4. **AI dialogue quality monitoring** (quality monitoring): no wiki element named. Monitors the quality of the learner's dialogue with the GenAI during the collaboration.

## Related Designs
- 

## Examples
-

## Key Sources
- Angxuan Chen. (2024). When learning analytics dashboard is explainable: An exploratory study on the effect of GenAI-supported learning analytics dashboard. https://scholar.google.com/scholar?q=When+learning+analytics+dashboard+is+explainable
