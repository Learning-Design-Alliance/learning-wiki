---
type: strategy
id: ednet-student-simulators-rl-recommendation
title: "Build student simulators from EdNet's feature levels to train RL policies for learning path recommendation"
description: The article proposes training simulated students from EdNet so reinforcement learning tutoring policies can be evaluated without costly real-student experiments.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
sources:
  - id: youngduck-choi-2019
    resource: "https://arxiv.org/abs/1912.03072"
    title: "Youngduck Choi, Youngnam Lee, Dongmin Shin, Junghyun Cho, Seoyon Park, Seewoo Lee, Jineon Baek, Chan Bae, Byungsoo Kim, and Jaewe Heo. (2019). EdNet: A Large-Scale Hierarchical Dataset in Education. https://arxiv.org/abs/1912.03072"
    author: Youngduck Choi, Youngnam Lee, Dongmin Shin, Junghyun Cho, Seoyon Park, Seewoo Lee, Jineon Baek, Chan Bae, Byungsoo Kim, and Jaewe Heo
---

# Build student simulators from EdNet's feature levels to train RL policies for learning path recommendation

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article proposes training simulated students from EdNet so reinforcement learning tutoring policies can be evaluated without costly real-student experiments. Simulators built from EdNet-KT1 predict responses to suggested questions, while 'With EdNet-KT4, more detailed actions such as lecture-watching, product purchase or answer choice elimination can be simulated in the same way', matching simulator fidelity to the agent's goal.

## Design Implications

### Context
#### Requirements
- Most RL algorithms require repeated evaluations of the agent for training, and evaluating a tutoring strategy with real students is extremely costly, so simulated students are needed
#### Constraints
- Each simulator option trades off simplicity with fidelity

### Target Learners
- Students of interactive educational systems who would receive recommended learning paths

### Target Learning Goals
- Individualized, optimal learning path recommendation trained with reinforcement learning

### Affordances
- [Ednet Four Level Hierarchy Kt1 Kt4](../products/ednet-dataset.md)

## Claims

- [A GNN-based RL recommender learns to recover corpus structure and substantially outperforms a uniform random policy in the small-data regime on simulated learners](../claims/gnn-rl-policy-beats-random-small-data.md) [+W]

## Related Strategies

- [Build student simulators of varying fidelity from EdNet's hierarchy for RL-based learning path recommendation](ednet-rl-simulator-fidelity-strategy.md)

## Examples
-

## Key Sources
- Youngduck Choi, Youngnam Lee, Dongmin Shin, Junghyun Cho, Seoyon Park, Seewoo Lee, Jineon Baek, Chan Bae, Byungsoo Kim, and Jaewe Heo. (2019). EdNet: A Large-Scale Hierarchical Dataset in Education. https://arxiv.org/abs/1912.03072
