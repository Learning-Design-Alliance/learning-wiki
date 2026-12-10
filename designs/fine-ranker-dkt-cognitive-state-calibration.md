---
type: design
id: fine-ranker-dkt-cognitive-state-calibration
title: Fine-Ranker integrating DKT cognitive states for final calibration
description: "The Fine-Ranker calibrates final recommendations by fusing four matching features through an MLP: user-concept affinity, LSTM-encoded historical relevance, the coarse ranking score, and a DKT-derived cognitive-state m..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: xiangrui-xiong-2025
    resource: "https://arxiv.org/abs/2511.17041"
    title: "Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041"
    author: Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun
---

# Fine-Ranker integrating DKT cognitive states for final calibration

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The Fine-Ranker calibrates final recommendations by fusing four matching features through an MLP: user-concept affinity, LSTM-encoded historical relevance, the coarse ranking score, and a DKT-derived cognitive-state match. Its DKT feature "computes a matching score via the dot product between the cognitive state vector from the DKT[14] module (after a projection) and the candidate concept’s embedding".

## Design Implications

### Context
#### Requirements
- A DKT module producing a projected cognitive state vector
- Candidate pre-selection and feature projection to maintain computational efficiency
#### Constraints
- 

### Target Learners
- MOOC learners

### Learning Goals
- calibrating recommendation difficulty to the learner's current knowledge state

### Claims
- [Clllrec Ablation Distillation And Cognitive State](../claims/clllrec-ablation-distillation-and-cognitive-state.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041
