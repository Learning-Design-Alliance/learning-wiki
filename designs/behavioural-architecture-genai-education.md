---
type: design
id: behavioural-architecture-genai-education
title: "Behavioural architecture: an AI-in-education design that adapts to how a student learns, not only to what they learn next"
description: The paper proposes behavioural architecture as an alternative to AI bans and content-only tutors.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: sepinoud-azimi-2026
    resource: "https://arxiv.org/abs/2606.12416"
    title: "Sepinoud Azimi. (2026). Who Designs the Designer? Behavioural Architecture for GenAI in Education. Preprint submitted to Elsevier. https://arxiv.org/abs/2606.12416"
    author: Sepinoud Azimi
---

# Behavioural architecture: an AI-in-education design that adapts to how a student learns, not only to what they learn next

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The paper proposes behavioural architecture as an alternative to AI bans and content-only tutors. In it, "the system adapts to how a student learns, not only to what they learn next", addressing personality, motivation and emotion surfaced through conversation rather than inferred from hidden behavioural traces. The student co-authors the record the system keeps, and the designer role — what the system treats as true about the student — shifts from the AI vendor alone to a distribution among educator, student and system.

## Design Implications

### Context
#### Requirements
- A baseline pathway set by the instructor is needed as a reference for adaptation; without it, there is nothing to adapt from.
- The system's understanding of the student is built once, early in the student's education, and refined continuously over months, not within a single course window.
#### Constraints
- The system must not draw psychological conclusions from learning patterns; meaningful consent to psychological labelling is unavailable inside an institution that holds power over the student's academic future.
- The architecture has not been empirically tested; the paper states the research base needed to determine what makes it pedagogically safe or harmful does not yet exist.

### Target Learners
- Students in formal education using AI-mediated learning systems across courses and years

### Learning Goals
- Sustained engagement and learning outcomes shaped by personality, motivation and emotional state, alongside content mastery

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Baseline pathway** (orient): no wiki element named. Start from the instructor-set pathway that gives the system something to adapt from.
2. **Build learner understanding** (profile): no wiki element named. Surface personality, motivation and emotion through conversation to build the system's understanding early in the student's education.
3. **Co-author the record** (co-author): no wiki element named. Have the student co-author the record the system keeps, distributing the designer role among educator, student and system.
4. **Refine continuously** (refine): no wiki element named. Refine the system's understanding of the student over months rather than within a single course window.
5. **Adapt to the learner** (adapt): [Adaptive Learning](../elements/adaptive-learning.md). Adapt to how the student learns, not only to what they learn next.

## Related Designs
- 

## Examples
-

## Key Sources
- Sepinoud Azimi. (2026). Who Designs the Designer? Behavioural Architecture for GenAI in Education. Preprint submitted to Elsevier. https://arxiv.org/abs/2606.12416
