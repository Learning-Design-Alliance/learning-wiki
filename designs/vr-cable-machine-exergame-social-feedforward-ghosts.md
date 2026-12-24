---
type: design
id: vr-cable-machine-exergame-social-feedforward-ghosts
title: VR cable-machine exergame with social feedforward replay ghosts and movement-quality scoring
description: A Unity 2022.3 LTS exergame connecting a Life Fitness G7 cable machine and a Meta Quest Pro headset via a custom 3D-printed connector, mapping standing triceps pulldowns onto laser attacks in a science-fiction setting.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: zixuan-wang-2026
    resource: "https://doi.org/10.1007/s10055-026-01495-z"
    title: "Zixuan Wang, Mark Billinghurst, Burkhard C. Wünsche. (2026). Stronger together? personality, feedforward, and social play in a VR resistance training exergame. Virtual Reality. https://doi.org/10.1007/s10055-026-01495-z"
    author: Zixuan Wang, Mark Billinghurst, Burkhard C. Wünsche
---

# VR cable-machine exergame with social feedforward replay ghosts and movement-quality scoring

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A Unity 2022.3 LTS exergame connecting a Life Fitness G7 cable machine and a Meta Quest Pro headset via a custom 3D-printed connector, mapping standing triceps pulldowns onto laser attacks in a science-fiction setting. "feedforward, implemented as replayed visual traces of prior performance" creates social ghosts that reproduce repetition timing, quality scores, and weapon-fire patterns. A weighted scoring system combines trajectory similarity with Dimensionless Squared Jerk (QualityScore = 0.7·Sim + 0.3·(1−DSJ)). Ready Player Me avatars represent self, friend, or stranger targets consistently across conditions.

## Design Implications

### Context
#### Requirements
- Pre-existing friend dyads for social target conditions
- A solo recording block to generate baseline performance data for feedforward ghosts
- Individualized load calibration with controlled form
#### Constraints
- The study focused on the standing triceps pulldown, a standardized single-joint cable movement
- Ghosts are non-reactive replays that do not respond to the live participant's actions
- Stranger ghosts are sampled from a de-identified library excluding the focal participant, their dyad partner, and same-session recordings

### Target Learners
- Healthy adults aged 19–32 recruited in friend dyads

### Learning Goals
- Resistance training movement quality and technique
- Exercise motivation and engagement in loaded resistance training

### Claims
- [Competition Higher Movement Quality Than Cooperation Vr Resistance](../claims/competition-higher-movement-quality-than-cooperation-vr-resistance.md) [+M]
- [Friend Targets Higher Interest Enjoyment Than Stranger](../claims/friend-targets-higher-interest-enjoyment-than-stranger.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Load calibration** (prepare): no wiki element named. Calibrates an individualized cable load while keeping form controlled.
2. **Baseline recording** (record): no wiki element named. Performs the triceps pulldown solo to generate baseline performance data for the feedforward ghosts.
3. **Ghosted exergame play** (perform): [Learning Mechanic](../elements/learning-mechanic.md). Repeats standing triceps pulldowns mapped onto laser attacks alongside replayed ghost traces of prior performance.
4. **Movement-quality scoring** (assess): [Assessment Mechanic](../elements/assessment-mechanic.md). Earns a weighted score combining trajectory similarity with movement jerk.

## Related Designs
- 

## Examples
-

## Key Sources
- Zixuan Wang, Mark Billinghurst, Burkhard C. Wünsche. (2026). Stronger together? personality, feedforward, and social play in a VR resistance training exergame. Virtual Reality. https://doi.org/10.1007/s10055-026-01495-z
