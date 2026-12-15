---
type: design
id: alpaca-competency-grading-system
title: "ALPaCA: Assessment of Learning Proficiency and Competency Achievement grading system"
description: "ALPaCA is a competency-based grading model for calculus-based introductory physics in which a student's grade is determined from achievement of competency in six broadly defined content areas, plus homework and class..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: matthew-richard-2022
    resource: "https://arxiv.org/abs/2206.10574"
    title: "Matthew Richard, Jennifer Delgado, Sarah LeGresley, Christopher J. Fischer. (2022). Implementing Competency-Based Grading Improves the Performance of Women and First Generation Students in Introductory Physics. https://arxiv.org/abs/2206.10574"
    author: Matthew Richard, Jennifer Delgado, Sarah LeGresley, Christopher J. Fischer
---

# ALPaCA: Assessment of Learning Proficiency and Competency Achievement grading system

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
ALPaCA is a competency-based grading model for calculus-based introductory physics in which a student's grade is determined from achievement of competency in six broadly defined content areas, plus homework and class participation. Grades per content area are converted from accumulated points across cumulative exams, and the final course grade is the geometric mean of the eight individual grades, which the authors note incentivizes "students to continually improve their competency in all course content." The initial version used three section exams and a comprehensive final with individual and group portions; later iterations use weekly single-content-area quizzes. The article evaluates its use in PHSX 211 at the University of Kansas.

## Design Implications

### Context
#### Requirements
- Students must demonstrate proficiency with content on more than one assessment
- Students who fail an initial assessment have sufficient subsequent opportunities to demonstrate proficiency
#### Constraints
- The initial implementation is described as cumbersome and somewhat complicated
- The point thresholds and broadly defined content areas may not appropriately assess proficiency, per the authors' limitations section
- Comparisons with pre-ALPaCA performance are problematic due to differing grading methodologies (curved pre-ALPaCA grades, fewer assessment opportunities)

### Target Learners
- undergraduate students in calculus-based introductory physics, mostly physical sciences and engineering majors

### Learning Goals
- proficiency with course content across six physics content areas, including retention of knowledge and skills

### Claims
- [Alpaca Grading Largest Gains Women First Generation](../claims/alpaca-grading-largest-gains-women-first-generation.md) [+M]
- [Alpaca Dfw Rates Decreased Cohorts](../claims/alpaca-dfw-rates-decreased-cohorts.md) [+M]
- [Alpaca Grade Distribution Shift](../claims/alpaca-grade-distribution-shift.md) [+M]

## Patterns Used
- [Competency-Based Learning](../patterns/competency-based-learning.md): structuring the whole course grade around demonstrated proficiency in six stated content areas, with criterion-referenced grades per area, required demonstration on more than one assessment, and repeated opportunities to show competence, combined into a final grade via geometric mean

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Course engagement** (engage): no wiki element named. Completes homework and participates in class, which count toward the grade alongside the six content areas.
2. **Weekly content quizzes** (assess): [Quizzes](../elements/quizzes.md). Takes weekly quizzes, each covering a single content area, to demonstrate proficiency.
3. **Cumulative exams** (demonstrate): [Assess performance](../elements/assess-performance.md). Accumulates points across cumulative exams that are converted into grades for each content area.
4. **Retake opportunities** (remediate): [Mastery criterion with remediation and retesting](../elements/mastery-criterion-remediation.md). Uses subsequent assessment opportunities after failing an initial attempt, since proficiency must be shown on more than one assessment.
5. **Comprehensive final** (capstone assessment): [Final Exam](../elements/final-exam.md). Sits the comprehensive final with individual and group portions used in the initial implementation.
6. **Continual improvement** (improve): no wiki element named. Keeps improving competency in every content area because the final grade is the geometric mean of the eight grades.

## Principles Applied
- [Competency-Based Assessment](../principles/competency-based-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Matthew Richard, Jennifer Delgado, Sarah LeGresley, Christopher J. Fischer. (2022). Implementing Competency-Based Grading Improves the Performance of Women and First Generation Students in Introductory Physics. https://arxiv.org/abs/2206.10574
