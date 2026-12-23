---
type: design
id: mr-volumetric-assembly-training-system
title: MR remote assembly training system with four recordable-replayable instruction cues
description: The article describes a Mixed Reality training system built with an HTC Vive Pro Eye HMD, three Azure Kinect depth cameras, and Unity, for a motorcycle engine assembly task.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: sasikumar-p-2021
    resource: "https://doi.org/10.3389/frvir.2021.698523"
    title: "Sasikumar P, Chittajallu S, Raj N, Bai H and Billinghurst M (2021) Spatial Perception Enhancement in Assembly Training Using Augmented Volumetric Playback. Front. Virtual Real. 2:698523. https://doi.org/10.3389/frvir.2021.698523"
    author: Sasikumar P, Chittajallu S, Raj N, Bai H and Billinghurst M
---

# MR remote assembly training system with four recordable-replayable instruction cues

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes a Mixed Reality training system built with an HTC Vive Pro Eye HMD, three Azure Kinect depth cameras, and Unity, for a motorcycle engine assembly task. As the authors state, "We developed a system capable of recording and replaying instructions using four different visual cues": 3D annotations, hand gestures, a rigged avatar, and full-body volumetric playback captured by Kinect cameras arranged in an equilateral triangle. Expert actions were pre-recorded and replayed as spatially aligned instructions while participants performed tasks on a real engine.

## Design Implications

### Context
#### Requirements
- A PC with substantial GPU and memory for volumetric point-cloud processing; the article notes portable HMDs were ruled out because volumetric playback requires computational resources not available in most mobile devices
#### Constraints
- The stitched depth image was slightly noisy around the stitched surfaces; recordings use absolute spatial coordinates, so if the setup moves even slightly all recordings become inaccurate; volumetric playback had a starting delay of about 7 seconds for the first instruction

### Target Learners
- novice trainees in mechanical assembly and maintenance tasks

### Learning Goals
- performing physical assembly and maintenance procedures guided by remote expert demonstrations

### Claims
- [Volumetric Playback Highest Co Presence](../claims/volumetric-playback-highest-co-presence.md) [+M]
- [Volumetric Faster Than Avatar Slower Than Nonembodied](../claims/volumetric-faster-than-avatar-slower-than-nonembodied.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Replayed expert cues** (model): [Procedural Information](../elements/procedural-information.md). Replays pre-recorded expert actions as spatially aligned 3D annotations, hand gestures, a rigged avatar, or full-body volumetric playback.
2. **Guided engine assembly** (practice): no wiki element named. Novice trainees carry out the physical assembly and maintenance procedures on a real engine while following the replayed cues.

## Related Designs

- [Off-the-shelf VR flight simulator replica of a Boeing 737-800NG cockpit with visual, acoustic, and vibrotactile feedback](vrfs-boeing-737-replica-training-element.md)

## Examples
-

## Key Sources
- Sasikumar P, Chittajallu S, Raj N, Bai H and Billinghurst M (2021) Spatial Perception Enhancement in Assembly Training Using Augmented Volumetric Playback. Front. Virtual Real. 2:698523. https://doi.org/10.3389/frvir.2021.698523
