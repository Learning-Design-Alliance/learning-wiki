---
type: design
id: adaptive-e-learning-physics-tutorials-cognitive-apprenticeship
title: Research-based adaptive interactive e-learning physics tutorials based on cognitive apprenticeship
description: "Three adaptive tutorials (Newton's second law, conservation of energy/work-energy theorem, conservation of angular momentum), from a set of twenty covering mechanics, electricity and magnetism, were developed via cogn..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: devore-2019
    resource: "https://arxiv.org/abs/1904.09691"
    title: "DeVore, S., Marshman, E., & Singh, C. (2019). The challenge of engaging all students via self-paced interactive e-learning tutorials for introductory physics. https://arxiv.org/abs/1904.09691"
    author: "DeVore, S., Marshman, E., & Singh, C"
---

# Research-based adaptive interactive e-learning physics tutorials based on cognitive apprenticeship

> **Design** · [All designs](index.md)
> **Evidence** · 7 claims (4 for, 3 mixed) · 4 studies (2 causal, 1 review, 1 design), `q1`–`q3` · 1 of 4 report an effect size · 7 claims rest on one study

## Description
Three adaptive tutorials (Newton's second law, conservation of energy/work-energy theorem, conservation of angular momentum), from a set of twenty covering mechanics, electricity and magnetism, were developed via cognitive task analysis and iterative student interviews. Per the article, "The e-learning tutorials are developed to model and coach students to learn physics content and develop useful skills and wean students as they develop self-reliance." Each tutorial starts with a quantitative overarching problem broken into research-guided multiple-choice sub-problems whose incorrect options elicit common difficulties and trigger difficulty-specific feedback and help sessions.

## Design Implications

### Context
#### Requirements
- Students should first attempt the overarching problem themselves, then work sub-problems in order, making and articulating predictions before selecting answers
#### Constraints
- Performance was evaluated via paired problems on the same concepts in different contexts; tutorial lengths varied (7, 17, and 19 sub-problems)

### Target Learners
- introductory physics students in algebra-based and calculus-based courses

### Learning Goals
- expert-like systematic problem solving
- conceptual understanding of Newton's second law, energy conservation, and angular momentum conservation

### Claims

- [One On One Tutorial Implementation Above 80 Paired Problems](../claims/one-on-one-tutorial-implementation-above-80-paired-problems.md) [+M]
- [Only 36% of introductory physics students correctly identified conserved total mechanical energy on a cyclist-uphill item even after instruction](../claims/confusion-forms-of-energy-36-percent.md) [+W]
- [On a topic students had already met (work-energy theorem), groups led by a highly skilled Socratic teaching assistant scored higher than most other tutorial versions; on a new topic (momentum) the versions did not differ](../claims/instructor-quality-matters-with-prior-knowledge.md) [~W]
- [Newton's laws, conservation of energy, and geometrical optics are the three physics concepts that are simultaneously pivotal, present in all four examined state standards, and particularly difficult to learn](../claims/three-pivotal-physics-concepts-standards.md) [+W]
- [For novel material (impulse-momentum theorem), no statistical difference emerges among group-based styles with verbal TA interaction; the tutorial material itself dominates](../claims/novel-material-instructor-support-less-important.md) [~W]
- [After working through a video tutorial, all eight interviewed students set up a similar three-box problem correctly, though some still doubted that the boxes push on each other equally](../claims/post-tutorial-near-far-transfer-success.md) [+W]
- [Students perform significantly better on conservation-of-energy problems where the height change is salient than on nearly identical problems with superfluous angle information, with learning gains about three times larger](../claims/surface-features-block-energy-conservation-transfer.md) [~W]

## Patterns Used
- [Cognitive Apprenticeship](../patterns/cognitive-apprenticeship.md): structuring the adaptive physics tutorials as a model–coach–wean sequence that builds self-reliant problem solving

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Overarching problem** (anchor): [Problem Scenario](../elements/problem-scenario.md). First attempt the quantitative overarching problem on their own.
2. **Guided sub-problems** (practice): [Misconception Probes](../elements/misconception-probes.md). Work research-guided multiple-choice sub-problems in order whose incorrect options elicit common difficulties.
3. **Predict before answering** (commit): [Prediction](../elements/prediction.md). Make and articulate a prediction before selecting each answer.
4. **Coaching feedback** (coach): [Provide Feedback](../elements/provide-feedback.md). Wrong choices trigger feedback and help sessions targeted to the elicited difficulty.
5. **Weaning** (fade): [Fading](../elements/fading.md). Lose support as the tutorial builds self-reliant problem solving.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs

- [Three-method treatment of the Atwood's machine: Newton's second law for particles, centre-of-mass dynamics, and energy conservation](atwood-three-method-solution-framework.md)

## Examples
-

## Key Sources
- DeVore, S., Marshman, E., & Singh, C. (2019). The challenge of engaging all students via self-paced interactive e-learning tutorials for introductory physics. https://arxiv.org/abs/1904.09691
