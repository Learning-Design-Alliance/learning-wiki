---
type: design
id: aimas8-adaptive-assessment-system
title: "AIMAS-8: AI-based adaptive mathematical assessment system for Grade 8"
description: AIMAS-8 (AI-Based Adaptive Mathematical Assessment System for Grade 8) is a design specified in this protocol, not an existing product.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-01
sources:
  - id: ayasrah-2026
    resource: "https://doi.org/10.3390/educsci16111942"
    title: "Ayasrah, K.; Hasan, R.; Alasem, R. (2026). Effectiveness of an AI-Based Adaptive Assessment System for Conceptual Mastery in Grade 8 Mathematics: Protocol for a Cluster-Randomised Trial with Simulation-Based Design Checks. Educ. Sci. 16(11), 1942. https://doi.org/10.3390/educsci16111942"
    author: Ayasrah, K.; Hasan, R.; Alasem, R
---

# AIMAS-8: AI-based adaptive mathematical assessment system for Grade 8

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
AIMAS-8 (AI-Based Adaptive Mathematical Assessment System for Grade 8) is a design specified in this protocol, not an existing product. It has six components in three layers: a student interface, a knowledge graph mapping eight linear-relationships concepts, a dynamic 2PL learner model with explicit posterior uncertainty, an adaptation engine, a feedback engine with expert-authored misconception tags and a three-level hint ladder, and a teacher dashboard with logged overrides. Its "distinguishing combination is an uncertainty-explicit dynamic IRT model, prerequisite-aware item selection with a coverage floor, controlled expert-authored feedback, and an independent outcome assessment."

## Design Implications

### Context
#### Requirements
- The same item bank is used in both trial arms so the comparison isolates selection, feedback and teacher information rather than access to different content
- Item parameters are calibrated in the pilot and then fixed; selection weights will be fixed before the trial by simulation on pilot-calibrated parameters
#### Constraints
- It does not provide curriculum-wide tutoring, open-ended dialogue or automatically generated explanations
- No generative AI interacts with students; all student-facing text is written or reviewed by two qualified mathematics teachers

### Target Learners
- Grade 8 mathematics students in schools following the Cambridge Lower Secondary Mathematics framework

### Learning Goals
- Conceptual mastery of the linear-relationships unit (algebraic expressions, expansion, linear equations, inequalities, direct proportion, functions, linear graphs, simultaneous equations)

### Claims
- [Aimas8 Adaptive No Measurement Advantage Simulation](../claims/aimas8-adaptive-no-measurement-advantage-simulation.md) [~M]
- [Aimas8 Prerequisite Gating Reduced Coverage](../claims/aimas8-prerequisite-gating-reduced-coverage.md) [~M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): The design's feedback and adaptation engines implement a software tutoring policy: a three-level hint ladder controls how much the tutor gives away, misconception-tagged feedback keeps the learner doing the reasoning, mastery is judged on an independent unaided outcome assessment rather than assisted practice, and teacher dashboard overrides decide when a human takes over

## Related Designs
- 

## Examples
-

## Key Sources
- Ayasrah, K.; Hasan, R.; Alasem, R. (2026). Effectiveness of an AI-Based Adaptive Assessment System for Conceptual Mastery in Grade 8 Mathematics: Protocol for a Cluster-Randomised Trial with Simulation-Based Design Checks. Educ. Sci. 16(11), 1942. https://doi.org/10.3390/educsci16111942
