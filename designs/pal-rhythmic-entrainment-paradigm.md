---
type: design
id: pal-rhythmic-entrainment-paradigm
title: Time-resolved Paired Associative Learning paradigm with rhythmic tone-flash sensory entrainment
description: "A novel PAL paradigm in which each trial begins with 16 transient task-irrelevant tone-flash stimuli presented \"brieﬂy (30 ms) and isochronously at a rate of 5 Hz ..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: zhijun-liao-2024
    resource: "https://doi.org/10.1038/s41539-024-00263-5"
    title: "Zhijun Liao, Xiya Ao, Yulu Sun, Manli Zhang & Xiangzhi Meng. (2024). Alpha sensory stimulation modulates theta phase during speech-print associative learning. npj Science of Learning. https://doi.org/10.1038/s41539-024-00263-5"
    author: "Zhijun Liao, Xiya Ao, Yulu Sun, Manli Zhang & Xiangzhi Meng"
---

# Time-resolved Paired Associative Learning paradigm with rhythmic tone-flash sensory entrainment

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A novel PAL paradigm in which each trial begins with 16 transient task-irrelevant tone-flash stimuli presented "brieﬂy (30 ms) and isochronously at a rate of 5 Hz ... or 10 Hz" before a novel speech-print pair, followed by dense sampling of stimulus onset asynchronies (200–980 ms, 20 ms steps) so that frequency-dependent behavioral effects of rhythmic stimulation can be measured. Five pseudo-phones crossed with five Korean characters generated the learning stimuli, learned via feedback over 10 blocks of 80 trials. A null-stimulation control task replaced entrainment with a single salient visual stimulus.

## Design Implications

### Context
#### Requirements
- A unimodal familiarization phase ensuring successful recognition (> 70%) of the learning materials before associative learning.
#### Constraints
- Studied with right-handed native Chinese speakers with no Korean experience; the design does not include EEG, which the authors say is needed for fine-grained temporal dynamics.

### Target Learners
- healthy adults learning novel speech-print mappings

### Learning Goals
- paired associative learning of speech sounds and written symbols

### Claims

- [Alpha-rate (10 Hz) but not theta-rate (5 Hz) sensory stimulation improves accuracy of speech-print associative learning compared to a null-stimulation control](../claims/alpha-stim-improves-speech-print-associative-learning.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Familiarization** (Prepare recognition): no wiki element named. Complete a unimodal familiarization phase to reach successful recognition of the learning materials before associative learning.
2. **Rhythmic entrainment** (Prime perception): no wiki element named. Receive 16 transient task-irrelevant tone-flash stimuli at 5 Hz or 10 Hz at the start of each trial.
3. **Associative learning** (Learn pairs): [Provide Feedback](../elements/provide-feedback.md). Learn novel speech-print pairs through feedback across 10 blocks of 80 trials.

## Related Designs
- 

## Examples
-

## Key Sources
- Zhijun Liao, Xiya Ao, Yulu Sun, Manli Zhang & Xiangzhi Meng. (2024). Alpha sensory stimulation modulates theta phase during speech-print associative learning. npj Science of Learning. https://doi.org/10.1038/s41539-024-00263-5
