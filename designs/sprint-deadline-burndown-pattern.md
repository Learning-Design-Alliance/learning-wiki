---
type: design
id: sprint-deadline-burndown-pattern
title: Sprint structure with soft and hard deadlines, burndown charts, and group progress meetings
description: The course is divided into three phases (imperative programming, object-oriented programming, project), each split into two-week sprints with one assignment.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: tobias-wrigstad-and-elias-castegren-2019
    resource: "https://arxiv.org/abs/1906.03510"
    title: "Tobias Wrigstad and Elias Castegren. (2019). Mastery Learning-Like Teaching with Achievements. PACM Progr. Lang. https://arxiv.org/abs/1906.03510"
    author: Tobias Wrigstad and Elias Castegren
---

# Sprint structure with soft and hard deadlines, burndown charts, and group progress meetings

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course is divided into three phases (imperative programming, object-oriented programming, project), each split into two-week sprints with one assignment. Each assignment has a soft deadline at sprint end and a hard deadline one sprint later; missing a hard deadline triggers a face-to-face planning meeting with no punishment or lost points. Students plot remaining achievements as burndown charts and meet a TA in groups of about 10 each sprint to compare progress. The authors note that experiments with other progress visualisations "most of which led to increased stress".

## Design Implications

### Context
#### Requirements
- Discrete time units are needed to make progression visible given freely timed demonstrations
#### Constraints
- Judging from experiments with more/fewer/longer/shorter sprints, finding a balance between a sense of urgency and student stress is key

### Target Learners
- second-year university programming students

### Learning Goals
- planning and following up on learning
- self-regulated pacing through the course

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Sprint assignment** (pacing): [Self-Paced Learning](../elements/self-paced-learning.md). Works through the sprint's one assignment, regulating pace within the two-week sprint structure.
2. **Soft deadline** (submit): no wiki element named. Hands in the assignment at the soft deadline at sprint end.
3. **Hard deadline fallback** (replan): no wiki element named. Meets face-to-face to replan after missing a hard deadline, with no punishment or lost points.
4. **Burndown chart** (track): [Progress Tracking](../elements/progress-tracking.md). Plots remaining achievements as a burndown chart to make progression visible.
5. **Group progress meeting** (compare): [Check In](../elements/check-in.md). Meets a TA in a group of about 10 each sprint to compare progress.

## Related Designs
- 

## Examples
-

## Key Sources
- Tobias Wrigstad and Elias Castegren. (2019). Mastery Learning-Like Teaching with Achievements. PACM Progr. Lang. https://arxiv.org/abs/1906.03510
