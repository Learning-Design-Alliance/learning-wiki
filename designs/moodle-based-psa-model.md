---
type: design
id: moodle-based-psa-model
title: Moodle-based Problem-Solving Assessment (PSA) model
description: "The PSA model is an automated, Moodle-delivered assessment design built from \"parameterised, scenario-based tasks\" scheduled at Weeks 5, 9, and 12 and embedded in weekly workshops."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: charith-jayasekara-2025
    title: "Charith Jayasekara, Carlo Kopp, Vincent Lee, Chetan Arora. (2025). Enhancing Engagement and Learning in Computing Education: Automated Moodle-Based Problem-Solving Assessments."
    author: Charith Jayasekara, Carlo Kopp, Vincent Lee, Chetan Arora
---

# Moodle-based Problem-Solving Assessment (PSA) model

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The PSA model is an automated, Moodle-delivered assessment design built from "parameterised, scenario-based tasks" scheduled at Weeks 5, 9, and 12 and embedded in weekly workshops. Students receive "equivalent but unique versions of each task with varied inputs, values, or sequences", delivered under supervision with full-screen sharing and camera use. Question types include numerical calculated, single- and multi-answer MCQs, Cloze embedded answers, and match/select formats, with automated marking using partial scoring rules. The model aims to support authenticity, integrity, and cognitive depth while minimising marking overhead.

## Design Implications

### Context
#### Requirements
- Moodle question banks with parameterised variables, timed delivery, and randomisation
- Weekly workshop sessions that provide practice problems similar to PSA tasks
- Institutional support for large-scale Zoom sessions and stable Moodle/Zoom performance
#### Constraints
- Some platform limitations, e.g., lack of native SEB integration with Zoom
- Time needed to develop high-quality question banks
- Generalisability is context-aware; cultural attitudes, prior active-learning exposure, and language proficiency may influence engagement

### Target Learners
- Large-scale tertiary computing unit cohorts (systems and networks units)

### Learning Goals
- Applied problem-solving in areas such as operating systems, computer architecture, and networks, including threshold concepts and higher-order reasoning

### Claims
- Psa Averages Surpass Final Exam Averages [+M]
- [Psa Student Feedback Reduced Anxiety High Setu](../claims/psa-student-feedback-reduced-anxiety-high-setu.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Workshop practice** (practice): no wiki element named. Work practice problems in weekly workshops that resemble the upcoming PSA tasks.
2. **Scenario task** (apply): [Problem Scenario](../elements/problem-scenario.md). Tackle a parameterised, scenario-based task at its scheduled point in the term.
3. **Supervised unique sitting** (assess): [Assess performance](../elements/assess-performance.md). Complete an equivalent but unique version of the task under supervised, camera-on conditions.
4. **Automated marking** (score): no wiki element named. Have responses across the varied question formats marked automatically under partial scoring rules.

## Related Designs
- 

## Examples
-

## Key Sources
- Charith Jayasekara, Carlo Kopp, Vincent Lee, Chetan Arora. (2025). Enhancing Engagement and Learning in Computing Education: Automated Moodle-Based Problem-Solving Assessments.
