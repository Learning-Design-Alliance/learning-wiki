---
type: design
id: ten-week-two-phase-llm-react-experiment
title: Ten-week two-phase LLM usage experiment in React programming education
description: A study design in which thirty-two second-year undergraduates completed four React/TypeScript assignments over nine weeks with unrestricted informal LLM use, followed by a controlled week-ten assignment where LLMs wer...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: jošt-2024
    resource: "https://doi.org/10.3390/app14104115"
    title: "Jošt, G.; Taneski, V.; Karakatič, S. (2024). The Impact of Large Language Models on Programming Education and Student Learning Outcomes. Appl. Sci. 14, 4115. https://doi.org/10.3390/app14104115"
    author: Jošt, G.; Taneski, V.; Karakatič, S
---

# Ten-week two-phase LLM usage experiment in React programming education

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A study design in which thirty-two second-year undergraduates completed four React/TypeScript assignments over nine weeks with unrestricted informal LLM use, followed by a controlled week-ten assignment where LLMs were prohibited and only Google and official React documentation were allowed. LLM usage was measured with five-point Likert questionnaire items on code generation, additional explanations, and debugging, administered after grades were released.

## Design Implications

### Context
#### Requirements
- Participants must have foundational web development knowledge but no prior formal exposure to the target technology (React)
- Assistants monitored the controlled phase to ensure adherence to the no-LLM rule
#### Constraints
- The authors acknowledge the relatively small sample size of thirty-two participants and the ten-week duration may not reflect long-term learning trajectories

### Target Learners
- second-year undergraduate students

### Learning Goals
- learning React application development
- independent implementation of programming tasks

### Claims

- [Higher average LLM use across all tasks is significantly negatively correlated with final grades in undergraduate programming education](../claims/average-llm-use-negative-correlation-final-grades.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **LLM-supported assignments** (practice): [Application](../elements/application.md). Complete four React/TypeScript assignments over nine weeks while using LLMs freely for code generation, explanations, and debugging.
2. **No-LLM controlled assignment** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Complete a graded week-ten React assignment independently, with LLMs prohibited and only Google and official React documentation allowed.
3. **Usage survey** (measure): no wiki element named. Report LLM use on code generation, additional explanations, and debugging via Likert items after grades are released.

## Related Designs

- [Pair-based, discovery-oriented LLM analysis activity following an eight-week disciplinary module](pair-based-discovery-llm-analysis-activity.md)

## Examples
-

## Key Sources
- Jošt, G.; Taneski, V.; Karakatič, S. (2024). The Impact of Large Language Models on Programming Education and Student Learning Outcomes. Appl. Sci. 14, 4115. https://doi.org/10.3390/app14104115
