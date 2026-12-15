---
type: design
id: takumi-1-video-simulation-protocol
title: TAKUMI-1 video-plus-simulation training protocol on the da Vinci Skills Simulator
description: TAKUMI-1 is the Training program in Okayama University for minimally invasive surgery evaluated in this trial.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: takagi-k-2023
    resource: "https://doi.org/10.1007/s11701-023-01556-4"
    title: "Takagi K, Hata N, Kimura J, Kikuchi S, Noma K, Yasui K, Fuji T, Yoshida R, Umeda Y, Yagi T, Fujiwara T. (2023). Impact of educational video on performance in robotic simulation training (TAKUMI-1): a randomized controlled trial. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-023-01556-4"
    author: Takagi K, Hata N, Kimura J, Kikuchi S, Noma K, Yasui K, Fuji T, Yoshida R, Umeda Y, Yagi T, Fujiwara T
---

# TAKUMI-1 video-plus-simulation training protocol on the da Vinci Skills Simulator

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
TAKUMI-1 is the Training program in Okayama University for minimally invasive surgery evaluated in this trial. It uses the da Vinci Skills Simulator basic course with nine drills (e.g., sea spikes, camera targeting, suture sponge, thread the ring, energy switching, ring and rail, needle targeting, 30° scope swap), performed consecutively as one cycle for ten cycles, with the intervention arm adding drill-specific educational videos beforehand.

## Design Implications

### Context
#### Requirements
- All participants perform the nine drills consecutively as one cycle and complete ten cycles in total
#### Constraints
- Evaluated only in trainees with no prior robotic simulation experience

### Target Learners
- surgical trainees and experienced surgeons in gastrointestinal and hepatopancreatobiliary surgery

### Learning Goals
- foundational robotic surgery manipulation skills measured by overall, efficiency, and penalty scores

### Claims
- [Educational Video Raises Robotic Simulation Overall Score](../claims/educational-video-raises-robotic-simulation-overall-score.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Drill video** (model): [Demonstration](../elements/demonstration.md). Watch a drill-specific educational video before attempting that drill.
2. **Simulator drill cycle** (practice): [Simulation](../elements/simulation.md). Perform the nine da Vinci Skills Simulator drills consecutively as one cycle.
3. **Ten-cycle repetition** (automate): [Drill & Practice](../elements/drill-practice.md). Repeat the nine-drill cycle until ten cycles are completed.
4. **Scored performance** (assess): [Assess performance](../elements/assess-performance.md). Measure manipulation skill through overall, efficiency, and penalty scores.

## Related Designs
- 

## Examples
-

## Key Sources
- Takagi K, Hata N, Kimura J, Kikuchi S, Noma K, Yasui K, Fuji T, Yoshida R, Umeda Y, Yagi T, Fujiwara T. (2023). Impact of educational video on performance in robotic simulation training (TAKUMI-1): a randomized controlled trial. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-023-01556-4
