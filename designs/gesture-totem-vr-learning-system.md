---
type: design
id: gesture-totem-vr-learning-system
title: Unity-based interactive digital totem with real-time gesture recognition for learning Italian hand gestures
description: A non-immersive VR application built in Unity3D simulating an airport-terminal information totem where foreign visitors learn iconic Italian hand gestures.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: innocente-2026
    resource: "https://doi.org/10.3390/fi18040177"
    title: "Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L. (2026). Learning Italian Hand Gesture Culture Through an Automatic Gesture Recognition Approach. Future Internet 18(4), 177. https://doi.org/10.3390/fi18040177"
    author: Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L
---

# Unity-based interactive digital totem with real-time gesture recognition for learning Italian hand gestures

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q3` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
A non-immersive VR application built in Unity3D simulating an airport-terminal information totem where foreign visitors learn iconic Italian hand gestures. It combines a Unity front-end, an RGB-D sensing module, and a Python machine-learning recognition module communicating over TCP sockets, in a three-phase interaction: "an instructional phase, a gesture reproduction phase, and a recognition feedback phase". Users watch tutorial videos, perform gestures in front of an Intel RealSense SR305 camera, and receive immediate recognition feedback on the totem interface. The modular design allows the recognition module to be reused in other cultural installations.

## Design Implications

### Context
#### Requirements
- An RGB-D camera and a consumer desktop setup comparable to "common multimedia kiosks" (Intel i7, 16 GB RAM, NVIDIA RTX 3060 in the evaluation)
#### Constraints
- Non-immersive desktop configuration; the system covers only four target static gestures plus an Others rejection class

### Target Learners
- foreign speakers and visitors to Italy with limited familiarity with Italian nonverbal communication

### Learning Goals
- understanding the culturally specific meanings of iconic Italian hand gestures

### Claims
- [Significant Learning Gain Gesture Meaning Recognition](../claims/significant-learning-gain-gesture-meaning-recognition.md) [+M]
- [Sus Median 82 5 Gesture Totem](../claims/sus-median-82-5-gesture-totem.md) [+M]
- [Ues Engagement Profile Gesture Totem](../claims/ues-engagement-profile-gesture-totem.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Instructional phase** (models): [Provide guidance](../elements/provide-guidance.md). Users watch tutorial videos of the target Italian hand gestures.
2. **Gesture reproduction phase** (practice): [Act It Out](../elements/act-it-out.md). Users perform the gestures in front of the RealSense camera.
3. **Recognition feedback phase** (feedback): [Provide Feedback](../elements/provide-feedback.md). The totem interface gives immediate recognition feedback on the performed gesture.

## Related Designs
- 

## Examples
-

## Key Sources
- Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L. (2026). Learning Italian Hand Gesture Culture Through an Automatic Gesture Recognition Approach. Future Internet 18(4), 177. https://doi.org/10.3390/fi18040177
