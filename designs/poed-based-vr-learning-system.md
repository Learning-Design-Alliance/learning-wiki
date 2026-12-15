---
type: design
id: poed-based-vr-learning-system
title: POED-based VR learning system built on UPTALENT SVVR with two-tier diagnostic testing
description: A spherical video-based virtual reality (SVVR) learning system implemented with UPTALENT for a junior high school natural science course.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-29
sources:
  - id: kuanfu-chen-2025
    resource: "https://doi.org/10.1007/s11423-025-10527-5"
    title: "Kuan‑Fu Chen, Gwo‑Jen Hwang, Mei‑Rong Alice Chen. (2025). Precision diagnosis in virtual learning contexts: a predict‑observe‑explain‑diagnose‑based approach to scientific inquiry. Education Tech Research Dev. https://doi.org/10.1007/s11423-025-10527-5"
    author: Kuan‑Fu Chen, Gwo‑Jen Hwang, Mei‑Rong Alice Chen
---

# POED-based VR learning system built on UPTALENT SVVR with two-tier diagnostic testing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A spherical video-based virtual reality (SVVR) learning system implemented with UPTALENT for a junior high school natural science course. The article states the system "consisted of a POEE database, a two-tier test database, a learning material database, an SVVR scene database, and a learning process database". Students predict experimental results, watch experiment videos, explain principles via microphone, and take a two-tier test; the system "automatically determined whether the answer was correct or incorrect, and then proceeded with the corresponding instructional action".

## Design Implications

### Context
#### Requirements
- Teacher-designed two-tier diagnostic questions and supplementary learning materials stored in the system databases
#### Constraints
- The article notes traditional VR application in basic education remains limited due to high development costs and technical complexity, which SVVR addresses as a more accessible alternative

### Target Learners
- eighth-grade junior high school students

### Learning Goals
- learning the factors affecting chemical reaction rate through inquiry-based VR activities

### Claims
- [Poed Vr Better Chemistry Achievement Than Poee](../claims/poed-vr-better-chemistry-achievement-than-poee.md) [+M]

## Patterns Used
- [Predict–Observe–Explain (POE) Cycle](../patterns/predict-observe-explain-cycle.md): structuring each VR chemistry task as a predict → observe (watch the experiment video) → explain cycle, with the two-tier test extending the diagnosis

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Predict** (commit): [Prediction](../elements/prediction.md). Students predict the experimental results before seeing the reaction.
2. **Observe** (watch): [Demonstration](../elements/demonstration.md). Students watch the experiment video in the SVVR scene to see the actual outcome.
3. **Explain** (reason): [Justification & Argumentation](../elements/justification-argumentation.md). Students explain the principles behind what they observed via microphone.
4. **Two-tier diagnosis** (diagnose): [Misconception Probes](../elements/misconception-probes.md). Students take the teacher-designed two-tier diagnostic test that extends the POE cycle.
5. **System follow-up** (respond): no wiki element named. The system checks the answer and proceeds with the corresponding instructional action.

## Related Designs

- [SVVR-supported writing learning system built with EduVenture VR](svvr-writing-learning-system-eduventure.md)

## Examples
-

## Key Sources
- Kuan‑Fu Chen, Gwo‑Jen Hwang, Mei‑Rong Alice Chen. (2025). Precision diagnosis in virtual learning contexts: a predict‑observe‑explain‑diagnose‑based approach to scientific inquiry. Education Tech Research Dev. https://doi.org/10.1007/s11423-025-10527-5
