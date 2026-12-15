---
type: design
id: sppa-ca-mapping-model
title: CA Mapping Model linking course learning outcomes, assessment tasks and teaching-learning activities
description: "The CA Mapping Model operationalises Biggs' Constructive Alignment inside SPPA: instructors map Course Learning Outcomes (CLOs) to Assessment Tasks (ATs) and Teaching and Learning Activities (TLAs) at coarse or fine g..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: alalawi-2024
    resource: "https://doi.org/10.1007/s40593-024-00429-7"
    title: "Alalawi, K., Athauda, R., & Chiong, R. (2024). An Extended Learning Analytics Framework Integrating Machine Learning and Pedagogical Approaches for Student Performance Prediction and Intervention. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00429-7"
    author: "Alalawi, K., Athauda, R., & Chiong, R"
---

# CA Mapping Model linking course learning outcomes, assessment tasks and teaching-learning activities

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The CA Mapping Model operationalises Biggs' Constructive Alignment inside SPPA: instructors map Course Learning Outcomes (CLOs) to Assessment Tasks (ATs) and Teaching and Learning Activities (TLAs) at coarse or fine granularity. The article notes that "Instructors specify the course's CLOs and map them to ATs and TLAs in the CA Mapping Model." This mapping is then used to identify students' knowledge gaps and to auto-generate personalised study/revision plans for interventions, and to locate course areas for improvement during course evaluation. Finer-grained mappings yield more detailed feedback and evaluation information.

## Design Implications

### Context
#### Requirements
- Instructors create and maintain the mapping; finer granularity is expected to be developed over multiple course iterations
#### Constraints
- Feedback detail depends on mapping granularity; coarse mappings provide less specific revision guidance

### Target Learners
- tertiary course students

### Learning Goals
- identifying knowledge gaps
- personalised revision planning
- aligned course design

### Claims

- [Grounding LAI feedback in constructive alignment and the Hattie–Timperley feedback model structures personalised interventions](../claims/ca-and-feedback-model-structure-lai-interventions.md) [+W]

## Patterns Used
- [Constructive Alignment](../patterns/constructive-alignment.md): the design operationalises constructive alignment by having instructors map course learning outcomes to assessment tasks and teaching–learning activities, so that knowledge-gap identification, personalised revision plans, and course evaluation are all judged against the aligned outcome–activity–assessment structure

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Specify outcomes** (define): [Learning Goals](../elements/learning-goals.md). Instructors specify the course's CLOs that anchor the mapping.
2. **Map to tasks and activities** (align): no wiki element named. Instructors map the CLOs to assessment tasks and teaching-learning activities at coarse or fine granularity.
3. **Identify knowledge gaps** (diagnose): no wiki element named. The mapping is used to identify students' knowledge gaps.
4. **Generate revision plans** (personalise): no wiki element named. The system auto-generates personalised study/revision plans for interventions.
5. **Evaluate course** (improve): no wiki element named. The mapping locates course areas for improvement during course evaluation.

## Related Designs

- Sppa Framework
- [A table of nine pedagogical activities for teaching interpretability, each paired with an assessment method](interpretability-pedagogical-activities-table1.md)

## Examples
-

## Key Sources
- Alalawi, K., Athauda, R., & Chiong, R. (2024). An Extended Learning Analytics Framework Integrating Machine Learning and Pedagogical Approaches for Student Performance Prediction and Intervention. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00429-7
