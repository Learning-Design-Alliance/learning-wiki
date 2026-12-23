---
type: design
id: weekly-branching-story-gated-by-course-questions
title: Weekly branching story gated by course questions
description: A story unfolds in weekly chapters inside the learning management system.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: callejo-martín-2026
    resource: "https://doi.org/10.3390/educsci16020283"
    title: "Callejo-Martín, R., Montes Díez, R., & Borrás-Gené, O. (2026). The Time Machine: Impact of a Branching Narrative Serious Game on Student Motivation and Persistence. Education Sciences, 16(2), 283. https://doi.org/10.3390/educsci16020283"
    author: "Callejo-Martín, R., Montes Díez, R., & Borrás-Gené, O"
---

# Weekly branching story gated by course questions

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 mixed, 1 against) · 1 study (1 causal), `q1` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A story unfolds in weekly chapters inside the learning management system. Students watch a short video, choose one of two continuations, then answer a syllabus question. "If the student completes the activity correctly, the story proceeds according to their selected choice; conversely, if they fail the task, the narrative follows the alternative path." A preview of the next chapter closes the week.

## Design Implications

### Context
#### Requirements
- Conditional release settings so each element opens only when the preceding one is completed
- Questions contextualised to the syllabus of each course
- Class time and direct instructor support, where completion was highest
#### Constraints
- Voluntary and ungraded use had high attrition
- Learning outcomes were not measured

### Target Learners
- Undergraduates in computing, sociology, political science and accounting courses

### Learning Goals
- Consolidating theoretical and practical course content
- Sustained voluntary participation

### Claims
- [Ungraded Branching Narrative Game No Significant Motivation Change](../claims/ungraded-branching-narrative-game-no-significant-motivation-change.md) [~W]
- [Voluntary Ungraded Serious Game High Attrition](../claims/voluntary-ungraded-serious-game-high-attrition.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch chapter video** (engage): no wiki element named. Watches a short video that opens the week's story chapter inside the LMS.
2. **Choose continuation** (decide): [Decision-Making](../elements/decision-making.md). Chooses one of two continuations for how the story should proceed.
3. **Answer syllabus question** (assess): [Assess performance](../elements/assess-performance.md). Answers a question contextualised to the course syllabus for that week.
4. **Story branches on result** (branch): no wiki element named. Sees the story proceed along the selected path if the activity is completed correctly, or along the alternative path if the task is failed.
5. **Next-chapter preview** (tease): no wiki element named. Closes the week with a preview that sets up the following chapter.

## Related Designs
- 

## Examples
-

## Key Sources
- Callejo-Martín, R., Montes Díez, R., & Borrás-Gené, O. (2026). The Time Machine: Impact of a Branching Narrative Serious Game on Student Motivation and Persistence. Education Sciences, 16(2), 283. https://doi.org/10.3390/educsci16020283
