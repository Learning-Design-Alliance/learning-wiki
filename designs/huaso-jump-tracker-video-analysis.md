---
type: design
id: huaso-jump-tracker-video-analysis
title: Tracker-based video analysis of the historical Huaso jump recording as a kinematics data source
description: "The element is the kinematic analysis of the 1949 Huaso–Larraguibel jump audiovisual record using the free Tracker software, which \"makes it possible to sequence videos and extract motion data frame by frame\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: mauricio-echiburu-2026
    resource: "https://arxiv.org/abs/2604.01343"
    title: "Mauricio Echiburu, José L. Marcos, René Ríos & Robinson Moreno Martínez. (2026). Kinematics in Context: The Record Jump of Huaso and Larraguibel as a Teaching Resource for Physics. https://arxiv.org/abs/2604.01343"
    author: "Mauricio Echiburu, José L. Marcos, René Ríos & Robinson Moreno Martínez"
---

# Tracker-based video analysis of the historical Huaso jump recording as a kinematics data source

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The element is the kinematic analysis of the 1949 Huaso–Larraguibel jump audiovisual record using the free Tracker software, which "makes it possible to sequence videos and extract motion data frame by frame". Frames 63 to 131 were selected, covering 68 frames at a 0.02 s interval (1.36 s total), tracking points including the horse muzzle, forelimb, hind limb, and the horse and rider centers of mass. The known 2.47 m obstacle height served as the spatial scale standard; horizontal displacement was discarded due to camera motion.

## Design Implications

### Context
#### Requirements
- A known reference length in the recording (the 2.47 m obstacle height) to establish the spatial scale
#### Constraints
- The recording presents a slight angular sweep and variations in camera height, so horizontal displacement was discarded and the study focused on vertical motion
- All available audiovisual records originate from the same historical video

### Target Learners
- physics students analyzing real video data

### Learning Goals
- uniformly accelerated motion
- kinematics and dynamics of vertical motion
- energy and momentum concepts

### Claims
- Huaso Jump Fitted Acceleration 9 6 Percent Deviation [+M]
- Huaso Jump Flight Time 4 Percent Agreement [+M]
- Huaso Jump Impact Force Energy Power Estimates [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Frame selection** (prepare): no wiki element named. Select the jump segment of the 1949 recording — frames 63 to 131, 68 frames at a 0.02 s interval covering 1.36 s.
2. **Scale calibration** (calibrate): no wiki element named. Establish the spatial scale of the recording using the known obstacle height as the reference length.
3. **Point tracking** (extract): [Data Analysis](../elements/data-analysis.md). Track the horse muzzle, forelimb, hind limb, and the horse and rider centers of mass frame by frame in Tracker to turn the video into motion data.
4. **Vertical-motion analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Discard horizontal displacement because of camera motion and analyze the vertical motion of the jump toward the kinematics, energy, and momentum goals.

## Related Designs
- 

## Examples
-

## Key Sources
- Mauricio Echiburu, José L. Marcos, René Ríos & Robinson Moreno Martínez. (2026). Kinematics in Context: The Record Jump of Huaso and Larraguibel as a Teaching Resource for Physics. https://arxiv.org/abs/2604.01343
