---
type: design
id: prairielearn-vision-llm-handwritten-math-grader
title: PrairieLearn-integrated AI grading tool for handwritten mathematics with single-call transcription and rubric evaluation
description: The article presents a prototype AI-assisted grading tool integrated into PrairieLearn, an open-source online assessment platform, that evaluates open-ended mathematical responses submitted as handwritten photographs.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: jacob-levine-2026
    resource: "https://arxiv.org/abs/2605.19043"
    title: "Jacob Levine, Miguel Aenlle, Craig Zilles, Matthew West, and Mariana Silva. (2026). Automated Grading of Handwritten Mathematics Using Vision-Capable LLMs. https://arxiv.org/abs/2605.19043"
    author: Jacob Levine, Miguel Aenlle, Craig Zilles, Matthew West, and Mariana Silva
---

# PrairieLearn-integrated AI grading tool for handwritten mathematics with single-call transcription and rubric evaluation

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article presents a prototype AI-assisted grading tool integrated into PrairieLearn, an open-source online assessment platform, that evaluates open-ended mathematical responses submitted as handwritten photographs. It extends a prior typed-response pipeline by introducing an image-based grading pipeline and prompt structure that jointly perform transcription and rubric-based evaluation. The prompt includes the problem statement, rubric, optional reference solutions, and explicit directives for both transcription and assessment. Human graders may review and override AI evaluations, and human-assigned grades always take precedence.

## Design Implications

### Context
#### Requirements
- The LLM prompt includes the problem statement, rubric, optional reference solutions and instructions, and explicit directives for both transcription and assessment
- The grader operates asynchronously, executing only after submissions close and the grading configuration is finalized
#### Constraints
- Only the final uploaded image is graded
- Randomized problem instances preclude retrieval-augmented grading, as the variability across problem instances prevents reliable reuse of previously graded examples

### Target Learners
- university STEM students in numerical methods and introductory dynamics courses

### Learning Goals
- grading of multi-step handwritten mathematical derivations against instructor-defined rubrics

### Claims

- [Most AI grading errors (87% for the best model) were attributable to transcription failures rather than rubric misapplication](../claims/transcription-failures-dominate-grading-errors.md) [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): running AI grading as a gated sequence: the rubric and the AI's constrained role (single-call transcription plus rubric scoring, asynchronous, final image only) are fixed before it runs, students' handwritten work is produced before any AI output appears, and human graders review and override AI evaluations, with human-assigned grades always taking precedence

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Handwritten photo submission** (submit work): [Submission](../elements/submission.md). Learners submit open-ended mathematical responses as handwritten photographs, of which only the final uploaded image is graded.
2. **AI transcription and rubric grading** (assess performance): [Assess performance](../elements/assess-performance.md). After submissions close, a single LLM call transcribes each handwritten derivation and evaluates it against the instructor-defined rubric.
3. **Human review and override** (verify grades): no wiki element named. Human graders may review and override AI evaluations before final grades stand.

## Related Designs
- 

## Examples
-

## Key Sources
- Jacob Levine, Miguel Aenlle, Craig Zilles, Matthew West, and Mariana Silva. (2026). Automated Grading of Handwritten Mathematics Using Vision-Capable LLMs. https://arxiv.org/abs/2605.19043
