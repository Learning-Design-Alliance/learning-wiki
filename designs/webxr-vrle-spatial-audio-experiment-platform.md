---
type: design
id: webxr-vrle-spatial-audio-experiment-platform
title: WebXR-based virtual classroom VRLE for spatial audio learning experiments
description: A browser-based virtual reality learning environment built with the WebXR Device API and Three.js, using the Resonance Audio SDK for HRTF-based binaural rendering and room acoustic simulation.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-24
sources:
  - id: russell-v-2026
    resource: "https://doi.org/10.54517/m3676"
    title: "Russell V, O'Mahony B, Murphy D. (2026). The Effects of Spatial Sound on Immediate Memory Recall in a Web-based Virtual Reality Learning Environment. Metaverse. https://doi.org/10.54517/m3676"
    author: "Russell V, O'Mahony B, Murphy D"
---

# WebXR-based virtual classroom VRLE for spatial audio learning experiments

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A browser-based virtual reality learning environment built with the WebXR Device API and Three.js, using the Resonance Audio SDK for HRTF-based binaural rendering and room acoustic simulation. It supported a "build once, deploy everywhere" approach across desktops, mobile devices and VR headsets without plugins, and delivered an adapted Logical Memory narrative recall task with in-VR multiple-choice questions and in-VR questionnaires. The platform targeted a minimum frame rate of 60 FPS to reduce motion sickness, and was deployed in a randomised controlled trial with a Meta Quest 2 HMD.

## Design Implications

### Context
#### Requirements
- Standardised hardware and audio presentation: the study used an identical Meta Quest 2 HMD with integrated headphones and volume fixed at 90% system output
#### Constraints
- The platform is no longer publicly accessible and is unavailable for independent replication or reuse in its original deployed form
- Only data collected under supervised laboratory conditions were retained; remote submissions were excluded

### Target Learners
- Adults aged 18 or older, predominantly university students

### Learning Goals
- Immediate recall of narrative verbal information presented in an immersive virtual classroom

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the virtual classroom** (immerse): no wiki element named. Learner enters the immersive virtual classroom through an identical Meta Quest 2 HMD with integrated headphones at fixed 90% volume.
2. **Hear the narrative** (present): no wiki element named. Learner listens to narrative verbal information rendered with HRTF-based binaural spatial audio in the virtual classroom.
3. **Answer recall questions** (assess): [Assess performance](../elements/assess-performance.md). Learner answers in-VR multiple-choice questions on the narrative just heard.
4. **Complete in-VR questionnaires** (survey): no wiki element named. Learner completes the in-VR questionnaires delivered in the same environment.

## Related Designs
- 

## Examples
-

## Key Sources
- Russell V, O'Mahony B, Murphy D. (2026). The Effects of Spatial Sound on Immediate Memory Recall in a Web-based Virtual Reality Learning Environment. Metaverse. https://doi.org/10.54517/m3676
