---
type: design
id: shared-lecture-adjunct-comparison-design
title: Shared-lecture-plus-adjunct design for comparing modality-specific training components
description: "The study's design framework holds both modalities constant in everything except the modality-specific component: both groups first receive the same standardized instructor-led lecture, then receive either simulation..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: telli-serkan-2026
    resource: "https://doi.org/10.1186/s12909-026-09128-4"
    title: "Telli Serkan, Camgöz Süleyman, Yaman Merve, Arslan Seyda Ferah. (2026). Facilitated interactive video versus simulation-based training after a standardized lecture for basic life support in medical students: a randomized trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-09128-4"
    author: Telli Serkan, Camgöz Süleyman, Yaman Merve, Arslan Seyda Ferah
---

# Shared-lecture-plus-adjunct design for comparing modality-specific training components

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The study's design framework holds both modalities constant in everything except the modality-specific component: both groups first receive the same standardized instructor-led lecture, then receive either simulation practice with debriefing or facilitated interactive video, standardized to the same 40-minute modality-specific duration. This lets the trial compare "the added value of post-lecture training formats", though it means the independent effect of each stand-alone modality cannot be isolated.

## Design Implications

### Context
#### Requirements
- An identical standardized lecture delivered by the same instructor team before the modality-specific intervention
- Standardized modality-specific duration across groups
#### Constraints
- A substantial portion of observed knowledge gain is likely attributable to the shared lecture and test–retest exposure
- Better suited to comparing post-lecture formats than isolating stand-alone modality effects

### Target Learners
- undergraduate medical students

### Learning Goals
- procedural and knowledge outcomes for resuscitation training

### Claims
- [Bls Prepost Knowledge Gain Both Groups](../claims/bls-prepost-knowledge-gain-both-groups.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Shared lecture** (instruct): [Lectures](../elements/lectures.md). Delivers the same standardized instructor-led lecture to both groups before the modality-specific intervention.
2. **Modality-specific practice** (practice): [Simulation](../elements/simulation.md). Practices in either simulation or facilitated interactive video, held to the same 40-minute duration across groups.
3. **Debrief** (reflect): [Provide Feedback](../elements/provide-feedback.md). Debriefs learners after the simulation practice in the simulation arm.

## Principles Applied
- [Debriefing](../principles/debriefing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Telli Serkan, Camgöz Süleyman, Yaman Merve, Arslan Seyda Ferah. (2026). Facilitated interactive video versus simulation-based training after a standardized lecture for basic life support in medical students: a randomized trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-09128-4
