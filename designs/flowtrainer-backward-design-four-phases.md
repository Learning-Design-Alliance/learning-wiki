---
type: design
id: flowtrainer-backward-design-four-phases
title: Backward design combined with a four-phase instructional framework (Introduction, Presentation, Practice, Application) for planning iVR learning units
description: "The article's planning framework starts from desired learning outcomes and works \"backwards\" to identify objectives, skills, assessment criteria, and finally a sequence of learning activities."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: ananya-ipsita-2025
    resource: "https://arxiv.org/abs/2505.01886"
    title: "Ananya Ipsita, Ramesh Kaki, Mayank Patel, Asim Unmesh, Kylie A Peppler, and Karthik Ramani. (2025). Interactive authoring of outcome-oriented lesson plans for immersive Virtual Reality training. https://arxiv.org/abs/2505.01886"
    author: Ananya Ipsita, Ramesh Kaki, Mayank Patel, Asim Unmesh, Kylie A Peppler, and Karthik Ramani
---

# Backward design combined with a four-phase instructional framework (Introduction, Presentation, Practice, Application) for planning iVR learning units

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article's planning framework starts from desired learning outcomes and works "backwards" to identify objectives, skills, assessment criteria, and finally a sequence of learning activities. Activities are grouped into "the four instructional phases of Introduction, Presentation, Practice, and Application," a framework the authors say is common across instructional design models and integrates easily with Backward design. Each phase carries guiding principles: Introduction activates prior experience and sets expectations, Presentation distinguishes need-to-know content, Practice scaffolds skills with cues and feedback, and Application mimics real-world tasks. FlowTrainer's LLM interaction follows this hierarchy when generating lesson plans.

## Design Implications

### Context
#### Requirements
- Learning activities must first be developed and stored in a library by VR developers, framed via Backward design from overarching learning outcomes.
#### Constraints
- Configurable parameters of activities are limited to timing, message, and hint settings in the current version.

### Target Learners
- Adult manufacturing trainees learning MIG welding basics

### Learning Goals
- Outcome-aligned lesson planning for skill training
- Welding safety, equipment, wire-change maintenance, and Tee joint welding skills

### Claims
- [Flowtrainer Higher Sus Complex Tasks](../claims/flowtrainer-higher-sus-complex-tasks.md) [+M]
- [Flowtrainer Mental Workload Decreases Complexity](../claims/flowtrainer-mental-workload-decreases-complexity.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introduction** (activates): [Recall prior knowledge](../elements/recall-prior-knowledge.md). Activates prior experience and sets expectations for the learning unit.
2. **Presentation** (presents): no wiki element named. Distinguishes and delivers the need-to-know content of the unit.
3. **Practice** (scaffolds): [Guided Practice](../elements/guided-practice.md). Scaffolds skills with cues and feedback as learners attempt tasks.
4. **Application** (applies): [Application](../elements/application.md). Has learners perform tasks that mimic real-world work.

## Related Designs

- [A-SMART–aligned backward-design framework integrating cognitive load and multimedia learning principles for AI assessment generation](asmart-backward-design-ai-assessment-framework.md)

## Examples
-

## Key Sources
- Ananya Ipsita, Ramesh Kaki, Mayank Patel, Asim Unmesh, Kylie A Peppler, and Karthik Ramani. (2025). Interactive authoring of outcome-oriented lesson plans for immersive Virtual Reality training. https://arxiv.org/abs/2505.01886
