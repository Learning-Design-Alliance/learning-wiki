---
type: design
id: learning-analytics-unit-aits
title: Learning Analytics Unit for Monitoring Student Progress in AITS
description: "The Learning Analytics unit records, analyses and visualizes learning data related to students' activities, aiming to assist the tutor in understanding students' learning progress on search algorithms."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: grivokostopoulou-2016
    resource: "https://doi.org/10.1007/s40593-016-0116-x"
    title: "Grivokostopoulou, F., Perikos, I., & Hatzilygeroudis, I. (2016). An Educational System for Learning Search Algorithms and Automatically Assessing Student Performance. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-016-0116-x"
    author: "Grivokostopoulou, F., Perikos, I., & Hatzilygeroudis, I"
---

# Learning Analytics Unit for Monitoring Student Progress in AITS

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The Learning Analytics unit records, analyses and visualizes learning data related to students' activities, aiming to assist the tutor in understanding students' learning progress on search algorithms. It provides information on individual student performance, disaggregates by characteristics such as major and year of study, shows statistics and common errors, tracks hints requested, and uses data mining techniques to make predictions regarding student performance.

## Design Implications

### Context
#### Requirements
- Student interaction data recorded and archived by the system
- Automatic marking mechanism to provide grades
#### Constraints
- Designed for search algorithm learning in the AITS context

### Target Learners
- Undergraduate computer science students

### Learning Goals
- Learning search algorithms

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Record activity** (capture): no wiki element named. Logs and archives each student's interaction data while they learn search algorithms.
2. **Mark and grade** (assess): [Assess performance](../elements/assess-performance.md). Automatically marks student work to grade individual performance.
3. **Visualize progress** (monitor): [Progress Tracking](../elements/progress-tracking.md). Visualizes learning data, statistics and common errors so the tutor can follow students' progress.
4. **Predict performance** (predict): no wiki element named. Applies data mining to forecast student performance for the tutor.

## Related Designs

- [A4L Analytics Pipeline](a4l-analytics-pipeline.md)

## Examples
-

## Key Sources
- Grivokostopoulou, F., Perikos, I., & Hatzilygeroudis, I. (2016). An Educational System for Learning Search Algorithms and Automatically Assessing Student Performance. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-016-0116-x
