---
type: design
id: asymmetric-teacher-centric-vr-geoscience-framework
title: Asymmetric teacher-centric immersive framework for geoscience education (3D reconstruction + VR + large display)
description: "The article proposes a framework combining 3D reconstruction of geological sites, a teacher-worn VR headset, and a large display so that \"manipulation of virtual replicas of real-world geological sites can be performe..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: andreia-santos-2026
    resource: "https://doi.org/10.3390/geosciences16010028"
    title: "Andreia Santos, Bernardo Marques, João Martins, Rubén Sobral, Carlos Ferreira, Fernando Almeida, Paulo Dias, Beatriz Sousa Santos. (2026). Beyond Traditional Learning with a New Reality: Geoscience Education Enhanced by 3D Reconstruction, Virtual Reality, and a Large Display. Geosciences 16(1), 28. https://doi.org/10.3390/geosciences16010028"
    author: Andreia Santos, Bernardo Marques, João Martins, Rubén Sobral, Carlos Ferreira, Fernando Almeida, Paulo Dias, Beatriz Sousa Santos
---

# Asymmetric teacher-centric immersive framework for geoscience education (3D reconstruction + VR + large display)

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The article proposes a framework combining 3D reconstruction of geological sites, a teacher-worn VR headset, and a large display so that "manipulation of virtual replicas of real-world geological sites can be performed", with the teacher's VR interactions mirrored on the display for the class. Handheld-device captures are processed into virtual replicas, deployed in Unity to a headset, and cast to a projector. Students observe, ask questions and receive immediate feedback without individual headsets. The framework was evaluated in a within-subjects user study against static images and videos.

## Design Implications

### Context
#### Requirements
- A low-cost solution was defined as paramount, since providing each student a VR HMD was considered financially unfeasible
- Support for multiple user-supplied 3D models, selection, manipulation, navigation of points of interest, and authoring features
#### Constraints
- Students cannot actively manipulate the virtual content in real time while the teacher uses the VR headset
- The state/layout of the virtual environment cannot be saved between sessions
- Non-verbal cues between teacher and students are reduced while the teacher is immersed

### Target Learners
- university Geoscience students

### Learning Goals
- understanding of geological sites and 3D spatial relationships in structural geology

### Claims
- [Vr Geoscience Higher Attentional Allocation](../claims/vr-geoscience-higher-attentional-allocation.md) [+M]
- [Vr Geoscience Better Task Communication](../claims/vr-geoscience-better-task-communication.md) [+M]
- [Vr Geoscience Lower Mental Effort](../claims/vr-geoscience-lower-mental-effort.md) [+M]
- [Vr Geoscience Higher Satisfaction](../claims/vr-geoscience-higher-satisfaction.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Replica preparation** (prepare): no wiki element named. Handheld captures of geological sites are processed into virtual replicas, deployed in Unity, and cast to the projector.
2. **Mirrored VR demonstration** (demonstrate): no wiki element named. Students watch the teacher manipulate the virtual geological replica in VR, mirrored on the large display.
3. **Question asking** (inquire): [Question Formulation](../elements/question-formulation.md). Students ask questions about the virtual site while the teacher remains immersed.
4. **Immediate feedback** (give feedback): [Provide Feedback](../elements/provide-feedback.md). Students receive immediate feedback from the teacher without wearing headsets themselves.

## Related Designs
- 

## Examples
-

## Key Sources
- Andreia Santos, Bernardo Marques, João Martins, Rubén Sobral, Carlos Ferreira, Fernando Almeida, Paulo Dias, Beatriz Sousa Santos. (2026). Beyond Traditional Learning with a New Reality: Geoscience Education Enhanced by 3D Reconstruction, Virtual Reality, and a Large Display. Geosciences 16(1), 28. https://doi.org/10.3390/geosciences16010028
