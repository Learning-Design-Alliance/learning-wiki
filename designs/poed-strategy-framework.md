---
type: design
id: poed-strategy-framework
title: "POED strategy: extending POEE with a two-tier diagnostic test phase that diagnoses misconceptions and guides knowledge reconstruction"
description: The POED strategy extends the Predict-Observe-Explain-Evaluate (POEE) strategy by replacing the evaluation phase with a two-tier test-based diagnosis phase.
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

# POED strategy: extending POEE with a two-tier diagnostic test phase that diagnoses misconceptions and guides knowledge reconstruction

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The POED strategy extends the Predict-Observe-Explain-Evaluate (POEE) strategy by replacing the evaluation phase with a two-tier test-based diagnosis phase. The article states that "a two-tier test-based learning diagnosis strategy was adopted to replace the evaluation in POEE to diagnose learners' misconceptions and guide them to construct correct knowledge and concepts". In the implemented VR system, students progress through prediction, observation, explanation, and evaluation scenes, then take a two-tier test whose first tier verifies factual knowledge and second tier requires conceptual justification; incorrect answers prompt a choice between retrying or reading supplementary learning materials, and progression is contingent on passing both tiers.

## Design Implications

### Context
#### Requirements
- A two-tier test database with teacher-designed diagnostic questions and supplementary learning materials, plus a learning process database recording student behavior
#### Constraints
- The article notes the two-tier test questions were limited to multiple-choice questions only, which it says cannot diagnose some misconceptions

### Target Learners
- eighth-grade junior high school natural science students

### Learning Goals
- conceptual understanding of factors affecting chemical reaction rate
- diagnosis and correction of science misconceptions

### Claims
- [Poed Vr Better Chemistry Achievement Than Poee](../claims/poed-vr-better-chemistry-achievement-than-poee.md) [+M]
- [Poed Diagnostic Feedback Drives Supplementary Material Use](../claims/poed-diagnostic-feedback-drives-supplementary-material-use.md) [+M]

## Patterns Used
- [Predict–Observe–Explain (POE) Cycle](../patterns/predict-observe-explain-cycle.md): the design's core sequence runs the POE cycle's phases—students commit to a prediction, observe the outcome in VR scenes, then explain and reconcile it with their prediction—before its added two-tier diagnostic test replaces the evaluation step

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Predict** (predict): [Prediction](../elements/prediction.md). Students commit to a prediction about the outcome before observing it.
2. **Observe** (observe): [Simulation](../elements/simulation.md). Students observe the actual outcome of the reaction in the VR scenes.
3. **Explain** (explain): no wiki element named. Students explain the observed outcome and reconcile it with their earlier prediction.
4. **Two-tier diagnostic test** (diagnose): [Misconception Probes](../elements/misconception-probes.md). Students take a two-tier test that first verifies factual knowledge and then requires conceptual justification, diagnosing their misconceptions.
5. **Remediate** (reconstruct): [Model Revision](../elements/model-revision.md). After incorrect answers, students choose between retrying or reading supplementary learning materials to construct correct knowledge and concepts.
6. **Mastery gate** (gate): [Assess performance](../elements/assess-performance.md). Students progress only once they have passed both tiers of the diagnostic test.

## Related Designs
- 

## Examples
-

## Key Sources
- Kuan‑Fu Chen, Gwo‑Jen Hwang, Mei‑Rong Alice Chen. (2025). Precision diagnosis in virtual learning contexts: a predict‑observe‑explain‑diagnose‑based approach to scientific inquiry. Education Tech Research Dev. https://doi.org/10.1007/s11423-025-10527-5
