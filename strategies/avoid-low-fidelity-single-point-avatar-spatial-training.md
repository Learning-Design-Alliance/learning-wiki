---
type: strategy
id: avoid-low-fidelity-single-point-avatar-spatial-training
title: Avoid low-fidelity single-point-tracked self-avatars in object location training, especially when transferring from low detail virtual environments
description: "The article recommends against single point tracking virtual bodies in spatial training: \"our results suggest that a low fidelity avatar representation can degrade object location memory."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
sources:
  - id: murcia-lópez-m-and-steed-a-2016
    resource: "https://doi.org/10.3389/fict.2016.00024"
    title: "Murcia-López M and Steed A (2016) The Effect of Environmental Features, Self-Avatar, and Immersion on Object Location Memory in Virtual Environments. Front. ICT 3:24. https://doi.org/10.3389/fict.2016.00024"
    author: Murcia-López M and Steed A
---

# Avoid low-fidelity single-point-tracked self-avatars in object location training, especially when transferring from low detail virtual environments

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (1 for, 4 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
The article recommends against single point tracking virtual bodies in spatial training: "our results suggest that a low fidelity avatar representation can degrade object location memory. In our experimental task, this observation is particularly important when the training transfer takes place from a low fidelity VE, where only basic geometric cues are available, to the real world equivalent." The strategy is to omit the avatar or use higher motion fidelity representations.

## Design Implications

### Context
#### Requirements
- Training systems where robust avatar motion fidelity involving full body tracking is not available should consider omitting the virtual body
#### Constraints
- The authors note the need to explore the effect of more complex self-avatars with higher motion fidelity on spatial memory

### Target Learners
- Users of virtual environment training systems without full body tracking

### Target Learning Goals
- Object location memory and spatial knowledge transfer

## Claims

- [A single-point-tracked self-avatar degraded object placement accuracy when learning in the low detail virtual environment](../claims/self-avatar-degrades-low-detail-placement-accuracy.md) [+W]
- [Fidelity and level of immersion interacted, as did fidelity and avatar, in determining object placement error](../claims/fidelity-immersion-avatar-interactions-placement-error.md) [~W]
- [Desktop learners spent far less navigation time inside the object grid than HMD and real-world learners, whose navigation resembled real-world navigation](../claims/desktop-navigation-outside-object-grid.md) [~W]
- [HMD learning produced statistically significant higher object placement accuracy than desktop learning in the high detail virtual environment](../claims/hmd-beats-desktop-high-detail-object-location-memory.md) [~W]
- [Real-world learning yielded lower placement error than HMD learning, which in turn yielded lower error than desktop learning](../claims/real-world-hmd-desktop-placement-error-ordering.md) [~W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Murcia-López M and Steed A (2016) The Effect of Environmental Features, Self-Avatar, and Immersion on Object Location Memory in Virtual Environments. Front. ICT 3:24. https://doi.org/10.3389/fict.2016.00024
