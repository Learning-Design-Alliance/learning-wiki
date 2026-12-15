---
type: design
id: value-of-effort-training-paradigm
title: Three-section demand-selection paradigm for training and testing the value of effort
description: A mixed between-within subjects experimental paradigm with pre-training, training, and post-training sections.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-01
sources:
  - id: hause-lin-2024
    resource: "https://www.nature.com/nathumbehav/"
    title: "Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht. (2024). An experimental manipulation of the value of effort. Nature Human Behaviour. https://www.nature.com/nathumbehav/"
    author: Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht
---

# Three-section demand-selection paradigm for training and testing the value of effort

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A mixed between-within subjects experimental paradigm with pre-training, training, and post-training sections. Participants choose easy or hard versions of an inhibition (dot-motion conflict) task and an updating (mental arithmetic) task; effort preference is "the proportion of choices whereby participants choose the hard task". Only the training block delivers rewards, via a reward-effort value function, a reward-performance function, or a uniform distribution, with expected reward identical across conditions and participant-specific RT benchmarking to keep difficulty tailored to ability.

## Design Implications

### Context
#### Requirements
- Hard tasks must require more effort than easy tasks (slower median correct RT), so participants faster on the hard task in practice were excluded
- Participant-specific RT benchmarking so rewards are incentive compatible and slacking off yields no points
#### Constraints
- Rewards were delivered only during the roughly 7-minute training section (40 rewarded trials)
- Training occurred only on the inhibition task, not the updating task

### Target Learners
- adult online participants (Prolific)

### Learning Goals
- willingness to choose and engage in effortful cognitive tasks

### Claims
- [Effort Reward Increases Hard Task Choice Rewarded Trials](../claims/effort-reward-increases-hard-task-choice-rewarded-trials.md) [+M]
- [Post Training Near Transfer Effort Vs Performance Only](../claims/post-training-near-transfer-effort-vs-performance-only.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-training demand choice** (baseline choice): [Decision-Making](../elements/decision-making.md). Choose between easy and hard versions of the inhibition and updating tasks to establish baseline effort preference.
2. **Difficulty calibration** (tailor challenge): [Adaptive Difficulty](../elements/adaptive-difficulty.md). Benchmark each participant's response times so task difficulty stays tailored to ability and rewards remain incentive compatible.
3. **Rewarded training** (rewarded practice): [Practice](../elements/practice.md). Perform the inhibition task across the training block, the only section where choices and performance earn rewards.
4. **Post-training transfer test** (assess transfer): [Transfer Tasks](../elements/transfer-tasks.md). Repeat the effort choice after training, including on the untrained updating task, to test near transfer of effort preference.

## Related Designs
- 

## Examples
-

## Key Sources
- Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht. (2024). An experimental manipulation of the value of effort. Nature Human Behaviour. https://www.nature.com/nathumbehav/
