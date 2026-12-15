---
type: design
id: interactive-tutorial-step-cycle
title: Tutorial step cycle of pre-text, interactive action, dynamically updated visualization, and post-text
description: "Each of the tutorials is divided into steps connected by a series of mathematical equations deriving a concept, and each step follows a recurring cycle: \"Each step starts with a pre-text that explains what they can ex..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: yuhao-zhu-2023
    resource: "https://arxiv.org/abs/2301.09788"
    title: "Yuhao Zhu. (2023). Teaching Color Science to EECS Students Using Interactive Tutorials: Tools and Lessons. arXiv. https://arxiv.org/abs/2301.09788"
    author: Yuhao Zhu
---

# Tutorial step cycle of pre-text, interactive action, dynamically updated visualization, and post-text

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Each of the tutorials is divided into steps connected by a series of mathematical equations deriving a concept, and each step follows a recurring cycle: "Each step starts with a pre-text that explains what they can expect to get out of the step." Students then perform an action, such as interacting with a visual plot or pressing a button, after which new data are interactively visualized so students see the impact of their actions, and a post-text usually explains the results. While a main narrative drives each tutorial, students are given freedom to explore uncommon cases on their own.

## Design Implications

### Context
#### Requirements
- Interactive plots that both visualize the concept and allow students to explore different aspects of it; each step is connected by a series of mathematical equations deriving a concept.
#### Constraints
- The pattern is described for web tutorials embedded in a course module on color science, built with modern visualization packages.

### Target Learners
- undergraduate and graduate EECS students

### Learning Goals
- deriving color science concepts from first principles
- building intuitive geometric understanding of 3D color concepts

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-text** (orient): [Advance Organizers](../elements/advance-organizers.md). Reads a pre-text that explains what they can expect to get out of the step.
2. **Interactive action** (act): no wiki element named. Performs an action such as interacting with a visual plot or pressing a button.
3. **Live visualization** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Sees new data interactively visualized so the impact of their actions is visible.
4. **Post-text** (explain): [Direct instruction](../elements/direct-instruction.md). Reads a post-text that explains the results of the action.
5. **Free exploration** (explore): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Explores uncommon cases on their own alongside the main narrative.

## Related Designs
- 

## Examples
-

## Key Sources
- Yuhao Zhu. (2023). Teaching Color Science to EECS Students Using Interactive Tutorials: Tools and Lessons. arXiv. https://arxiv.org/abs/2301.09788
