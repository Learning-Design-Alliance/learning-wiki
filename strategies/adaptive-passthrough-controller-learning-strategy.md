---
type: strategy
id: adaptive-passthrough-controller-learning-strategy
title: Use adaptive video passthrough anchored to controller input for learning unfamiliar, key-dense physical controllers in VR
description: For controller input learning with real, key-dense hardware in VR, the article recommends an adaptive passthrough design rather than tracked hands or animated controller meshes.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: long-cheng-2026
    resource: "https://doi.org/10.1109/TVCG.2026.3679892"
    title: "Long Cheng, Gilberto Mazzola, Samuel Knüsel, Michael Schreiner, and Andreas Kunz. (2026). U-NEXT: A User–Centered New Prototype for Walking Excavator Simulator. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3679892"
    author: Long Cheng, Gilberto Mazzola, Samuel Knüsel, Michael Schreiner, and Andreas Kunz
---

# Use adaptive video passthrough anchored to controller input for learning unfamiliar, key-dense physical controllers in VR

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
For controller input learning with real, key-dense hardware in VR, the article recommends an adaptive passthrough design rather than tracked hands or animated controller meshes. Users begin with hand-tracked passthrough before system alignment, then switch to a fixed passthrough window anchored to the controller's main axis input, yielding "a smaller, disk-shaped window that accurately followed controller movement". This outperformed animated virtual controllers for both speed and error count.

## Design Implications

### Context
#### Requirements
- Passthrough-capable HMD (e.g., Meta Quest 3 with Passthrough over Link) and a simulator whose physical controllers have a known, aligned state
- Logging of key inputs and timestamps for objective measurement
#### Constraints
- PCVR passthrough implementation showed reliability constraints: the game engine crashed on several occasions during development and study, an issue not observed in the animated condition

### Target Learners
- Novice trainees learning complex physical controllers in VR-based simulators

### Target Learning Goals
- Controller input coordination and mapping of commands to physical controls

## Claims

- [Adaptive video passthrough let users enter controller commands faster and with fewer errors than animated virtual controllers](../claims/passthrough-faster-controller-learning-fewer-errors.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Long Cheng, Gilberto Mazzola, Samuel Knüsel, Michael Schreiner, and Andreas Kunz. (2026). U-NEXT: A User–Centered New Prototype for Walking Excavator Simulator. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3679892
