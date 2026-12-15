---
type: design
id: srt-asrt-triplet-tasks-learning-dissociation
title: SRT and ASRT task designs distinguishing general skill, statistical, and high-order rule learning
description: The serial reaction time (SRT) task presents a deterministic 12-element sequence; the alternating serial reaction time (ASRT) task interleaves four predetermined elements with four random ones, creating an eight-eleme...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: romain-quentin-2021
    resource: "https://doi.org/10.1038/s41539-021-00093-9"
    title: "Romain Quentin, Lison Fanuel, Mariann Kiss, Marine Vernet, Teodóra Vékony, Karolina Janacsek, Leonardo G. Cohen and Dezso Nemeth. (2021). Statistical learning occurs during practice while high-order rule learning during rest period. npj Science of Learning 6:14. https://doi.org/10.1038/s41539-021-00093-9"
    author: Romain Quentin, Lison Fanuel, Mariann Kiss, Marine Vernet, Teodóra Vékony, Karolina Janacsek, Leonardo G. Cohen and Dezso Nemeth
---

# SRT and ASRT task designs distinguishing general skill, statistical, and high-order rule learning

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 2 studies (1 causal, 1 associational), `q3` · 1 of 2 report an effect size · 5 claims rest on one study

## Description
The serial reaction time (SRT) task presents a deterministic 12-element sequence; the alternating serial reaction time (ASRT) task interleaves four predetermined elements with four random ones, creating an eight-element probabilistic sequence. Trial types (pattern, random-high, random-low) allow the article to state that the structure "allows the distinction between (i) general skill learning, measured by a decrease in RT for all trials, (ii) statistical learning, measured by the difference in RT between the random-high trials and the random-low trials ... and (iii) high-order deterministic learning, measured by the difference in RT between pattern trials and random-high trials."

## Design Implications

### Context
#### Requirements
- Blocks binned into five bins to compute online and offline gains; warm-up trials, repetition and trill triplets, and error trials discarded from analyses
#### Constraints
- In the SRT task with only deterministic transitions, general skill cannot be dissociated from sequence learning within each block or rest period; high-order rule learning was only observable in the long ASRT task

### Target Learners
- healthy young adult participants in visuomotor sequence-learning experiments

### Learning Goals
- implicit visuomotor sequence learning and its subcomponents

### Claims

- [Participants showed robust implicit statistical learning and general skill learning on the ASRT task in both studies](../claims/asrt-implicit-sl-robust-both-studies.md) [+W]
- [Offline change in general skill between sessions 12 h apart was significant, but between sessions a week apart was not](../claims/long-offline-general-skill-12h-not-week.md) [+W]
- [High-order rule learning in the long ASRT task increases during rest periods and decreases during practice](../claims/high-order-rule-learning-offline-during-rest.md) [+W]
- [General skill learning appears to occur during rest periods, but fatigue release cannot be excluded as an explanation](../claims/general-skill-learning-offline-fatigue-caveat.md) [+W]
- [Statistical learning in the ASRT task increases during practice periods and decreases during rest periods](../claims/statistical-learning-online-during-practice.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Sequence practice blocks** (drill): [Drill & Practice](../elements/drill-practice.md). Respond repeatedly to the deterministic or probabilistic stimulus sequence across trial blocks.
2. **Rest period** (consolidate): no wiki element named. Pause practice between blocks so offline gains in general skill and high-order rule learning can accrue.
3. **Return session** (re-practice): no wiki element named. Come back for another session of the task, with sessions spaced 12 hours or a week apart.
4. **Reaction-time measurement** (assess): [Assess performance](../elements/assess-performance.md). Have performance on pattern, random-high, and random-low trials scored to separate the subcomponents of learning.

## Related Designs

- [Joint statistical learning complementary SRTT hyperscanning paradigm with OSF data release](joint-statistical-learning-complementary-srtt-hyperscanning-paradigm.md)

## Examples
-

## Key Sources
- Romain Quentin, Lison Fanuel, Mariann Kiss, Marine Vernet, Teodóra Vékony, Karolina Janacsek, Leonardo G. Cohen and Dezso Nemeth. (2021). Statistical learning occurs during practice while high-order rule learning during rest period. npj Science of Learning 6:14. https://doi.org/10.1038/s41539-021-00093-9
