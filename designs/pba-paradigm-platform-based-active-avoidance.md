---
type: design
id: pba-paradigm-platform-based-active-avoidance
title: Platform-based active avoidance (PBA) paradigm
description: The PBA paradigm is an operant defensive-learning task in which an auditory tone CS predicts a footshock US and mice avoid shock by moving onto a central platform safe zone within the first 5 s of CS onset.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: hanny-hayeon-lee-2026
    resource: "https://doi.org/10.1038/s41539-026-00453-3"
    title: "Hanny Hayeon Lee, Eul Han & Yong Sang Jo. (2026). CGRP inhibition in the PBN shifts defensive strategy from freezing to active avoidance in a platform-based active avoidance paradigm. npj Science of Learning. https://doi.org/10.1038/s41539-026-00453-3"
    author: "Hanny Hayeon Lee, Eul Han & Yong Sang Jo"
---

# Platform-based active avoidance (PBA) paradigm

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 5 claims rest on one study

## Description
The PBA paradigm is an operant defensive-learning task in which an auditory tone CS predicts a footshock US and mice avoid shock by moving onto a central platform safe zone within the first 5 s of CS onset. The authors developed it because it "eliminates appetitive reinforcement", letting animals learn "to avoid shock by moving onto a permanently available platform without any competing reward demands", thereby isolating threat-driven avoidance and defensive response selection from food-motivation confounds.

## Design Implications

### Context
#### Requirements
- A permanent safe zone (8 × 8 cm platform) continuously available in the operant chamber; an auditory CS (12 kHz, 50 dB) coterminating with a footshock US; trial-by-trial scoring of platform entry within the first 5 s of CS onset by an experimenter blind to shock intensity and group.
#### Constraints
- Continuous platform availability produces stay behaviour (conditioning stay rate: 46%; retention test stay rate: 15%), so passive occupancy must be separated from cue-evoked entries when interpreting avoidance learning.

### Target Learners
- mice (CalcaCre/+ and C57BL/6J, approximately 3-6 months old)

### Learning Goals
- cue-evoked active avoidance (stimulus-response associative learning)
- defensive response selection between passive and active strategies

### Claims

- [Pba 0 3 Ma Optimal Footshock Active Avoidance](../claims/pba-0-3-ma-optimal-footshock-active-avoidance.md) [+M]
- [Freezing levels are negatively correlated with active avoidance performance across mice in the platform-based active avoidance paradigm](../claims/freezing-negatively-correlated-avoidance-pba.md) [+W]
- [Low footshock intensities (0.1-0.2 mA) yield weak avoidance learning in both CGRP-silenced and control mice](../claims/weak-avoidance-low-shock-intensities-both-groups.md) [+W]
- [CGRP silencing reduces freezing at high footshock intensities where control mice show significant increases in freezing](../claims/cgrp-silencing-reduces-freezing-high-intensity.md) [+W]
- [Silencing CGRP neurons in the parabrachial nucleus does not impair active avoidance learning and expands successful avoidance to high footshock intensities](../claims/cgrp-silencing-expands-avoidance-high-intensity.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Cue-shock conditioning** (conditioning): no wiki element named. An auditory tone CS coterminates with a footshock US so the tone comes to predict shock.
2. **Platform avoidance** (avoidance response): no wiki element named. Within the first 5 s of CS onset the mouse avoids shock by moving onto the central platform safe zone.
3. **Trial-by-trial scoring** (scoring): [Performance-Based Assessment](../elements/performance-based-assessment.md). An experimenter blind to shock intensity and group scores platform entry on every trial.
4. **Retention test** (verify persistence): [Summative Assessment](../elements/summative-assessment.md). Avoidance is re-tested after conditioning, separating passive stay behaviour from cue-evoked platform entries.

## Related Designs
- 

## Examples
-

## Key Sources
- Hanny Hayeon Lee, Eul Han & Yong Sang Jo. (2026). CGRP inhibition in the PBN shifts defensive strategy from freezing to active avoidance in a platform-based active avoidance paradigm. npj Science of Learning. https://doi.org/10.1038/s41539-026-00453-3
