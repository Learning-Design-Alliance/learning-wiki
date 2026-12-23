---
type: design
id: chaoxing-spoc-ophthalmology-course
title: SPOC (Chaoxing platform) online course for undergraduate ophthalmology
description: A course-specific SPOC built on the Chaoxing learning platform for the ophthalmology curriculum.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: yahong-li-fang-yuan-songyu-han-qingjun-tian-xin-zhou-jining-li-yajian-duan-2026
    resource: "https://doi.org/10.1038/s41598-026-81379-z"
    title: "Yahong Li · Fang Yuan · Songyu Han · Qingjun Tian · Xin Zhou · Jining Li · Yajian Duan (2026). Effectiveness of a SPOC and TBL-based blended teaching model in ophthalmology education: a randomized controlled trial in medical students. Scientific Reports. https://doi.org/10.1038/s41598-026-81379-z"
    author: Yahong Li · Fang Yuan · Songyu Han · Qingjun Tian · Xin Zhou · Jining Li · Yajian Duan
---

# SPOC (Chaoxing platform) online course for undergraduate ophthalmology

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A course-specific SPOC built on the Chaoxing learning platform for the ophthalmology curriculum. Teachers uploaded recorded teaching videos, course materials, grading criteria, assignments/examinations, discussion forums, group tasks, surveys and questionnaires, accessible "via smartphones, desktops, and laptops". Students completed SPOC learning at their own pace, could repeatedly watch videos on difficult concepts, and took IRAT pre-tests online before offline sessions. The platform's data supported IRAT administration and pre-test score analysis for targeted guidance.

## Design Implications

### Context
#### Requirements
- Stable internet access and personal digital devices; the article notes the SPOC component relies on these
#### Constraints
- Implemented in one Chinese university context with teacher-centered learning traditions; transferability to other educational settings is stated as uncertain

### Target Learners
- undergraduate clinical medicine students

### Learning Goals
- ophthalmology foundational theory and common disease diagnosis and treatment knowledge

### Claims
- [Spoc Tbl Blended Higher Ophthalmology Test Scores](../claims/spoc-tbl-blended-higher-ophthalmology-test-scores.md) [+M]

## Patterns Used
- [Just-in-Time Teaching Feedback Loop](../patterns/just-in-time-teaching-feedback-loop.md): Students complete IRAT pre-tests online on the Chaoxing platform before each offline session, and the instructor analyses those pre-test scores just before class to target guidance at the difficulties the responses reveal

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Self-paced video study** (deliver content): [Pre-Class Video/Lecture](../elements/pre-class-videolecture.md). Watch recorded teaching videos at their own pace, rewatching difficult concepts.
2. **Online IRAT pre-test** (assess readiness): [Quizzes](../elements/quizzes.md). Take IRAT pre-tests online on the Chaoxing platform before each offline session.
3. **Targeted guidance** (guide learners): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Platform data supports pre-test score analysis so the instructor targets guidance at the difficulties the responses reveal.

## Related Designs
- 

## Examples
-

## Key Sources
- Yahong Li · Fang Yuan · Songyu Han · Qingjun Tian · Xin Zhou · Jining Li · Yajian Duan (2026). Effectiveness of a SPOC and TBL-based blended teaching model in ophthalmology education: a randomized controlled trial in medical students. Scientific Reports. https://doi.org/10.1038/s41598-026-81379-z
