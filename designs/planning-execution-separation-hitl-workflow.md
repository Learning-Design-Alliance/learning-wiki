---
type: design
id: planning-execution-separation-hitl-workflow
title: Two-stage planning-then-execution workflow with objective specifications and world-model constraints
description: "The curriculum \"separates problem solving into planning and execution phases\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: mark-dranias-and-adam-whitley-2025
    title: Mark Dranias and Adam Whitley. (2025). Human-in-the-Loop Control of Objective Drift in LLM-Assisted Computer Science Education.
    author: Mark Dranias and Adam Whitley
---

# Two-stage planning-then-execution workflow with objective specifications and world-model constraints

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The curriculum "separates problem solving into planning and execution phases". In the planning stage, before substantial AI code generation, students produce an objective specification (quality measures, acceptance criteria checklists) and world model constraints (task scope, libraries, architectures, permitted approaches), iteratively refined with instructor feedback into a project instruction file attached to the LLM context. In the execution stage, students implement with AI assistance within those bounds, monitor outputs against the artifacts, treat violations as control failures, and correct to produce a compliant deliverable.

## Design Implications

### Context
#### Requirements
- Planning artifacts must be produced and refined with instructor feedback before any substantial AI code generation
#### Constraints
- The workflow differs across study arms in instruction only, not in tasks or AI tool access

### Target Learners
- undergraduate computer science students

### Learning Goals
- specifying acceptance criteria and architectural constraints prior to code generation; monitoring AI outputs for specification compliance

### Claims
- 

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): gating AI-assisted implementation: students first author the acceptance criteria and world-model constraints that define the AI's permitted role, the LLM then generates only within those bounds, and students monitor every output against the specification, treating violations as control failures before accepting a compliant deliverable

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Planning** (specify): [Criteria Development](../elements/criteria-development.md). Produce an objective specification and world-model constraints before any substantial AI code generation.
2. **Instructor refinement** (refine): [Feedback](../elements/feedback.md). Iteratively refine the planning artifacts with instructor feedback into a project instruction file attached to the LLM context.
3. **Execution** (implement): [Act](../elements/act.md). Implement with AI assistance within the bounds set by the planning artifacts.
4. **Compliance monitoring** (verify compliance): [Self-Assessment](../elements/self-assessment.md). Monitor outputs against the artifacts, treating violations as control failures, and correct to produce a compliant deliverable.

## Related Designs
- 

## Examples
-

## Key Sources
- Mark Dranias and Adam Whitley. (2025). Human-in-the-Loop Control of Objective Drift in LLM-Assisted Computer Science Education.
