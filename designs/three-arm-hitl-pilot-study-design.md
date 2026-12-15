---
type: design
id: three-arm-hitl-pilot-study-design
title: Three-arm pilot study design for HITL control training in an undergraduate CS laboratory course
description: The article proposes a pilot study embedded in a normal undergraduate CS laboratory instructional setting using a standard IDE and an AI coding assistant.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: mark-dranias-and-adam-whitley-2025
    title: Mark Dranias and Adam Whitley. (2025). Human-in-the-Loop Control of Objective Drift in LLM-Assisted Computer Science Education.
    author: Mark Dranias and Adam Whitley
---

# Three-arm pilot study design for HITL control training in an undergraduate CS laboratory course

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes a pilot study embedded in a normal undergraduate CS laboratory instructional setting using a standard IDE and an AI coding assistant. The "three-arm design" assigns course sections/lab groups to minimize contamination: Arm 1 is unstructured AI use, Arm 2 is HITL control training, and Arm 3 adds injected drift. All arms complete two instructional lab projects, a common evaluation lab (RQ1, no injected drift, AI access for all), and a traditional assessment (RQ2) with questions on the drift-targeted concepts. Data include planning artifacts, version-control histories, de-identified AI interaction logs, final code submissions, and aggregated assessment results.

## Design Implications

### Context
#### Requirements
- Study arms divide course sections/lab groups to minimize contamination; all participants complete the same programming tasks and assessments
#### Constraints
- Analyses emphasize estimated effects and confidence intervals rather than causal inference because assignment is at section level

### Target Learners
- undergraduate computer science students

### Learning Goals
- AI-assisted coding performance; concept learning of drift-targeted curricular topics

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Arm assignment** (assigns condition): no wiki element named. Is placed in a course section/lab group arm — unstructured AI use, HITL control training, or added drift.
2. **Instructional lab projects** (practice): no wiki element named. Completes two instructional lab projects with the AI coding assistant under their arm's condition.
3. **Common evaluation lab** (assesses performance): [Performance-Based Assessment](../elements/performance-based-assessment.md). Completes a common evaluation lab with AI access for all and no injected drift.
4. **Traditional assessment** (assesses concepts): [Summative Assessment](../elements/summative-assessment.md). Takes a traditional assessment with questions on the drift-targeted concepts.

## Related Designs
- 

## Examples
-

## Key Sources
- Mark Dranias and Adam Whitley. (2025). Human-in-the-Loop Control of Objective Drift in LLM-Assisted Computer Science Education.
