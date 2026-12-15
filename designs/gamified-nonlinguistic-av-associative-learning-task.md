---
type: design
id: gamified-nonlinguistic-av-associative-learning-task
title: Gamified non-linguistic audio-visual associative learning task for children
description: A gamified task, adapted from an adult paradigm, in which children learn associations between pairs of unfamiliar environmental sounds and novel visual symbols (Bamum-alphabet bears) across 6 blocks of 12 trials (72 t...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: pasqualotto-2025
    resource: "https://doi.org/10.1038/s41539-025-00382-7"
    title: "Pasqualotto, A., Cochrane, A., Venuti, P. et al. (2025). Impaired audio-visual associations in dyslexia: evidence beyond linguistic processing. npj Science of Learning. https://doi.org/10.1038/s41539-025-00382-7"
    author: Pasqualotto, A., Cochrane, A., Venuti, P. et al
---

# Gamified non-linguistic audio-visual associative learning task for children

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A gamified task, adapted from an adult paradigm, in which children learn associations between pairs of unfamiliar environmental sounds and novel visual symbols (Bamum-alphabet bears) across 6 blocks of 12 trials (72 total). The article states "The task was presented as a game to engage children, with a storyline involving three bears building a balloon for their journey around the world." Stimuli were "deliberately selected to be non-linguistic, difficult to label verbally" to minimize phonological and familiarity confounds, and pairings were scaffolded across blocks.

## Design Implications

### Context
#### Requirements
- Two familiarization phases (passive auditory and 1-back visual) precede the learning task; children start at the a priori guessing rate of 1/3
- Bear locations change across trials to prevent spatial learning; feedback follows each response
#### Constraints
- The asymmetry between auditory (passive) and visual (active 1-back) familiarization may have led to stronger encoding of visual inputs; individual differences in familiarity or affective associations with the sounds may have introduced variability

### Target Learners
- Italian-speaking children aged 8-12, including children with developmental dyslexia

### Learning Goals
- Audio-visual associative learning through repeated exposure
- Adaptation to novel associations and updating of the mapping state space

### Claims
- [Dd Lower Asymptotic Accuracy Nonlinguistic Av Learning](../claims/dd-lower-asymptotic-accuracy-nonlinguistic-av-learning.md) [+M]
- [Phonological Awareness Not Correlated Av Learning](../claims/phonological-awareness-not-correlated-av-learning.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Game storyline** (engage): no wiki element named. Enters the task as a game story of three bears building a balloon for their journey around the world.
2. **Passive auditory familiarization** (familiarize): no wiki element named. Hears the unfamiliar environmental sounds passively before the learning task begins.
3. **1-back visual familiarization** (prime): no wiki element named. Actively judges the novel visual symbols in a 1-back task.
4. **Associative learning blocks** (learn): [Learning Mechanic](../elements/learning-mechanic.md). Learns sound–symbol pairings scaffolded across 6 blocks of 12 trials, with feedback after each response.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Pasqualotto, A., Cochrane, A., Venuti, P. et al. (2025). Impaired audio-visual associations in dyslexia: evidence beyond linguistic processing. npj Science of Learning. https://doi.org/10.1038/s41539-025-00382-7
