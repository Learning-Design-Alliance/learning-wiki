---
type: design
id: vr-table-top-visual-search-trainer
title: Virtual reality table-top search trainer
description: A headset-based practice task developed for police room searching.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: david-j-harris-2021
    resource: "https://doi.org/10.1007/s10055-021-00501-w"
    title: "David J. Harris, Kyle J. Hardcastle, Mark R. Wilson, Samuel J. Vine. (2021). Assessing the learning and transfer of gaze behaviours in immersive virtual reality. Virtual Reality, 25, 961–973. https://doi.org/10.1007/s10055-021-00501-w"
    author: David J. Harris, Kyle J. Hardcastle, Mark R. Wilson, Samuel J. Vine
---

# Virtual reality table-top search trainer

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (1 for, 2 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
A headset-based practice task developed for police room searching. The learner scans household items on a table, selects targets by looking at them and squeezing a trigger, and gets feedback on time, wrong selections and misses. Target identity was unknown at first, so the learner "had to deduce them through trial and error".

## Design Implications

### Context
#### Requirements
- Repeated practice: 198 trials over two visits in the study
- On-screen feedback after every trial
#### Constraints
- Transfer was assessed only within virtual reality, not in real rooms
- Participants were undergraduates with no police training

### Target Learners
- Novice searchers such as non-specialist police officers

### Learning Goals
- Search a space quickly and accurately for relevant items

### Claims
- [Vr Search Practice Speeds Trained Search Task](../claims/vr-search-practice-speeds-trained-search-task.md) [+M]
- [Generic Vr Search Practice Transfers To New Room Search](../claims/generic-vr-search-practice-transfers-to-new-room-search.md) [~M]
- [Trained Gaze Changes Not Evident In Vr Transfer Task](../claims/trained-gaze-changes-not-evident-in-vr-transfer-task.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Trial-and-error search** (deduce): [Experimentation](../elements/experimentation.md). Scans the household items on the table and works out which items are targets because their identity is not given.
2. **Gaze-and-trigger selection** (perform): no wiki element named. Selects candidate items by looking at them and squeezing a trigger.
3. **Per-trial feedback** (correct): [Provide Feedback](../elements/provide-feedback.md). Reads on-screen results after every trial covering time, wrong selections and misses.
4. **Repeated trials** (automate): no wiki element named. Repeats the table-top search over many trials and two visits to search faster and more accurately.
5. **New-room transfer** (transfer): [Transfer Tasks](../elements/transfer-tasks.md). Applies the trained searching to a new room search, assessed inside virtual reality.

## Related Designs
- [Simulations Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md)

## Examples
-

## Key Sources
- David J. Harris, Kyle J. Hardcastle, Mark R. Wilson, Samuel J. Vine. (2021). Assessing the learning and transfer of gaze behaviours in immersive virtual reality. Virtual Reality, 25, 961–973. https://doi.org/10.1007/s10055-021-00501-w
