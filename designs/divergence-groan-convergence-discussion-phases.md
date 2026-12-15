---
type: design
id: divergence-groan-convergence-discussion-phases
title: Divergence-groan-convergence participatory decision-making structure for group ethics discussion
description: "The system structures each discussion stage around a participatory decision-making model comprising \"divergence (generating diverse ideas), groan (struggling with differences), and convergence (narrowing down to share..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: seo-2026
    resource: "https://arxiv.org/abs/2609.11529"
    title: "Seo, Y., Jang, S., Park, H., Gutierrez, R. S., Seering, J., & Lee, U. (2026). Ethics Training Agents: Facilitating Group-Based Ethics Education with Role-Playing and Discussion for Ethical Reflection and Exploration. https://arxiv.org/abs/2609.11529"
    author: "Seo, Y., Jang, S., Park, H., Gutierrez, R. S., Seering, J., & Lee, U"
---

# Divergence-groan-convergence participatory decision-making structure for group ethics discussion

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The system structures each discussion stage around a participatory decision-making model comprising "divergence (generating diverse ideas), groan (struggling with differences), and convergence (narrowing down to shared decisions)." Each stage cycles through Idea-gathering (90 seconds of free idea presentation), Deliberation and Questioning (alternating turn-based phases), and Wrap-up (key idea selection). This structure was adapted from Kaner et al. and applied to all stages except Write Reviews, where participants write individually.

## Design Implications

### Context
#### Requirements
- A facilitator (human or LLM) to manage phase transitions, speaking turns through stacking, and time management
#### Constraints
- Some participants noted the stacking-based turn format limited opportunities for in-depth exploration of a single idea

### Target Learners
- Undergraduate STEM students in group-based ethics education

### Learning Goals
- Structured ethical deliberation covering diverse perspectives within limited time

### Claims
- [Llm Facilitator Pace Coherence](../claims/llm-facilitator-pace-coherence.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Idea-gathering** (diverge): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). Generates diverse ideas through 90 seconds of free idea presentation.
2. **Deliberation and Questioning** (deliberate): [Structured Discussion](../elements/structured-discussion.md). Struggles with differences by questioning and deliberating in alternating turn-based phases.
3. **Wrap-up** (converge): [Collaborative Decision-Making](../elements/collaborative-decision-making.md). Narrows down to shared decisions by selecting key ideas.

## Related Designs
- 

## Examples
-

## Key Sources
- Seo, Y., Jang, S., Park, H., Gutierrez, R. S., Seering, J., & Lee, U. (2026). Ethics Training Agents: Facilitating Group-Based Ethics Education with Role-Playing and Discussion for Ethical Reflection and Exploration. https://arxiv.org/abs/2609.11529. [doi:10.48550/arxiv.2609.11529](https://doi.org/10.48550/arxiv.2609.11529)
