---
type: design
id: no-code-vibe-coding-research-platform
title: Purpose-built no-code vibe-coding research platform for controlled experimentation
description: A custom web platform built for controlled study of LLM-native software creation.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: sverrir-thorgeirsson-theo-b-weidmann
    resource: "https://doi.org/10.1145/3772318.3791666"
    title: "Sverrir Thorgeirsson, Theo B. Weidmann, and Zhendong Su. 2026. Computer Science Achievement and Writing Skills Predict Vibe Coding Proficiency. Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26). https://doi.org/10.1145/3772318.3791666"
---

# Purpose-built no-code vibe-coding research platform for controlled experimentation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A custom web platform built for controlled study of LLM-native software creation. Unlike commercial tools, "our own platform deliberately conceals the code entirely, consistent with the original definition of vibe coding", retaining a chat window on the left and app preview on the right, with rollback, a blurred live stream of model output, task descriptions, and a timer. It was informed by a survey of Replit, Cursor, Lovable, and Bolt, runs on Claude Sonnet 4 with a diff-based update mechanism, and logs feature exploration of sample applications to support reproducible, privacy-compliant evaluation.

## Design Implications

### Context
#### Requirements
- The integrated AI model must not retain participant inputs or train on participants' prompts, per the ethics committee's data-protection requirements.
#### Constraints
- Exposing source code is intentionally avoided, as it would introduce an additional interaction mode and risk confounding the pure vibe-coding construct.

### Target Learners
- tertiary-level students in controlled laboratory studies

### Learning Goals
- measuring proficiency in iterative, behavior-guided natural-language programming

### Claims
- 

## Patterns Used
- [Structured AI Prompting Cycle](../patterns/structured-ai-prompting-cycle.md): Participants work through a repeating cycle on the platform: they craft natural-language prompts from the task description, observe the AI-generated app behavior in the preview, judge it against the task's behavioral goals, and refine their next prompt (with diff updates and rollback) — i.e., iterative, behavior-guided prompt-refine loops

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Craft prompt** (produce): [Practice](../elements/practice.md). Craft natural-language prompts from the task description.
2. **Observe preview** (observe): [Immediate Feedback](../elements/immediate-feedback.md). Observe the AI-generated app behavior in the preview.
3. **Judge behavior** (assess): [Self-Assessment](../elements/self-assessment.md). Judge the generated app's behavior against the task's behavioral goals.
4. **Refine prompt** (refine): no wiki element named. Refine their next prompt with diff updates and rollback, continuing the repeating cycle.

## Related Designs

- [Custom LLM practice platform with validated offloading classifier for extent-of-support labeling](llm-practice-platform-offloading-classifier.md)
- [Spec-Driven Development (SDD): a development methodology in which AI agents generate code from structured specification documents that developers must verify](spec-driven-development-sdd-methodology.md)

## Examples

- [Expert-vetted assessment suite of GUI-oriented vibe-coding tasks with scoring criteria](../products/expert-vetted-assessment-suite-of-gui-oriented-vibe-coding-tasks-with-scoring-criteria.md): the expert-vetted task suite and scoring criteria used on the platform

## Key Sources
- Sverrir Thorgeirsson, Theo B. Weidmann, and Zhendong Su. 2026. Computer Science Achievement and Writing Skills Predict Vibe Coding Proficiency. Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems (CHI '26). https://doi.org/10.1145/3772318.3791666
