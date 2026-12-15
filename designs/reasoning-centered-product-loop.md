---
type: design
id: reasoning-centered-product-loop
title: "Reasoning-Centered Product Loop: Orient, Visualize, Repair, Retrieve, Verify"
description: A five-part design framework the authors propose for educational AI, moving beyond answer delivery.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: harry-feng-yuan-tian-and
    resource: "https://arxiv.org/abs/2607.01692"
    title: "Harry Feng, Yuan Tian, and Erica Zhao. 2026. From Answer Generators to Reasoning Facilitators: Designing AI Tutors for Mathematical Reasoning in High-Stakes Environments. https://arxiv.org/abs/2607.01692"
---

# Reasoning-Centered Product Loop: Orient, Visualize, Repair, Retrieve, Verify

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 4 studies (4 design), `q2` · 0 of 4 report an effect size

## Description
A five-part design framework the authors propose for educational AI, moving beyond answer delivery. It holds that educational AI "should not hide answers under the guise of preventing cheating" but make answer access an entry point into reasoning; treat text and diagrams as one synchronized reasoning object; use contextual step-specific repair buttons; shift similar-problem recommendations into delayed spaced-retrieval workflows; and expose curriculum-fit signals before asking students to trust output. It emerged from the AITutor field deployment.

## Design Implications

### Context
#### Requirements
- AI output must be decomposable into inspectable steps with curriculum-fit signals exposed before trust is requested
#### Constraints
- Evidence currently covers interaction behavior and perceived support, not measured learning gains; validated only in a 12-day deployment with 12 junior-high students in an exam-oriented Chinese context

### Target Learners
- junior-high students preparing for high-stakes exams

### Learning Goals
- mathematical reasoning inspection, local repair, and delayed retrieval

### Claims
- [Answer First Checking As Self Regulated Diagnostic Checkpoint](../claims/answer-first-checking-as-self-regulated-diagnostic-checkpoint.md) [+M]
- [Curriculum Fit Determines Trust Investment](../claims/curriculum-fit-determines-trust-investment.md) [+M]
- [Transfer Practice Timing Mismatch Delayed Review](../claims/transfer-practice-timing-mismatch-delayed-review.md) [+M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): students commit to their own solution attempt, then reveal the AI's answer as a diagnostic checkpoint, compare it against their own step-by-step work, judge where their reasoning diverges, and repair the identified step before delayed retrieval practice re-tests it

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Orient** (calibrate trust): [Resource Evaluation](../elements/resource-evaluation.md). Check the exposed curriculum-fit signal to judge whether the AI output is worth trusting before engaging with it.
2. **Visualize** (inspect reasoning): no wiki element named. Read the answer not as a shortcut but as the entry point into inspectable, step-decomposed reasoning.
3. **Repair** (fix locally): [Model Revision](../elements/model-revision.md). Revise a specific step of their own reasoning using the contextual step-specific repair buttons.
4. **Retrieve** (delayed practice): [Retrieval Practice](../elements/retrieval-practice.md). Revisit similar problems later in a spaced-retrieval workflow instead of getting them immediately.
5. **Verify** (self-diagnose): [Self-Assessment](../elements/self-assessment.md). Check their own work against the visible answer as a self-regulated diagnostic checkpoint.

## Related Designs
- 

## Examples
-

## Key Sources
- Harry Feng, Yuan Tian, and Erica Zhao. 2026. From Answer Generators to Reasoning Facilitators: Designing AI Tutors for Mathematical Reasoning in High-Stakes Environments. https://arxiv.org/abs/2607.01692
