---
type: design
id: simulated-desaturation-monitor-position-protocol
title: Simulated desaturation intubation protocol with randomized monitor positions on a difficult airway trainer
description: A standardized simulation protocol in which subjects performed direct and video-assisted laryngoscopy once each on a Deluxe Difficult Airway Trainer with randomized monitor position (head, left, right).
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: boccio-e-2026
    resource: "https://doi.org/10.5811/westjem.52933"
    title: "Boccio E, Perkins R, Bonz J. (2026). Patient Monitor Position and Operator Ability to Visualize a Desaturation Event During Intubation. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.52933"
    author: Boccio E, Perkins R, Bonz J
---

# Simulated desaturation intubation protocol with randomized monitor positions on a difficult airway trainer

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A standardized simulation protocol in which subjects performed direct and video-assisted laryngoscopy once each on a Deluxe Difficult Airway Trainer with randomized monitor position (head, left, right). The simulated SpO2 was "programmed to begin at 100% and decrease at a rate of 1% per second 10 seconds after the start of the subject's attempt," with the pitch tone muted. Vital signs were displayed on a 24-inch portable monitor on a rolling cart 1.5 meters above the ground, with cart wheel positions taped to standardize setup across sites.

## Design Implications

### Context
#### Requirements
- Laerdal LLEAP simulation software and a 24-inch portable monitor
- a difficult airway trainer with fully insufflated tongue
- audiovisual capture of attempts for blinded measurement review
#### Constraints
- The maximally insufflated tongue and 1%-per-second desaturation rate may not match all clinical scenarios
- findings apply only to scenarios without auditory pulse oximetry feedback

### Target Learners
- emergency medicine residents

### Learning Goals
- recognition of desaturation during intubation
- procedural performance under standardized simulated conditions

### Claims
- [Side Of Bed Monitor Faster Hypoxia Recognition](../claims/side-of-bed-monitor-faster-hypoxia-recognition.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Standardized setup** (prepare): no wiki element named. Randomizes the monitor position (head, left, right) and tapes cart wheels so the simulation setup is identical across sites.
2. **Simulated intubation attempts** (perform): [Simulation](../elements/simulation.md). Performs direct and video-assisted laryngoscopy once each on the difficult airway trainer.
3. **Desaturation recognition** (recognize): [Simulation](../elements/simulation.md). Detects the SpO2 fall that begins 10 seconds into the attempt, with the pitch tone muted.
4. **Blinded measurement review** (assess): [Assess performance](../elements/assess-performance.md). Has each attempt captured audiovisually for blinded measurement review.

## Related Designs
- 

## Examples
-

## Key Sources
- Boccio E, Perkins R, Bonz J. (2026). Patient Monitor Position and Operator Ability to Visualize a Desaturation Event During Intubation. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.52933
