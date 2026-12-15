---
type: design
id: personalized-tmr-protocol-element
title: "Personalized TMR protocol: response-contingent cue repetition schedule (1/2/4 PRES by difficulty and accuracy)"
description: "A sleep-based intervention in which auditory cues for 104 semantically related word pairs are replayed during stable NREM 2/NREM 3 sleep, with the number of presentations (PRES) adjusted by learners' prospective diffi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: shin-2025
    resource: "https://doi.org/10.1038/s41539-025-00340-3"
    title: "Shin, G.-H., Kweon, Y.-S., Oh, S., & Lee, S.-W. (2025). Personalized targeted memory reactivation enhances consolidation of challenging memories via slow wave and spindle dynamics. npj Science of Learning 10:47. https://doi.org/10.1038/s41539-025-00340-3"
    author: "Shin, G.-H., Kweon, Y.-S., Oh, S., & Lee, S.-W"
---

# Personalized TMR protocol: response-contingent cue repetition schedule (1/2/4 PRES by difficulty and accuracy)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A sleep-based intervention in which auditory cues for 104 semantically related word pairs are replayed during stable NREM 2/NREM 3 sleep, with the number of presentations (PRES) adjusted by learners' prospective difficulty ratings and pre-sleep recall accuracy: "1 PRES for correct responses at L2, 2 PRES for incorrect responses at L2, and 4 PRES for any response at L3"; no cues were delivered for L1 items. Unlike fixed TMR, cue frequency tracks individual memory trace strength and task difficulty. Prospective three-level difficulty self-ratings (L1–L3) taken after each retrieval trial drive the schedule.

## Design Implications

### Context
#### Requirements
- A sleep expert monitoring EEG in real-time to deliver cues during stable NREM 2 or NREM 3 for at least 10 consecutive 30-s epochs
- Prospective difficulty self-ratings and pre-sleep retrieval accuracy for each word pair
- Cue-to-cue spacing of approximately 5 s exceeding the spindle refractory period
#### Constraints
- Manual administration of auditory stimuli by sleep experts poses challenges for real-world applications
- The small sample per group may limit generalizability of the findings

### Target Learners
- Healthy young adults learning semantically related word pairs (mean age 26.57)

### Learning Goals
- Long-term retention and error correction of paired-associate verbal memories over a 12-hour sleep interval

### Claims
- [Personalized Tmr L3 Accuracy Improvement](../claims/personalized-tmr-l3-accuracy-improvement.md) [+M]
- [Personalized Tmr Error Correction Transitions](../claims/personalized-tmr-error-correction-transitions.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Study word pairs** (encode): no wiki element named. Learn the 104 semantically related word pairs before the sleep interval.
2. **Pre-sleep retrieval trials** (elicit recall): [Retrieval Practice](../elements/retrieval-practice.md). Actively recall each word pair pre-sleep, with accuracy recorded per pair.
3. **Difficulty self-ratings** (self-assess): [Self-Assessment](../elements/self-assessment.md). After each retrieval trial, rate each pair's difficulty as L1–L3 to drive the cue schedule.
4. **Sleep cue replay** (reinforce): no wiki element named. Hear each pair's auditory cue replayed 1, 2, or 4 times during stable NREM sleep — none for L1 items.
5. **Delayed retention test** (assess): no wiki element named. Retest recall after the 12-hour sleep interval to measure long-term retention and error correction.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)
- [Memory Consolidation](../principles/memory-consolidation.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Shin, G.-H., Kweon, Y.-S., Oh, S., & Lee, S.-W. (2025). Personalized targeted memory reactivation enhances consolidation of challenging memories via slow wave and spindle dynamics. npj Science of Learning 10:47. https://doi.org/10.1038/s41539-025-00340-3
