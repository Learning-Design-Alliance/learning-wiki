---
type: design
id: duolingo-scaffolding-hearts-progression
title: Scaffolding via level-gated progression and hearts in Duolingo
description: "The article describes Duolingo's design as scaffolding, in which learners progress into more advanced levels once they show competence at the previous level."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-27
sources:
  - id: neuschafer-2022
    resource: "https://eric.ed.gov/?id=EJ1393729"
    title: "Neuschafer, T. (2022). Understanding Duolingo discussion boards as social-emotional support during the COVID-19 pandemic. Journal of Educators Online. https://eric.ed.gov/?id=EJ1393729"
    author: Neuschafer, T
---

# Scaffolding via level-gated progression and hearts in Duolingo

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes Duolingo's design as scaffolding, in which learners progress into more advanced levels once they show competence at the previous level. A heart system enforces this: users lose hearts for incorrect answers and a session ends when all hearts are lost, so the user "must answer items correctly before they are able to complete the new material." Content is grouped into manageable units, and negative feedback identifies incorrect answers users may learn from.

## Design Implications

### Context
#### Requirements
- Recording of incorrect answers to gate advancement to higher levels
#### Constraints
- Average users who lose all hearts end their session for the day; plus users can continue without hearts

### Target Learners
- Self-directed app-based foreign language learners

### Target Goals
- Progressive mastery of vocabulary, phrases, enunciation, and echoing

### Claims
- 

## Related Patterns

- [Game-Based Mastery Learning (e.g., Duolingo Pattern)](../patterns/game-based-mastery-learning.md)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Unit practice** (practice): [Practice](../elements/practice.md). Work through answer items grouped into manageable units.
2. **Heart loss** (assess): [Assess performance](../elements/assess-performance.md). Record incorrect answers as lost hearts to gate advancement.
3. **Error feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Show incorrect answers the user can learn from.
4. **Session cutoff** (constrain): no wiki element named. End the day's session once all hearts are gone.
5. **Level advance** (gate progression): [Mastery Progression](../elements/mastery-progression.md). Move into the next level only after showing competence at the previous one.

## Examples
-

## Key Sources
- Neuschafer, T. (2022). Understanding Duolingo discussion boards as social-emotional support during the COVID-19 pandemic. Journal of Educators Online. https://eric.ed.gov/?id=EJ1393729. [doi:10.9743/jeo.2023.20.2.8](https://doi.org/10.9743/jeo.2023.20.2.8)
