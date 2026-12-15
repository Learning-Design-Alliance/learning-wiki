---
type: design
id: llm-misconception-learning-analytics-loop-framework
title: Framework for closing the learning analytics loop via LLM-characterized misconceptions
description: "A cyclical framework in which data collection and analysis pinpoint challenging topics, LLMs characterize underlying misconceptions, and this analysis informs two intervention pathways: \"cohort-level interventions for..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: parker-2025
    resource: "https://arxiv.org/abs/2507.09875"
    title: "Parker, M. J., & Zavala-Cerna, M. G. (2025). What Don't You Understand? Using Large Language Models to Identify and Characterize Student Misconceptions About Challenging Topics. https://arxiv.org/abs/2507.09875"
    author: "Parker, M. J., & Zavala-Cerna, M. G"
---

# Framework for closing the learning analytics loop via LLM-characterized misconceptions

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A cyclical framework in which data collection and analysis pinpoint challenging topics, LLMs characterize underlying misconceptions, and this analysis informs two intervention pathways: "cohort-level interventions for broad improvements and individualized learning paths for tailored support". Intervention effectiveness is then assessed with new data, refining the pedagogical process and revealing remaining or new misconceptions. The framework positions scalable misconception identification as the critical step toward closing the loop between learning analytics and instructional improvement.

## Design Implications

### Context
#### Requirements
- Formative assessment data (topic-focused quizzes) collected across cohorts
- LLM analysis grounded in quiz content, response patterns, and lecture transcripts
- Follow-up data collection to evaluate intervention effectiveness
#### Constraints
- The study focuses primarily on cohort-level analysis; individual student analysis is proposed for future work
- Intervention effectiveness measurement is proposed but not demonstrated in this study

### Target Learners
- medical students in online biomedical science courses

### Learning Goals
- identifying and remediating conceptual misconceptions in biomedical science

### Claims
- [Llm Misconceptions Rated Excellent By Experts](../claims/llm-misconceptions-rated-excellent-by-experts.md) [+M]
- [Faculty Corroborate Data Driven Challenging Topics](../claims/faculty-corroborate-data-driven-challenging-topics.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Collect quiz data** (diagnose): [Formative Assessment](../elements/formative-assessment.md). Gather topic-focused quiz responses across cohorts to pinpoint challenging topics.
2. **Characterize misconceptions** (analyze): no wiki element named. Have LLMs analyze quiz content, response patterns, and lecture transcripts to identify the underlying misconceptions.
3. **Intervene** (remediate): [Addressing Student Misconceptions](../elements/addressing-student-misconceptions.md). Apply cohort-level interventions and individualized learning paths targeting the identified misconceptions.
4. **Evaluate and refine** (assess): [Assess performance](../elements/assess-performance.md). Collect follow-up data to measure intervention effectiveness and refine the pedagogical process.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Parker, M. J., & Zavala-Cerna, M. G. (2025). What Don't You Understand? Using Large Language Models to Identify and Characterize Student Misconceptions About Challenging Topics. https://arxiv.org/abs/2507.09875. [doi:10.48550/arxiv.2605.00294](https://doi.org/10.48550/arxiv.2605.00294)
