---
type: design
id: savvy-six-design-requirements-concept-group-individual
title: Six design requirements organized by concept, group, and individual analysis objects for attention visualization
description: "From a preliminary study with four education experts, the authors derived six design requirements (R1-R6) categorized by three analysis objects: the course concept, the student group, and the individual student."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: shixian-zhou-2026
    resource: "https://arxiv.org/abs/2607.29413"
    title: "Shixian Zhou, Minghuan Shen, Xiaolin Wen, Zijun Qiu, Yongliang Jiang, Xiangyang Wu, Fei Wu, Yong Wang, and Zhiguang Zhou. (2026). SAVVY: Student Attention Visualization for Video-based Learning Analysis. arXiv. https://arxiv.org/abs/2607.29413"
    author: Shixian Zhou, Minghuan Shen, Xiaolin Wen, Zijun Qiu, Yongliang Jiang, Xiangyang Wu, Fei Wu, Yong Wang, and Zhiguang Zhou
---

# Six design requirements organized by concept, group, and individual analysis objects for attention visualization

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
From a preliminary study with four education experts, the authors derived six design requirements (R1-R6) categorized by three analysis objects: the course concept, the student group, and the individual student. The Concept category analyzes attention from the course structure for rapid screening and preliminary attribution; the Group category focuses on temporal attention trends and audiovisual instructional design; and the Individual category centers on "each student's detailed attention trajectory and audiovisual attention allocation." The decomposition matches the experts' agreed top-down workflow from overall course structure to specific causes of attention fluctuations.

## Design Implications

### Context
#### Requirements
- Accurate extraction of concepts and their relationships as a prerequisite for helping teachers review the overall course structure
#### Constraints
- Group aggregated results may mask individual differences, as attention patterns observed at the group level may not hold consistently across individual students

### Target Learners
- teachers and course instructors analyzing pilot-cohort attention data

### Learning Goals
- locating low-engagement segments and diagnosing audiovisual instructional design deficiencies in instructional videos

### Claims
- [Two case studies and expert interviews with six experts demonstrated SAVVY's effectiveness and usability for identifying attention variations and supporting video optimization](../claims/savvy-case-studies-expert-interviews-effectiveness.md) [+M] — the evaluation of the system built to these requirements

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Concept-level screening** (Rapid screening): [Data Analysis](../elements/data-analysis.md). Analyze attention across the overall course structure for rapid screening and preliminary attribution.
2. **Group-level analysis** (Trend analysis): [Data Analysis](../elements/data-analysis.md). Examine temporal attention trends and audiovisual instructional design at the student-group level.
3. **Individual-level analysis** (Drill-down diagnosis): [Data Analysis](../elements/data-analysis.md). Trace each student's detailed attention trajectory and audiovisual attention allocation to find specific causes.
4. **Video optimization** (Diagnose and improve): no wiki element named. Locate low-engagement segments and diagnose audiovisual instructional design deficiencies to optimize the videos.

## Related Designs
- Savvy Visual Analytics System
- [SAVVY interactive visual analytics system](../products/savvy-interactive-visual-analytics-system.md) — the system these requirements were derived for

## Examples
-

## Key Sources
- Shixian Zhou, Minghuan Shen, Xiaolin Wen, Zijun Qiu, Yongliang Jiang, Xiangyang Wu, Fei Wu, Yong Wang, and Zhiguang Zhou. (2026). SAVVY: Student Attention Visualization for Video-based Learning Analysis. arXiv. https://arxiv.org/abs/2607.29413
