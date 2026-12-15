---
type: design
id: learning-in-blocks-framework
title: "Learning in Blocks: HeteroMAD-scored conversational assessment driving mastery-based progression and spaced review"
description: Learning in Blocks is an adaptive language-learning framework that links progression and review to evidence from open-ended conversations scored with CEFR-aligned rubrics by heterogeneous multi-agent debate.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: nicy-scaria-2026
    resource: "https://arxiv.org/abs/2604.22770"
    title: "Nicy Scaria, Silvester John Joseph Kennedy, and Deepak Subramani. (2026). Learning in Blocks: A Multi Agent Debate Assisted Personalized Adaptive Learning Framework for Language Learning. Preprint, to appear in International Conference on Artificial Intelligence in Education (LNAI). https://arxiv.org/abs/2604.22770"
    author: Nicy Scaria, Silvester John Joseph Kennedy, and Deepak Subramani
---

# Learning in Blocks: HeteroMAD-scored conversational assessment driving mastery-based progression and spaced review

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
Learning in Blocks is an adaptive language-learning framework that links progression and review to evidence from open-ended conversations scored with CEFR-aligned rubrics by heterogeneous multi-agent debate. HeteroMAD operates in two stages — a scoring stage where role-specialized agents evaluate Grammar, Vocabulary, and Interactive Communication and debate conflicting judgments before a judge synthesizes consensus scores, and a recommendation stage that identifies grammar skills and vocabulary topics for targeted review. Progression to the next Concept Block is gated: "if they achieve at least 70% in every GVC contained in CB t, at which point progression to CBt+1 is unlocked". Unmastered skills are logged into per-block review lesson groups re-tested at spaced intervals, and diagnostic bridge assessments personalize subsequent blocks when learners demonstrate untaught skills.

## Design Implications

### Context
#### Requirements
- Conversations must be scored against CEFR-aligned rubrics validated against expert judgment
- Agents must be conditioned on the cumulative set of skills and vocabulary the learner has been exposed to
#### Constraints
- Mastery-based progression slows advancement through the block sequence relative to ungated progression
- Benchmarked and studied only at CEFR A2 in an 8-week period

### Target Learners
- English learners working toward CEFR A2 proficiency

### Learning Goals
- Grammar accuracy
- Vocabulary precision
- Interactive Communication in spoken interaction

### Claims
- [Heteromad Best Score Agreement Cefr A2](../claims/heteromad-best-score-agreement-cefr-a2.md) [+M]
- [Heteromad Recommendation Acceptability 90 91](../claims/heteromad-recommendation-acceptability-90-91.md) [+M]
- [Learning In Blocks Cohort Largest Gains](../claims/learning-in-blocks-cohort-largest-gains.md) [+M]

## Patterns Used
- [Game-Based Mastery Learning](../patterns/game-based-mastery-learning.md): gating progression to the next Concept Block on passing a mastery check (≥70% on every GVC), with unmastered skills logged for review lessons and re-testing before advancing

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Open-ended conversation** (perform): [Performance-Based Assessment](../elements/performance-based-assessment.md). Holds open-ended conversations in a Concept Block that supply the evidence for progression and review decisions.
2. **HeteroMAD scoring** (assess): [Assess performance](../elements/assess-performance.md). Has the conversation scored by role-specialized agents that debate conflicting judgments before a judge synthesizes consensus scores.
3. **Review recommendations** (recommend): no wiki element named. Receives targeted review topics from the recommendation stage.
4. **Mastery gate** (gate): [Mastery Progression](../elements/mastery-progression.md). Unlocks the next Concept Block only after achieving at least 70% in every GVC of the current block.
5. **Spaced review** (re-test): [Spaced Repetition](../elements/spaced-repetition.md). Re-tests unmastered skills logged into per-block review lesson groups at spaced intervals.
6. **Bridge assessment** (personalize): [Adaptive Learning](../elements/adaptive-learning.md). Takes diagnostic bridge assessments that personalize subsequent blocks when untaught skills are demonstrated.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)
- [Mastery Learning](../principles/mastery-learning.md)
- [Spaced Learning](../principles/spaced-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Nicy Scaria, Silvester John Joseph Kennedy, and Deepak Subramani. (2026). Learning in Blocks: A Multi Agent Debate Assisted Personalized Adaptive Learning Framework for Language Learning. Preprint, to appear in International Conference on Artificial Intelligence in Education (LNAI). https://arxiv.org/abs/2604.22770
