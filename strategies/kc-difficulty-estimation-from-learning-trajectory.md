---
type: strategy
id: kc-difficulty-estimation-from-learning-trajectory
title: "Estimate knowledge component difficulty from students' entire learning trajectories instead of a testing environment"
description: "The article proposes estimating knowledge-component difficulty from students' whole interaction histories rather than from a test."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: chun-kit-yeung-2019
    resource: "https://arxiv.org/abs/1904.11738v1"
    title: "Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1"
    author: Chun-Kit Yeung
---

# Estimate knowledge component difficulty from students' entire learning trajectories instead of a testing environment

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The article proposes estimating knowledge-component difficulty from students' whole interaction histories rather than from a test. Deep-IRT 'potentially provides an alternative way to estimate KC's diﬃculty level by utilizing the entire learning trajectory, rather than the traditional educational testing environment', with difficulty read from a model trained on full trajectories in a knowledge tracing setting.

## Design Implications

### Context
#### Requirements
- A dataset of student question-and-answer interaction sequences large enough to train a deep knowledge tracing model.
#### Constraints
- Evaluation covered a 131-question subset of five skills constituting around a fifth of the interactions in the FSAI-F1toF3 dataset.
- Publisher difficulty correlated only weakly (0.08) with Deep-IRT difficulty in that evaluation.

### Target Learners
- students on adaptive learning platforms producing interaction logs, e.g. secondary mathematics students

### Target Learning Goals
- estimating knowledge component difficulty for item selection and personalized learning

## Claims

- [Publisher difficulty ratings are only weakly correlated with Deep-IRT difficulty estimates](../claims/publisher-difficulty-weakly-correlated-deep-irt.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Chun-Kit Yeung. (2019). Deep-IRT: Make Deep Learning Based Knowledge Tracing Explainable Using Item Response Theory. arXiv:1904.11738v1 [cs.LG]. https://arxiv.org/abs/1904.11738v1
