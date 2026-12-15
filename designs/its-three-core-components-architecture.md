---
type: design
id: its-three-core-components-architecture
title: Intelligent tutoring systems as three-model architectures operationalizing formative assessment
description: "The article describes ITS as autonomous technologies that continuously assess learners' progress through formative assessment and deliver tailored instructional support."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: sibley-2026
    resource: "https://doi.org/10.1016/j.caeo.2026.100420"
    title: "Sibley, L., Berner, T., & Schmalfeldt, T. (2026). Effectiveness of adaptive versus non-adaptive intelligent tutoring systems in early primary mathematics. Computers and Education Open 11. https://doi.org/10.1016/j.caeo.2026.100420"
    author: "Sibley, L., Berner, T., & Schmalfeldt, T"
---

# Intelligent tutoring systems as three-model architectures operationalizing formative assessment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes ITS as autonomous technologies that continuously assess learners' progress through formative assessment and deliver tailored instructional support. It states that "ITS typically consist of three core components: a domain model (representing the knowledge to be learned), a student model (tracking individual learning progress and misconceptions), and a tutoring model (or pedagogical module) that determines what instructional support to provide". Based on these models, ITS provide individualized support such as hints and error-specific feedback and adapt task sequencing to ensure mastery before progression. In this study the architecture was implemented in a CTAT+TutorShop tutor with Bayesian Knowledge Tracing driving task selection.

## Design Implications

### Context
#### Requirements
- A diagnostic engine enabling real-time adaptations based on students' responses, integrating learner modeling, adaptive task sequencing, and dynamic feedback mechanisms
#### Constraints
- The article notes ITS cannot fully replace the pedagogical sensitivity of human teachers

### Target Learners
- second-grade primary school students

### Learning Goals
- second-grade mathematics: addition and subtraction with and without carrying or borrowing

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Work tutor-selected task** (practice): no wiki element named. Answers second-grade addition and subtraction tasks chosen for them by the tutor.
2. **Continuous assessment** (assess): [Assess performance](../elements/assess-performance.md). Has every response scored in real time as the student model tracks progress and misconceptions.
3. **Tailored support** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receives hints and error-specific feedback while working, as determined by the tutoring model.
4. **Mastery-based progression** (adapt): [Adaptive Mastery Learning](../elements/adaptive-mastery-learning.md). Moves on to new tasks only after the tutor's knowledge tracing shows mastery of the current ones.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs

- [A co-orchestration technology ecosystem combining intelligent tutoring systems, peer tutoring, and a teacher-facing orchestration tool.](element-dynamic-pairing-co-orchestration-ecosystem.md)
- [Closed-loop three-layer interpretable ITS architecture linking multimodal scoring, expressive diagnostics, and conversational coaching](closed-loop-three-layer-interpretable-its-architecture.md)
- [Learning-context personalization engine: mastery, spacing, and help-seeking signals guide when and how AI assistance is delivered](learning-context-engine-mastery-spacing-helpseeking.md)
- [Four-module system architecture for AI-SPs: LLM core, affective computing, personality modulation, and safety guardrails](ai-sp-four-module-system-architecture.md)
- [Precompiled-plan planning and execution framework for course sequencing and delivery](precompiled-plans-course-generation.md)

## Examples
-

## Key Sources
- Sibley, L., Berner, T., & Schmalfeldt, T. (2026). Effectiveness of adaptive versus non-adaptive intelligent tutoring systems in early primary mathematics. Computers and Education Open 11. https://doi.org/10.1016/j.caeo.2026.100420
