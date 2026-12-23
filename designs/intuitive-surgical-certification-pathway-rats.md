---
type: design
id: intuitive-surgical-certification-pathway-rats
title: Intuitive Surgical certification pathway for adopting RATS surgeons
description: "Before performing robot-assisted surgeries, all four surgeons in the study \"received Intuitive Surgical certification, including online Da Vinci technology modules, simulator exercises (> 20 h), and console surgeon tr..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: uchida-tsuyoshi-2025
    resource: "https://doi.org/10.1007/s11701-025-02387-1"
    title: "Uchida Tsuyoshi, Matsubara Hirochika, Tando Chihiro, Mobara Koshi, Muto Mamoru, Sugimura Aya, Nakajima Hiroyuki (2025). Institutional proficiency and learning curves in robotic-assisted thoracoscopic surgery: a single-center retrospective analysis using the cumulative sum method. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-025-02387-1"
    author: Uchida Tsuyoshi, Matsubara Hirochika, Tando Chihiro, Mobara Koshi, Muto Mamoru, Sugimura Aya, Nakajima Hiroyuki
---

# Intuitive Surgical certification pathway for adopting RATS surgeons

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 against) · 2 studies (1 quant-synthesis, 1 review), `q2`–`q3` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
Before performing robot-assisted surgeries, all four surgeons in the study "received Intuitive Surgical certification, including online Da Vinci technology modules, simulator exercises (> 20 h), and console surgeon training (a 1-day course with hands-on practice)." The pathway combines didactic online modules, simulator practice exceeding 20 hours, and a one-day hands-on console course. Each surgeon also brought substantial prior VATS experience, ranging from over 300 to 150 anatomical lung resections, so the pathway supplemented rather than replaced open surgical experience.

## Design Implications

### Context
#### Requirements
- Prior VATS experience in anatomical lung resections characterized the adopters in this program
- Completion of online modules, over 20 hours of simulator exercises, and the 1-day console course
#### Constraints
- The article does not evaluate the pathway in isolation; proficiency outcomes reflect the whole program

### Target Learners
- experienced thoracic surgeons adopting robotic-assisted thoracoscopic surgery

### Learning Goals
- basic robotic console proficiency
- Da Vinci system operation

### Claims

- [Dry lab training on the da Vinci Surgical System was the most common training modality in robotic surgery training studies](../claims/da-vinci-dry-lab-most-common-training-modality.md) [+W]
- [In a non-randomized trial, robot-naive surgeons trained on the da Vinci Skills Simulator and in a pig laboratory outperformed four robot-credentialed surgeons in operative time and estimated blood loss, with no significant difference in GOALS scores](../claims/culligan-simulator-training-outperformed-controls-time-ebl.md) [+W]
- [Two randomized trials found no significant difference in operative performance between surgeons or students trained on a robotic VR simulator and controls, who had no further training in one trial and trained on the real robot in the other](../claims/rcts-no-significant-difference-vr-trained-versus-controls.md) [-M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Online technology modules** (didactic foundation): [Conceptual Overviews](../elements/conceptual-overviews.md). Studies Da Vinci technology through didactic online modules before any hands-on work.
2. **Simulator practice** (simulated rehearsal): [Simulation](../elements/simulation.md). Rehearses console skills on the simulator for more than 20 hours.
3. **Console surgeon course** (supervised practice): no wiki element named. Completes a 1-day console surgeon course with hands-on practice.

## Related Designs

- [Five-step sequential robotic training pathway with benchmark-gated progression](five-step-benchmark-gated-robotic-training-pathway.md)

## Examples
-

## Key Sources
- Uchida Tsuyoshi, Matsubara Hirochika, Tando Chihiro, Mobara Koshi, Muto Mamoru, Sugimura Aya, Nakajima Hiroyuki (2025). Institutional proficiency and learning curves in robotic-assisted thoracoscopic surgery: a single-center retrospective analysis using the cumulative sum method. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-025-02387-1
