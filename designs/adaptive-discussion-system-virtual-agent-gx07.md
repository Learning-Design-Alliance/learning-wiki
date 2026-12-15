---
type: design
id: adaptive-discussion-system-virtual-agent-gx07
title: Adaptive discussion system with virtual agent GX07 providing categorized diverse views
description: "An adaptive discussion system in which a virtual agent (ID GX07) joins two students in a timed online discussion, automatically identifies the category of each contribution \"mainly by keyword matching\", and offers sem..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: gao-h-2022
    resource: "https://doi.org/10.3389/fpsyg.2022.997522"
    title: "Gao H, Yang L, Xu S and Hu X (2022). The double-edged sword effect of argumentative scaffolding on group discussion in an adaptive discussion system. Front. Psychol. 13:997522. https://doi.org/10.3389/fpsyg.2022.997522"
    author: Gao H, Yang L, Xu S and Hu X
---

# Adaptive discussion system with virtual agent GX07 providing categorized diverse views

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
An adaptive discussion system in which a virtual agent (ID GX07) joins two students in a timed online discussion, automatically identifies the category of each contribution "mainly by keyword matching", and offers semantically diverse views drawn from an eight-category corpus of typical viewpoints; in the experimental condition it additionally asks for agreement and reasons. All experimental stages ran on this platform.

## Design Implications

### Context
#### Requirements
- A corpus of typical views grouped into categories for the agent to draw from
- Automatic categorization of participants' current contributions by keyword matching
#### Constraints
- The automatic classification was limited to eight predetermined types
- Consistency between computer and manual marking was 0.79

### Target Learners
- college undergraduates

### Learning Goals
- effective group discussion
- idea generation and argumentative knowledge construction

### Claims
- [Argumentative Scaffolding Increased Agent Keyword Centrality](../claims/argumentative-scaffolding-increased-agent-keyword-centrality.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Join timed discussion** (discuss): [Peer Discussion](../elements/peer-discussion.md). Two students discuss online together with virtual agent GX07.
2. **Contribute and be categorized** (categorize): no wiki element named. Each student contribution is automatically assigned a category by keyword matching.
3. **Receive diverse views** (broaden): no wiki element named. The agent offers semantically diverse views from its eight-category corpus of typical viewpoints.
4. **Agree and give reasons** (argue): [Argumentation](../elements/argumentation.md). The agent asks students for agreement and reasons in the experimental condition.

## Related Designs
- 

## Examples
-

## Key Sources
- Gao H, Yang L, Xu S and Hu X (2022). The double-edged sword effect of argumentative scaffolding on group discussion in an adaptive discussion system. Front. Psychol. 13:997522. https://doi.org/10.3389/fpsyg.2022.997522
