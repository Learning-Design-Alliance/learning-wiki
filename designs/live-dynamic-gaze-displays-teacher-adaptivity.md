---
type: design
id: live-dynamic-gaze-displays-teacher-adaptivity
title: Live dynamic student-to-teacher gaze displays for one-to-one teaching
description: "Gaze displays are \"visualizations of where a student looks while executing a task\", produced by eye-tracking apparatus (SMI RED250mobile, 250 Hz) and shown to the teacher in real time on a separate monitor during one-..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: korteland-2024
    resource: "https://doi.org/10.1007/s10459-024-10325-3"
    title: "Korteland, R.-J., Kok, E., Hulshof, C., & van Gog, T. (2024). Teaching through their eyes: effects on optometry teachers’ adaptivity and students’ learning when teachers see students’ gaze. Advances in Health Sciences Education, 29(5), 1735–1748. https://doi.org/10.1007/s10459-024-10325-3"
    author: "Korteland, R.-J., Kok, E., Hulshof, C., & van Gog, T"
---

# Live dynamic student-to-teacher gaze displays for one-to-one teaching

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Gaze displays are "visualizations of where a student looks while executing a task", produced by eye-tracking apparatus (SMI RED250mobile, 250 Hz) and shown to the teacher in real time on a separate monitor during one-to-one teaching. The novel application is helping teachers spot covert misconceptions — for example, a student looking at the outermost retinal layer while speaking about the innermost — and adapt support accordingly. In this first experiment with live dynamic displays, they did not improve student learning or perceived adaptivity.

## Design Implications

### Context
#### Requirements
- Teachers must be able to interpret the gaze display quickly and act on it simultaneously during the session; eye-tracking calibration with average error ≤ 1.0° per point
#### Constraints
- Teachers in the study expressed doubt in their interpretations and found interpreting and reacting almost simultaneously cognitively demanding; effects over longer periods or with teacher training remain untested

### Target Learners
- optometry students in one-to-one clinical teaching sessions

### Learning Goals
- OCT image interpretation; diagnosing retinal pathology

### Claims
- [Gaze Display No Posttest Effect Oct Teaching](../claims/gaze-display-no-posttest-effect-oct-teaching.md) [+M]
- [Teachers Self Rated More Adaptive With Gaze Display](../claims/teachers-self-rated-more-adaptive-with-gaze-display.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Gaze-tracked task execution** (perform): no wiki element named. The student executes an OCT image interpretation task while the eye tracker records where they look.
2. **Live gaze display** (surface): no wiki element named. The student's gaze is shown to the teacher in real time on a separate monitor during the one-to-one session.
3. **Misconception-responsive support** (adapt): [Addressing Student Misconceptions](../elements/addressing-student-misconceptions.md). The teacher spots the student's covert misconception in the gaze display and adapts support accordingly.

## Related Designs
- 

## Examples
-

## Key Sources
- Korteland, R.-J., Kok, E., Hulshof, C., & van Gog, T. (2024). Teaching through their eyes: effects on optometry teachers’ adaptivity and students’ learning when teachers see students’ gaze. Advances in Health Sciences Education, 29(5), 1735–1748. https://doi.org/10.1007/s10459-024-10325-3
