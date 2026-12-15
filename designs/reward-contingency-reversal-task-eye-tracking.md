---
type: design
id: reward-contingency-reversal-task-eye-tracking
title: Simplified reward contingency reversal task with eye tracking for feedback learning in intellectual disability
description: This is a simplified deterministic reinforcement learning paradigm combined with eye tracking, designed to be feasible for individuals with intellectual disability in the mild to moderate range.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: hallman-2026
    resource: "https://doi.org/10.1038/s41539-026-00438-2"
    title: "Hallman, A. E. Z., Willfors, C., Frick, M. A., Nordgren, A. & Kleberg, J. L. (2026). Comparing feedback learning and arousal responses in Down, Fragile X, and Williams syndromes. npj Science of Learning. https://doi.org/10.1038/s41539-026-00438-2"
    author: "Hallman, A. E. Z., Willfors, C., Frick, M. A., Nordgren, A. & Kleberg, J. L"
---

# Simplified reward contingency reversal task with eye tracking for feedback learning in intellectual disability

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
This is a simplified deterministic reinforcement learning paradigm combined with eye tracking, designed to be feasible for individuals with intellectual disability in the mild to moderate range. Each trial presented "a pair of pictures, and participants were required to choose one of the options", with win feedback indicated by a thumbs up and a sound and loss feedback by a thumbs down and a matched sound. "After four consecutive correct responses (wins), the reward contingency reversed without warning, resulting in a loss", and the task included five achievable blocks with a maximum of 25 trials. The authors state the paradigm "support[s] the use of this paradigm in ID populations and provide[s] a robust foundation for examining syndrome-specific differences in physiological feedback processing."

## Design Implications

### Context
#### Requirements
- Instructions were given both in written and oral form and "adjusted based on the participant's receptive language skills", with two practice trials before the task.
#### Constraints
- The task was intentionally simplified; the authors note the lack of observable adaptation difficulties likely reflects this simplicity rather than the absence of cognitive flexibility difficulties, and recommend more complex paradigms for future work.

### Target Learners
- Individuals with intellectual disability in the mild to moderate severity range, including Down, Fragile X, and Williams syndromes, aged 6 to 60 years

### Learning Goals
- Reinforcement learning: associating choices with rewards and losses from deterministic feedback

### Claims
- [Feedback Learning Intact Genetic Id Groups](../claims/feedback-learning-intact-genetic-id-groups.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Adjusted instructions** (orient): [Provide guidance](../elements/provide-guidance.md). Receives written and oral instructions adjusted to the participant's receptive language skills.
2. **Practice trials** (prepare): [Guided Practice](../elements/guided-practice.md). Completes two practice trials before starting the scored task.
3. **Picture choice** (choose): [Decision-Making](../elements/decision-making.md). Views a pair of pictures and chooses one of the options on each trial.
4. **Win/loss feedback** (reinforce): [Reinforcement](../elements/reinforcement.md). Gets a thumbs up with sound for wins or a thumbs down with matched sound for losses.
5. **Contingency reversal** (adapt): no wiki element named. Encounters an unannounced reversal of the reward contingency after four consecutive wins and must relearn which option pays.
6. **Block progression** (persist): no wiki element named. Works through five achievable blocks capped at a maximum of 25 trials.

## Related Designs
- 

## Examples
-

## Key Sources
- Hallman, A. E. Z., Willfors, C., Frick, M. A., Nordgren, A. & Kleberg, J. L. (2026). Comparing feedback learning and arousal responses in Down, Fragile X, and Williams syndromes. npj Science of Learning. https://doi.org/10.1038/s41539-026-00438-2
