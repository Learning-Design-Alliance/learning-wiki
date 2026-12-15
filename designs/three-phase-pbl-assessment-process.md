---
type: design
id: three-phase-pbl-assessment-process
title: "Three-phase assessment process: Pass check, Score determination, and Grading"
description: The framework organizes evaluation into three sequential phases.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: yu-limin-2026
    resource: "https://doi.org/10.1371/journal.pone.0349114"
    title: "Yu Limin, Chen Zhe, Qin Zeyu. (2026). A novel Z-number based multi-stage assessment framework for problem-based learning in practical courses. PLOS One. https://doi.org/10.1371/journal.pone.0349114"
    author: Yu Limin, Chen Zhe, Qin Zeyu
---

# Three-phase assessment process: Pass check, Score determination, and Grading

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The framework organizes evaluation into three sequential phases. The Pass check phase screens for attendance, task engagement, ethical conduct, and team involvement, excluding students with severe deficiencies from ranking. The Score determination phase applies Z-MABAC to rank remaining students across 15 criteria. The Grading phase assigns grades A through D using percentile thresholds from a predefined distribution vector π=[0.20,0.45,0.30,0.05].

## Design Implications

### Context
#### Requirements
- Instructor qualitative screening before quantitative ranking
- Predefined grade distribution proportions
#### Constraints
- Grade E assignment is 'reserved for exceptional circumstances and is exceedingly rare in practice'

### Target Learners
- undergraduate students in PBL practical courses

### Learning Goals
- course grading and performance evaluation

### Claims

- [Students failing the Pass check phase are excluded from ranking and their peer evaluations removed](../claims/pass-check-exclusion-rule.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pass check** (Screen): [Assessment](../elements/assessment.md). Screens for attendance, task engagement, ethical conduct, and team involvement, excluding students with severe deficiencies from ranking.
2. **Score determination** (Rank): [Assess performance](../elements/assess-performance.md). Applies Z-MABAC to rank the remaining students across 15 criteria.
3. **Grading** (Grade): [Summative Assessment](../elements/summative-assessment.md). Assigns grades A through D using percentile thresholds from a predefined distribution vector.

## Related Designs

- [Human-in-the-Loop AI-assisted evaluation framework for high-stakes writing assessment](hitl-ai-assisted-writing-assessment-framework.md)

## Examples
-

## Key Sources
- Yu Limin, Chen Zhe, Qin Zeyu. (2026). A novel Z-number based multi-stage assessment framework for problem-based learning in practical courses. PLOS One. https://doi.org/10.1371/journal.pone.0349114
