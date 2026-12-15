---
type: design
id: learning-context-engine-mastery-spacing-helpseeking
title: "Learning-context personalization engine: mastery, spacing, and help-seeking signals guide when and how AI assistance is delivered"
description: "The article's learning-context modeling approach maintains student-level learning state to tailor support and sequencing."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: misan-paul-etchie-2026
    resource: "https://arxiv.org/abs/2606.07544"
    title: "Misan Paul Etchie, Olutosin Taiwo. (2026). AI-Integrated Learning Management System for Middle School: A Longitudinal Study of Learning Outcomes Through High School and Beyond. https://arxiv.org/abs/2606.07544"
    author: Misan Paul Etchie, Olutosin Taiwo
---

# Learning-context personalization engine: mastery, spacing, and help-seeking signals guide when and how AI assistance is delivered

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's learning-context modeling approach maintains student-level learning state to tailor support and sequencing. The engine 'aggregates signals such as mastery by concept, attempt history, time-on-task, spacing intervals, and help-seeking behavior', and on that basis determines when to recommend review, when to escalate to teacher attention, and what scaffolding type fits the student's current context. This operationalizes feedback, self-regulated help-seeking, and spaced-practice mechanism families from the learning sciences inside the LMS.

## Design Implications

### Context
#### Requirements
- Item-level assessment so performance can be interpreted at the level of specific concepts and skills
- Logging of attempts, revisions, hint usage, and AI interaction metadata
#### Constraints
- 

### Target Learners
- Middle school students

### Learning Goals
- Skill mastery and retention
- Self-regulated learning and effective help-seeking

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Signal aggregation** (assess): [Assess performance](../elements/assess-performance.md). Aggregates mastery, attempt-history, time-on-task, spacing, and help-seeking signals into a student-level learning state.
2. **Spaced review** (sequence review): [Spaced Repetition](../elements/spaced-repetition.md). Recommends review when the student's spacing intervals indicate material is due.
3. **Teacher escalation** (escalate): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Surfaces students whose signals warrant instructor attention to the teacher.
4. **Tailored scaffolding** (scaffold): [Provide guidance](../elements/provide-guidance.md). Delivers the scaffolding type that fits the student's current context.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)
- [Help Seeking](../principles/help-seeking.md)
- [Personalization](../principles/personalization.md)

## Related Designs

- [Intelligent tutoring systems as three-model architectures operationalizing formative assessment](its-three-core-components-architecture.md)

## Examples
-

## Key Sources
- Misan Paul Etchie, Olutosin Taiwo. (2026). AI-Integrated Learning Management System for Middle School: A Longitudinal Study of Learning Outcomes Through High School and Beyond. https://arxiv.org/abs/2606.07544
