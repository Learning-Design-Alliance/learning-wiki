---
type: design
id: episode-memory-versioned-erd-states
title: Episode memory linking feedback episodes to versioned ERD states
description: Each feedback request creates a session history containing stages shown, student answers, generated feedback, follow-up questions, credit use, and next actions, allowing later stages to condition on what has already o...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: sara-riazi-and-pedram-rooshenas-2026
    resource: "https://arxiv.org/abs/2610.00870v1"
    title: "Sara Riazi and Pedram Rooshenas. (2026). An Educator-Guided LLM Pedagogical Agent for Scaffolded Feedback in Conceptual Database Design. https://arxiv.org/abs/2610.00870v1"
    author: Sara Riazi and Pedram Rooshenas
---

# Episode memory linking feedback episodes to versioned ERD states

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Each feedback request creates a session history containing stages shown, student answers, generated feedback, follow-up questions, credit use, and next actions, allowing later stages to condition on what has already occurred. "Episodes are linked to saved artifact states through the student, environment, selected relationship, feedback identifier, and ERD version." Returning to the editor ends the episode, and a later request reproceses the current ERD as a new episode rather than assuming the previous diagnosis remains valid. These records support analysis of progression, disclosure, repetition, and subsequent target-level changes, and are not treated as a persistent model of student knowledge.

## Design Implications

### Context
#### Requirements
- Saved artifact states and logged interactions so episodes can be linked to ERD versions and analyzed
#### Constraints
- Records coordinate the current episode and are explicitly not a persistent student-knowledge model; a new request after revision creates a new diagnosis

### Target Learners
- Students requesting feedback in an ERD editor

### Learning Goals
- Revising conceptual database designs based on staged feedback

### Claims
- [Erd Agent Target Incorporation Rate](../claims/erd-agent-target-incorporation-rate.md) [+M]

## Patterns Used
- [Iterative Feedback and Revision Cycles](../patterns/iterative-feedback-and-revision-cycles.md): running repeated feedback-then-revise cycles on the student's ERD: each staged-feedback episode informs a revision, and the next request re-diagnoses the updated artifact as a fresh episode rather than reusing the prior diagnosis

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Request feedback** (Submit): [Submission](../elements/submission.md). The student requests feedback on their current ERD in the editor, opening a new episode.
2. **Staged feedback** (Diagnose): [Provide Feedback](../elements/provide-feedback.md). The system links the episode to the saved ERD version and generates feedback tied to the selected relationship.
3. **Answer follow-ups** (Respond): no wiki element named. The student answers follow-up questions and takes next actions within the episode, using credit.
4. **Revise the ERD** (Revise): [Revision](../elements/revision.md). The student revises their conceptual database design based on the staged feedback.
5. **Fresh re-diagnosis** (Reassess): [Reassessment](../elements/reassessment.md). Returning to the editor ends the episode, and a later request reprocesses the updated ERD as a new episode.

## Related Designs
- 

## Examples
-

## Key Sources
- Sara Riazi and Pedram Rooshenas. (2026). An Educator-Guided LLM Pedagogical Agent for Scaffolded Feedback in Conceptual Database Design. https://arxiv.org/abs/2610.00870v1
