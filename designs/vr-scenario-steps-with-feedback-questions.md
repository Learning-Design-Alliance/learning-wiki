---
type: design
id: vr-scenario-steps-with-feedback-questions
title: VR simulation scenario sequence with guided competency steps and feedback questions
description: "The training follows an enumerated competency sequence: greet the older adult and explain the care, inspect the virtual environment for safety, choose and use proper denture cleaning products, and assist cleaning of n..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: lin-pei-chao-2024
    resource: "https://doi.org/10.1186/s12903-024-04249-y"
    title: "Lin Pei-Chao, Wung Shu-Fen, Lin Pei-Chen, Lin Yi-Ching, Lin Cheng-Yu, Huang Hsiao-Ling. (2024). Virtual reality-based simulation learning on geriatric oral health care for nursing students: a pilot study. BMC Oral Health 24, Article 627. https://doi.org/10.1186/s12903-024-04249-y"
    author: Lin Pei-Chao, Wung Shu-Fen, Lin Pei-Chen, Lin Yi-Ching, Lin Cheng-Yu, Huang Hsiao-Ling
---

# VR simulation scenario sequence with guided competency steps and feedback questions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The training follows an enumerated competency sequence: greet the older adult and explain the care, inspect the virtual environment for safety, choose and use proper denture cleaning products, and assist cleaning of natural teeth including moisturizing oral rinses. After the simulation, learners must "correctly answer four questions" covering denture storage, interdental cleaning aids, fluoride toothpaste selection, and dental check-up frequency, and "the learning system would generate feedback to guide the participant to the correct answer."

## Design Implications

### Context
#### Requirements
- A VR system able to present a virtual patient scene, accept remote-control step selections, and deliver corrective feedback on incorrect answers
#### Constraints
- Content was based on prior training of dental health students and targeted geriatric oral health care competencies

### Target Learners
- undergraduate nursing students

### Learning Goals
- operational oral health care skills
- geriatric oral health knowledge

### Claims
- [Vr Training Round1 Knowledge Self Efficacy](../claims/vr-training-round1-knowledge-self-efficacy.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Greet and explain** (initiate care): [Simulation](../elements/simulation.md). Greet the virtual older adult and explain the oral care in the VR patient scene.
2. **Safety inspection** (inspect environment): [Simulation](../elements/simulation.md). Inspect the virtual environment for safety before giving care.
3. **Denture cleaning** (select products): [Decision-Making](../elements/decision-making.md). Choose and use the proper denture cleaning products.
4. **Natural teeth cleaning** (perform care): [Guided Practice](../elements/guided-practice.md). Assist cleaning of natural teeth, including moisturizing oral rinses, as a guided competency step.
5. **Post-simulation questions** (assess knowledge): [Assess performance](../elements/assess-performance.md). Answer four questions covering denture storage, interdental cleaning aids, fluoride toothpaste selection, and dental check-up frequency.
6. **Guided feedback** (correct answers): [Provide Feedback](../elements/provide-feedback.md). Receive system-generated feedback steering the participant to the correct answer.

## Related Designs
- 

## Examples
-

## Key Sources
- Lin Pei-Chao, Wung Shu-Fen, Lin Pei-Chen, Lin Yi-Ching, Lin Cheng-Yu, Huang Hsiao-Ling. (2024). Virtual reality-based simulation learning on geriatric oral health care for nursing students: a pilot study. BMC Oral Health 24, Article 627. https://doi.org/10.1186/s12903-024-04249-y
