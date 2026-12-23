---
type: design
id: ten-station-osce-self-rating-before-after
title: Ten-station OSCE with self-rating before and after
description: "Students rate their own competence, complete the OSCE, \"which consisted of 10 examiner observation stations\", and then rate themselves again before seeing their marks."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: la-rosa-salas-2026
    resource: "https://doi.org/10.1002/nop2.70487"
    title: "La Rosa-Salas, V., Fernández-Panadero, C., Pereira-Sánchez, M., Pardavila-Belio, M. I., & Lizarbe-Chocarro, M. (2026). Bridging Self-Assessment Gaps: The Impact of Objective Structured Clinical Examination (OSCE) on Nursing Students' Competency Perception: A Pre-Post-Test Study. Nursing Open, 13(5), e70487. https://doi.org/10.1002/nop2.70487"
    author: "La Rosa-Salas, V., Fernández-Panadero, C., Pereira-Sánchez, M., Pardavila-Belio, M. I., & Lizarbe-Chocarro, M"
---

# Ten-station OSCE with self-rating before and after

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
Students rate their own competence, complete the OSCE, "which consisted of 10 examiner observation stations", and then rate themselves again before seeing their marks. Stations are planned from the learning objectives and scored by an examiner with a rubric-based checklist. Comparing ratings with scores shows where self-assessment and performance diverge.

## Design Implications

### Context
#### Requirements
- Stations blueprinted to the learning objectives by an expert panel
- The same trained examiner at a station for all students
- Self-rating completed immediately before and after
#### Constraints
- Each station had a single examiner, so some subjectivity remains
- Students may know their grades without knowing their strengths and weaknesses

### Target Learners
- Third- and fourth-year undergraduate nursing students new to OSCEs

### Learning Goals
- Clinical competence
- Accurate self-assessment

### Claims
- [Self Rated Competence Osce Correlation Stronger After Exam](../claims/self-rated-competence-osce-correlation-stronger-after-exam.md) [+W]
- [Lowest Osce Scorers Largest Self Assessment Gap](../claims/lowest-osce-scorers-largest-self-assessment-gap.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-exam self-rating** (calibrate): [Self-Assessment](../elements/self-assessment.md). Students rate their own competence immediately before the OSCE.
2. **Ten-station OSCE** (assess): [Assess performance](../elements/assess-performance.md). Students complete ten examiner-observed stations scored with a rubric-based checklist.
3. **Post-exam self-rating** (recalibrate): [Self-Assessment](../elements/self-assessment.md). Students rate their competence again before seeing their marks.
4. **Rating-score comparison** (reveal gap): no wiki element named. Comparing self-ratings with examiner scores shows where self-assessment and performance diverge.

## Related Designs
- [Self Assessment](../elements/self-assessment.md)

## Examples
-

## Key Sources
- La Rosa-Salas, V., Fernández-Panadero, C., Pereira-Sánchez, M., Pardavila-Belio, M. I., & Lizarbe-Chocarro, M. (2026). Bridging Self-Assessment Gaps: The Impact of Objective Structured Clinical Examination (OSCE) on Nursing Students' Competency Perception: A Pre-Post-Test Study. Nursing Open, 13(5), e70487. https://doi.org/10.1002/nop2.70487
