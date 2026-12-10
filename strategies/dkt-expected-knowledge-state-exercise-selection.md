---
type: strategy
id: dkt-expected-knowledge-state-exercise-selection
title: "Select each student's next exercise by querying a trained DKT model for the candidate that maximizes expected knowledge state"
description: "A curriculum-planning strategy in which the system computes, for every candidate exercise, the student's expected knowledge state if that exercise were assigned next, and picks the optimal one."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: chris-piech-2015
    resource: "https://arxiv.org/abs/1506.05908"
    title: "Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908"
    author: Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein
---

# Select each student's next exercise by querying a trained DKT model for the candidate that maximizes expected knowledge state

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (1 for, 2 mixed) · 3 studies (3 design), `q2` · 0 of 3 report an effect size · 3 claims rest on one study

## Description
A curriculum-planning strategy in which the system computes, for every candidate exercise, the student's expected knowledge state if that exercise were assigned next, and picks the optimal one. The article states: "Given a student with an estimated hidden knowledge state, we can query our RNN to calculate what their expected knowledge state would be if we were to assign them a particular exercise." Choosing a whole sequence to maximize predicted accuracy is framed as a Markov decision problem.

## Design Implications

### Context
#### Requirements
- A trained DKT model of the student's hidden knowledge state, plus a procedure for evaluating candidate next exercises; the article tested curricula with a particle filter drawing probabilities from the trained model.
#### Constraints
- In the article's evaluation the outcomes are predicted knowledge produced by a particle filter over a trained DKT model, not measured learning gains from real students.

### Target Learners
- students on online exercise platforms such as Khan Academy eighth-grade math and Assistments grade-school mathematics

### Target Learning Goals
- selecting the next exercise to maximize predicted accuracy
- personalizing exercise sequences to individual student needs

### Affordances
- [Dkt Rnn Latent Knowledge State Model](../theories/deep-learning-knowledge-tracing-models.md)

## Claims

- [In DKT-based simulated curriculum comparisons, blocking showed a notable advantage over mixing, and deeper-lookahead expectimax curricula (MDP-8) yielded higher predicted knowledge after fewer problems](../claims/dkt-curricula-blocking-mixing-mdp8.md) [+W]
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](../claims/newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) [~W]
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](../claims/knowledge-tracing-model-choice-depends-on-dataset.md) [~W]

## Related Strategies

- [Knowledge-Tracing-Driven Exercise Recommendation](knowledge-tracing-driven-exercise-recommendation.md)

## Examples
-

## Key Sources
- Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908
