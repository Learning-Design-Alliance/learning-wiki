---
type: design
id: homecoming-vr-treadmill-scenario
title: "Homecoming: a gamified first-person VR treadmill scenario with a virtual companion"
description: Homecoming is a VR scenario implemented in the Unreal Engine, presented from a first-person perspective, in which users help a virtual dog rebuild a deserted world by walking on a treadmill.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: winter-2021
    resource: "https://doi.org/10.1186/s12984-021-00848-w"
    title: "Winter, C., Kern, F., Gall, D., Latoschik, M. E., Pauli, P., & Käthner, I. (2021). Immersive virtual reality during gait rehabilitation increases walking speed and motivation: a usability evaluation with healthy participants and patients with multiple sclerosis and stroke. J NeuroEngineering Rehabil. https://doi.org/10.1186/s12984-021-00848-w"
    author: "Winter, C., Kern, F., Gall, D., Latoschik, M. E., Pauli, P., & Käthner, I"
---

# Homecoming: a gamified first-person VR treadmill scenario with a virtual companion

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
Homecoming is a VR scenario implemented in the Unreal Engine, presented from a first-person perspective, in which users help a virtual dog rebuild a deserted world by walking on a treadmill. The article states it was "aimed at increasing training motivation with an engaging storyline and gamification elements", awarding virtual stars for completed distances and providing encouraging comments from the companion. The storyline is based on self-determination theory, fostering relatedness, competence and autonomy, and the path length was individually adjusted so patients could reach the finish within 7.5 min.

## Design Implications

### Context
#### Requirements
- Synchronization of visual motion speed in the virtual environment with the physical treadmill speed, which the article names as an important measure to prevent simulator sickness
#### Constraints
- The immersive HMD presentation might be less suited for neurological patients with severe visual or cognitive deficits, or limited postural control and balance
- The HMD setup with external sensors is more difficult than a semi-immersive system and requires additional efforts and skills

### Target Learners
- patients with MS or stroke undergoing gait rehabilitation
- healthy adults

### Learning Goals
- increase walking speed during treadmill training
- increase training motivation and adherence

### Claims

- [Hmd Higher Motivation Mood Healthy Not Patients](../claims/hmd-higher-motivation-mood-healthy-not-patients.md) [+M]
- [Hmd Treadmill Higher Walking Speed Patients](../claims/hmd-treadmill-higher-walking-speed-patients.md) [+M]
- [Sense of presence is higher in the immersive HMD presentation than in the semi-immersive monitor presentation for both healthy participants and patients](../claims/hmd-higher-presence-than-monitor.md) [+W]
- [Immersive VR via HMD yields higher treadmill walking speed than semi-immersive VR and no-VR treadmill training in healthy participants](../claims/hmd-treadmill-higher-walking-speed-healthy.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the mission** (frame): [Mission-Based Learning](../elements/mission-based-learning.md). Take on the goal of helping a virtual dog rebuild a deserted world.
2. **Treadmill walking** (practice): [Learning Mechanic](../elements/learning-mechanic.md). Walk on the treadmill while visual motion speed in the virtual environment stays synchronized with the physical treadmill speed.
3. **Earn stars** (reward): no wiki element named. Collect virtual stars for completed walking distances.
4. **Companion encouragement** (encourage): [Provide Feedback](../elements/provide-feedback.md). Hear encouraging comments from the virtual companion while walking.
5. **Reach the finish** (complete): no wiki element named. Complete the individually adjusted path so the finish is reachable within 7.5 min.

## Principles Applied
- [Gamification](../principles/gamification.md)
- [Motivation](../principles/motivation.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Winter, C., Kern, F., Gall, D., Latoschik, M. E., Pauli, P., & Käthner, I. (2021). Immersive virtual reality during gait rehabilitation increases walking speed and motivation: a usability evaluation with healthy participants and patients with multiple sclerosis and stroke. J NeuroEngineering Rehabil. https://doi.org/10.1186/s12984-021-00848-w
