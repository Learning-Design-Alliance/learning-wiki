---
type: design
id: three-task-types-recitation-mechanics
title: "Three co-existing recitation task types: smartphone experimental, programming, and standard recitation tasks"
description: "The course combined three task types on weekly exercise sheets: nine smartphone-based experimental tasks (19% of exam-prerequisite points), three Python programming tasks in pre-written Jupyter notebooks (6%), and rou..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: lahme-2025
    resource: "https://arxiv.org/abs/2411.13382"
    title: "Lahme, S. Z., Dorsel, D., Heinke, H., Klein, P., Müller, A., Stampfer, C., and Staacks, S. (2025). Recitation tasks revamped? Students’ perceptions of smartphone-based experimental and programming tasks in introductory mechanics. https://arxiv.org/abs/2411.13382"
    author: Lahme, S. Z., Dorsel, D., Heinke, H., Klein, P., Müller, A., Stampfer, C., and Staacks, S
---

# Three co-existing recitation task types: smartphone experimental, programming, and standard recitation tasks

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (1 for, 3 mixed, 1 against) · 1 study (1 design), `q2` · 1 of 1 report an effect size · 5 claims rest on one study

## Description
The course combined three task types on weekly exercise sheets: nine smartphone-based experimental tasks (19% of exam-prerequisite points), three Python programming tasks in pre-written Jupyter notebooks (6%), and roughly fifty standard textbook recitation tasks (75%). As printed, "nine smartphone-based experimental tasks (Exp) and three programming tasks (Pro) were integrated into weekly exercise sheets of the introductory physics course Experimental Physics I at RWTH Aachen University during the winter semester 23/24". Students worked self-directed in groups of three at home, except the first Exp-task done guided during recitation.

## Design Implications

### Context
#### Requirements
- Tasks were graded toward an exam prerequisite of at least half of 260 possible points
- Programming tasks were tailored to a concurrent programming course most students took; they were optional for others
#### Constraints
- Programming is not taught in the course itself
- Standard recitation tasks carry mostly high to very high exam relevance, while Exp- and Pro-tasks carry low exam relevance

### Target Learners
- first-year university physics students, over 300 in the course, mostly in their first semester

### Learning Goals
- hands-on experimentation with first-hand data collection
- applying physics formulas within provided code
- traditional problem-solving exercises

### Claims

- Phyphox Smartphone Experimental Tasks [+M]
- [Students' overall task ratings of smartphone-based experimental tasks do not significantly differ from those of programming tasks](../claims/exp-vs-pro-overall-task-rating-no-difference.md) [~W]
- [Experimental tasks were rated higher than programming tasks on goal clarity, with no significant difference in feasibility at home](../claims/exp-goal-clarity-higher-than-pro.md) [+W]
- [Students rated the helpfulness of smartphones in experimental tasks comparably to Python in programming tasks, with no significant difference](../claims/use-of-technologies-no-difference.md) [~W]
- [Self-reported time spent on experimental tasks does not significantly differ from time spent on programming tasks](../claims/exp-pro-time-on-task-no-difference.md) [~W]
- [Affective responses favour standard recitation tasks: curiosity and interest were higher for Rec than for Exp and Pro tasks, and reference to reality was higher for Rec and Exp than Pro](../claims/affective-responses-rec-favoured.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **First guided Exp-task** (guided practice): [Guided Practice](../elements/guided-practice.md). Do the first smartphone experimental task with guidance during recitation before self-directed work.
2. **Smartphone experimental tasks** (hands-on experimentation): [Experimentation](../elements/experimentation.md). Run the smartphone-based experimental tasks self-directed in groups of three at home on the weekly exercise sheets.
3. **Python programming tasks** (code application): [Application](../elements/application.md). Apply physics formulas within provided code in the pre-written Jupyter notebooks.
4. **Standard recitation tasks** (problem-solving practice): [Practice](../elements/practice.md). Solve the roughly fifty standard textbook recitation tasks on the weekly exercise sheets.
5. **Exam-prerequisite grading** (assessment): [Assess performance](../elements/assess-performance.md). Collect graded task points toward the exam prerequisite.

## Related Designs

- [Interactive Jupyter notebook companion guiding students through DFT-based vibration analysis with smartphone accelerometer data](jupyter-notebook-companion-dft-vibration-task.md)

## Examples
-

## Key Sources
- Lahme, S. Z., Dorsel, D., Heinke, H., Klein, P., Müller, A., Stampfer, C., and Staacks, S. (2025). Recitation tasks revamped? Students’ perceptions of smartphone-based experimental and programming tasks in introductory mechanics. https://arxiv.org/abs/2411.13382. [doi:10.1103/bwpv-z3xh](https://doi.org/10.1103/bwpv-z3xh)
