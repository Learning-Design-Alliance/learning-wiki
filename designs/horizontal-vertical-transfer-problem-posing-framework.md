---
type: design
id: horizontal-vertical-transfer-problem-posing-framework
title: Horizontal and vertical transfer framework for guiding AI-assisted problem posing
description: "The study employs a conceptual framework, adapted from the authors' prior work on transfer of learning and Jonassen's problem-solving framework, in which problem posing proceeds by \"horizontal transfer, where the read..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: lindsay-dawson-2026
    resource: "https://arxiv.org/abs/2608.12523"
    title: "Lindsay Dawson, N. Sanjay Rebello. (2026). Exploring Students' Perceptions of Using Generative AI-Assisted Problem Posing. https://arxiv.org/abs/2608.12523"
    author: Lindsay Dawson, N. Sanjay Rebello
---

# Horizontal and vertical transfer framework for guiding AI-assisted problem posing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The study employs a conceptual framework, adapted from the authors' prior work on transfer of learning and Jonassen's problem-solving framework, in which problem posing proceeds by "horizontal transfer, where the reader takes explicit information from the problem and tries to align it with pre-created knowledge structures, and vertical transfer, where a reader actively recognizes features of a situation, activating and applying prior knowledge". Horizontal transfer changes a problem's representation or context while keeping the approach the same; vertical transfer alters complexity and requires applying concepts more deeply. The framework was taught in the training video to give students a theoretically grounded basis for posing problems with Gen AI as a guide.

## Design Implications

### Context
#### Requirements
- Students receive training that introduces the framework and prompt-engineering techniques before posing problems
#### Constraints
- In prior studies students were not trained with a conceptual framework for posing new problems; this study adapts one to fill that gap

### Target Learners
- prospective engineering majors in first-semester calculus-based physics

### Learning Goals
- transfer of learning in physics problem solving
- problem-posing skills

### Claims
- [Students hold generally positive attitudes toward Gen AI-assisted problem posing, with a minority mixed or negative](../claims/generally-positive-attitudes-gen-ai-problem-posing.md) [+M]

## Patterns Used
- [Transfer of Learning](../principles/transfer-of-learning.md): problem posing proceeds by horizontal transfer (new context, same approach) and vertical transfer (greater complexity, deeper concepts)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Framework and prompt training** (prepare): [Conceptual Scaffolding](../elements/conceptual-scaffolding.md). Receive training that introduces the horizontal/vertical transfer framework and prompt-engineering techniques before posing any problems.
2. **Horizontal transfer posing** (pose): [Question Formulation](../elements/question-formulation.md). With Gen AI as a guide, pose a new problem by changing its representation or context while keeping the approach the same.
3. **Vertical transfer posing** (deepen): [Question Formulation](../elements/question-formulation.md). With Gen AI as a guide, pose a problem that alters complexity and requires applying concepts more deeply.

## Principles Applied
- [Transfer of Learning](../principles/transfer-of-learning.md)

## Related Designs
- [Three-phase Gen AI problem-posing activity](three-phase-gen-ai-problem-posing-activity.md) — the activity in which students applied this framework
- [Prompt engineering training before Gen AI self-study](../strategies/prompt-engineering-training-before-gen-ai-self-study.md)

## Examples
-

## Key Sources
- Lindsay Dawson, N. Sanjay Rebello. (2026). Exploring Students' Perceptions of Using Generative AI-Assisted Problem Posing. https://arxiv.org/abs/2608.12523
