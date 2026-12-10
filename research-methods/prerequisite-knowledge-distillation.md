---
type: research-method
id: prerequisite-knowledge-distillation
title: Prerequisite Knowledge Distillation
description: "The Prerequisite Knowledge Distillation paradigm replaces dependence on external knowledge graphs with a teacher-student architecture: a large teacher LLM (the Prior Knowledge Aware Component) scores candidate concepts against a target via structured JSON prompts, producing soft labels that supervis"
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# Prerequisite Knowledge Distillation

> **Research Method** · [All research methods](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The Prerequisite Knowledge Distillation paradigm replaces dependence on external knowledge graphs with a teacher-student architecture: a large teacher LLM (the Prior Knowledge Aware Component) scores candidate concepts against a target via structured JSON prompts, producing soft labels that supervise a lightweight student ranker. The article states the teacher "activates its internalized world knowledge to perceive conceptual dependency relationships".

## Accounts
<!-- How each source describes or uses the method -->
- **Prerequisite Knowledge Distillation: teacher-student paradigm replacing knowledge graphs**: The Prerequisite Knowledge Distillation paradigm replaces dependence on external knowledge graphs with a teacher-student architecture: a large teacher LLM (the Prior Knowledge Aware Component) scores candidate concepts against a target via structured JSON prompts, producing soft labels that supervise a lightweight student ranker. The article states the teacher "activates its internalized world knowledge to perceive conceptual dependency relationships". (Xiangrui Xiong et al. (2025))

### Claims
- [Ablations show the distillation stage transfers prerequisite knowledge and DKT-based cognitive-state integration contributes to final ranking](../claims/clllrec-ablation-distillation-and-cognitive-state.md) [+M]

## Related Research Methods
-

## Key Sources
- Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041
