---
type: design
id: x1-x2-x3-assessment-pattern
title: The X1-X2-X3 three-part response structure for AI-integrated assessment
description: A three-part response structure for assessments that permit web and GenAI use.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: riasat-islam-and-thomas-roelleke-2026
    resource: "https://arxiv.org/abs/2608.12351"
    title: "Riasat Islam and Thomas Roelleke (2026). Assessment Design in the GenAI Era: The X1-X2-X3 Assessment Pattern for Testing Students' AI Literacy, Learning Outcomes, and Reflection. https://arxiv.org/abs/2608.12351"
    author: Riasat Islam and Thomas Roelleke
---

# The X1-X2-X3 three-part response structure for AI-integrated assessment

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (1 for, 2 mixed) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A three-part response structure for assessments that permit web and GenAI use. X1 requires a sourced extract with evidence: "a concise extract from the sourced answer, source identification, timestamp, and a mandatory full-screen screenshot". X2 requires the student's own answer plus an account of how it differs from the sourced answer. X3 requires a brief reflection on what was learned and a bounded quality rating of the sourced answer with justification. The pattern was stabilized across four deployments and scored with an 18-point rubric mapped across the three fields.

## Design Implications

### Context
#### Requirements
- Mandatory full-screen readable screenshot showing the sourced answer, current question, and student response fields
- Word limits (100 words for X1a, 200 for X2, 100 for X3 in the practice exam) and a reusable rubric applied consistently across markers
#### Constraints
- The design required substantial teaching-team effort shifted into assessment design, evidence checking, and more interpretive marking
- The exam format was very new to students, and early iterations showed incomplete triads and weak reflection

### Target Learners
- second-year undergraduate database systems students in a large cohort (270 students)

### Learning Goals
- database reasoning (SQL, data modeling, normalization)
- AI literacy and evaluative judgement about sourced answers
- transparent, documented tool use

### Claims

- [X123 Made Ai Use Visible Assessable](../claims/x123-made-ai-use-visible-assessable.md) [+M]
- [Only 44.0% of attempted practice-exam triads were substantively complete, and attempts declined across questions](../claims/practice-exam-triad-completion-44-percent.md) [~W]
- [The AI-integrated essay subtotal (mean 0.486) was not trivially maximized relative to the MCQ subtotal (mean 0.767), and module components were descriptively summarized](../claims/genai-coursework-descriptive-attainment.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **X1 sourced extract** (document): no wiki element named. Provide a concise extract from the sourced answer with source identification, timestamp, and a mandatory full-screen screenshot.
2. **X2 own answer** (produce): [Constructed-Response Assessment Items](../elements/constructed-response-assessment-items.md). Write their own answer to the question and account for how it differs from the sourced answer.
3. **X3 reflect and rate** (evaluate): [Resource Evaluation](../elements/resource-evaluation.md). Reflect on what was learned and give a bounded quality rating of the sourced answer with justification.

## Related Designs
- 

## Examples
-

## Key Sources
- Riasat Islam and Thomas Roelleke (2026). Assessment Design in the GenAI Era: The X1-X2-X3 Assessment Pattern for Testing Students' AI Literacy, Learning Outcomes, and Reflection. https://arxiv.org/abs/2608.12351
