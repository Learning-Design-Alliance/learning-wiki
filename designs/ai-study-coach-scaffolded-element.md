---
type: design
id: ai-study-coach-scaffolded-element
title: "AI Study Coach: a notebook-embedded scaffolded AI tutor with two modes and four session constraints"
description: The AI Study Coach is an AI tool built into Jupyter-notebook laboratory sessions so students can consult it without leaving the task.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: azimi-2026
    title: "Azimi, S. (2026). AI Literacy over Tool Design: A Mixed-Methods Study of Scaffolded versus Unrestricted Generative AI in Programming Education. Delft University of Technology."
    author: Azimi, S
---

# AI Study Coach: a notebook-embedded scaffolded AI tutor with two modes and four session constraints

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The AI Study Coach is an AI tool built into Jupyter-notebook laboratory sessions so students can consult it without leaving the task. It operates in two modes: Explainer mode, in which it "explained analytic outputs and the design choices behind the code", and Debugger mode, which gives stepwise hints from general to specific without generating code. Four constraints apply each session: a 25-hint budget, a fifteen-minute AI-use limit, an end-of-session written reflection, and tagging of AI-sourced code. Together these constituted the scaffold under study.

## Design Implications

### Context
#### Requirements
- Integration into the notebook environment so consultation happens within the laboratory task
- Teaching-team visibility of tagged AI-sourced code for the scaffold to be monitorable
#### Constraints
- The article's results say nothing about scaffolds in general, only that this particular scaffold did not produce the assumed learning advantage

### Target Learners
- master's-level students in a data analytics and machine learning course with varied prior programming experience

### Learning Goals
- data analysis and machine learning practice: understanding analytic outputs, debugging code, and responsible AI use

### Claims
- [Scaffolded Coach No Assignment Performance Advantage](../claims/scaffolded-coach-no-assignment-performance-advantage.md) [~M]
- [Coach Condition Higher Confidence Gains](../claims/coach-condition-higher-confidence-gains.md) [+M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): Running the notebook-embedded AI coach as a software tutor whose giving is constrained (no code generation in Debugger mode, 25-hint budget, 15-minute limit) so the student keeps doing the reasoning, with unaided assignment performance and reflection used to judge the scaffold

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Notebook lab task** (practice): no wiki element named. Carry out the data analytics and machine learning laboratory work inside Jupyter with the coach reachable without leaving the task.
2. **Explainer mode** (explain): [Provide guidance](../elements/provide-guidance.md). Consult the coach to explain analytic outputs and the design choices behind the code.
3. **Debugger mode** (hint): [Coaching](../elements/coaching.md). Request stepwise debugging hints that move from general to specific without generating code, drawing down the 25-hint budget within the fifteen-minute limit.
4. **Tag AI-sourced code** (mark provenance): no wiki element named. Tag code the coach contributed so the teaching team can monitor AI use.
5. **End-of-session reflection** (reflect): no wiki element named. Write the required reflection that closes out the session's coach use.

## Related Designs
- 

## Examples
-

## Key Sources
- Azimi, S. (2026). AI Literacy over Tool Design: A Mixed-Methods Study of Scaffolded versus Unrestricted Generative AI in Programming Education. Delft University of Technology. [doi:10.48550/arxiv.2609.16784](https://doi.org/10.48550/arxiv.2609.16784)
