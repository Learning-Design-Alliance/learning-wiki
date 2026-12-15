---
type: design
id: intelligent-practice-teaching-platform-obgyn
title: Intelligent practice teaching platform with three core modules
description: "The intelligent practice teaching platform is the article's central technological artifact, comprising three interconnected modules: a virtual simulation practice platform using LapSim® Haptic System VR/AR simulation..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: he-lidan-2026
    resource: "https://doi.org/10.1186/s12909-026-08751-5"
    title: "He Lidan, Wu Jianbo, Yang Huijuan, Wang Jinhua, Li Xuemei, Chen Lihong. (2026). Construction and implementation of an AI-enhanced progressive training model for clinical competency development in obstetrics and gynecology residents. BMC Medical Education. https://doi.org/10.1186/s12909-026-08751-5"
    author: He Lidan, Wu Jianbo, Yang Huijuan, Wang Jinhua, Li Xuemei, Chen Lihong
---

# Intelligent practice teaching platform with three core modules

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The intelligent practice teaching platform is the article's central technological artifact, comprising three interconnected modules: a virtual simulation practice platform using LapSim® Haptic System VR/AR simulation for 10 common surgical procedures, an intelligent skills training platform with machine-learning competency assessment and personalized recommendations, and a clinical practice intelligent support platform with decision support and communication simulation. It included "a comprehensive virtual case learning environment containing 60 clinically representative cases stratified by complexity." Residents interacted with rule-based virtual cases in a turn-based format receiving automated feedback.

## Design Implications

### Context
#### Requirements
- VR/AR simulation hardware (LapSim® Haptic System) and expert-validated, rule-based virtual case scenarios
- Machine learning-based competency assessment algorithms fed by individual learning analytics
#### Constraints
- Evaluated only within obstetrics and gynecology residency training at a single institution

### Target Learners
- obstetrics and gynecology residents

### Learning Goals
- procedural skill proficiency, clinical reasoning, and clinical decision-making

### Claims
- [Simulation Gains Largest Low Exposure Procedures](../claims/simulation-gains-largest-low-exposure-procedures.md) [+M]
- [Ai Progressive Training Four Dimension Competency Gains](../claims/ai-progressive-training-four-dimension-competency-gains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VR simulation practice** (practice): [Simulation](../elements/simulation.md). Practice common surgical procedures in the LapSim VR/AR simulator.
2. **Virtual case work** (apply): [Problem Scenario](../elements/problem-scenario.md). Work through clinically representative virtual cases stratified by complexity in a turn-based format.
3. **Automated feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receive automated feedback after each turn in the virtual cases.
4. **Competency assessment** (assess): [Assess performance](../elements/assess-performance.md). Have skills assessed by machine learning and receive personalized recommendations.
5. **Clinical decision support** (transfer): [Decision-Making](../elements/decision-making.md). Use decision support and communication simulation in clinical practice.

## Related Designs

- [Three-module speech-to-sign-language translation architecture with a rule-based translation core](speech-to-sign-translation-three-module-architecture.md)

## Examples
-

## Key Sources
- He Lidan, Wu Jianbo, Yang Huijuan, Wang Jinhua, Li Xuemei, Chen Lihong. (2026). Construction and implementation of an AI-enhanced progressive training model for clinical competency development in obstetrics and gynecology residents. BMC Medical Education. https://doi.org/10.1186/s12909-026-08751-5
