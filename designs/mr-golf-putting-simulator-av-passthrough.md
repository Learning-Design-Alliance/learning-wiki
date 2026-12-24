---
type: design
id: mr-golf-putting-simulator-av-passthrough
title: Mixed reality golf putting simulator with tracked real putter and ball across RW, VR, and AV modes
description: A Unity-based (NVIDIA PhysX, 1/180 s timestep, 90 Hz Meta Quest 3) putting simulator that combines a real Sik Sho putter with a mounted Quest 3 controller and a real golf ball on a PuttView M12 platform with three vis...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-24
sources:
  - id: felix-steiner-2022
    resource: "https://doi.org/xx.xxxx/TVCG.201x.xxxxxxx"
    title: "Felix Steiner, Ke Li, Fabian Räthel, Frank Steinicke. (2022). Mixed Reality Golf Putting: A Comparative Analysis of Golf Putting Performance in Real, Virtual, and Augmented Virtuality Environments. https://doi.org/xx.xxxx/TVCG.201x.xxxxxxx"
    author: Felix Steiner, Ke Li, Fabian Räthel, Frank Steinicke
---

# Mixed reality golf putting simulator with tracked real putter and ball across RW, VR, and AV modes

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A Unity-based (NVIDIA PhysX, 1/180 s timestep, 90 Hz Meta Quest 3) putting simulator that combines a real Sik Sho putter with a mounted Quest 3 controller and a real golf ball on a PuttView M12 platform with three visualization modes. The AV mode uses the Passthrough API to create "a fixed rectangular window (0.75 x 0.50 m) around the ball's start position, revealing a view into the real world", while VR uses a lower-body avatar. Ball physics were calibrated against a Foresight GCQuad launch monitor; simulation accuracy validation showed a mean miss distance difference of 0.028 m (SD = 0.057) for putts under 0.4 m.

## Design Implications

### Context
#### Requirements
- Putter hand-eye calibration and world anchoring via Meta Spatial Anchor SDK to align virtual and physical ball positions
- Real physical putter and ball as proxies to provide haptic and tactile feedback
#### Constraints
- Physical platform (3.67 m × 2.44 m) bounded real putts, so miss distance was compared only between AV and VR
- Full-body tracking could not be implemented because IOBT is incompatible with simultaneous hand and controller tracking
- Flat surface was an intentional simplification for the initial investigation

### Target Learners
- Novice and recreational golfers learning putting

### Learning Goals
- Golf putting accuracy, alignment, and distance/direction control

### Claims
- [Av Holed Percentage Exceeds Vr Golf Putting](../claims/av-holed-percentage-exceeds-vr-golf-putting.md) [+M]
- [Av Miss Distance Smaller Than Vr](../claims/av-miss-distance-smaller-than-vr.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Felix Steiner, Ke Li, Fabian Räthel, Frank Steinicke. (2022). Mixed Reality Golf Putting: A Comparative Analysis of Golf Putting Performance in Real, Virtual, and Augmented Virtuality Environments. https://doi.org/xx.xxxx/TVCG.201x.xxxxxxx
