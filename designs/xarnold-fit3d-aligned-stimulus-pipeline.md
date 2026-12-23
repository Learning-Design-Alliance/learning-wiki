---
type: design
id: xarnold-fit3d-aligned-stimulus-pipeline
title: Fit3D-based aligned stimulus pipeline rendering all three visualization modalities from the same instructor performance
description: "The system's knowledge base is built from the Fit3D dataset, which provides synchronized multi-view 2D video streams and corresponding 3D body poses fitted from motion capture."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: claudio-sirocchi-2026
    resource: "https://doi.org/10.1007/s10055-026-01395-2"
    title: "Claudio Sirocchi, Lorenzo Stacchio, Lucia Migliorelli, Emanuele Frontoni, Adriano Mancini. (2026). Xarnold: assessing the role of virtual humans in immersive fitness environments with aligned flat, multi-view, and 3D parametric visual instruction guidance. Virtual Reality. https://doi.org/10.1007/s10055-026-01395-2"
    author: Claudio Sirocchi, Lorenzo Stacchio, Lucia Migliorelli, Emanuele Frontoni, Adriano Mancini
---

# Fit3D-based aligned stimulus pipeline rendering all three visualization modalities from the same instructor performance

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The system's knowledge base is built from the Fit3D dataset, which provides synchronized multi-view 2D video streams and corresponding 3D body poses fitted from motion capture. For every exercise the pipeline extracts a single-view 2D clip, four synchronized camera views, and a frame-by-frame 3D pose sequence driving the SMPL avatar. The article states: "the three visualization modalities are perfectly aligned at the data level: the 2D videos, the four-screen multi-view layout, and the SMPL avatar all correspond to the same physical performance by the same instructor, with matched temporal structure".

## Design Implications

### Context
#### Requirements
- Aligned multi-view video and 3D pose annotations for each exercise from a single recorded performance
#### Constraints
- The experimental exercise pool used in the reported study covered six movements performed by two dataset subjects (male and female)

### Target Learners
- adults learning workout exercises in immersive fitness settings

### Learning Goals
- fair comparison of visualization modalities for exercise learning

### Claims
- Xarnold Within Subjects 30 Participant Modality Comparison [+M]

## Related Designs
- Xarnold Modular Xr Fitness System

## Examples
-

## Key Sources
- Claudio Sirocchi, Lorenzo Stacchio, Lucia Migliorelli, Emanuele Frontoni, Adriano Mancini. (2026). Xarnold: assessing the role of virtual humans in immersive fitness environments with aligned flat, multi-view, and 3D parametric visual instruction guidance. Virtual Reality. https://doi.org/10.1007/s10055-026-01395-2
