---
type: claim
title: Iterative prompt refinement from V1 to V3 improved NeuralCDM model fit across both cloud and local model classes
description: Iterative prompt refinement from V1 to V3 improved NeuralCDM model fit across both cloud and local model classes
id: prompt-refinement-v1-v3-improves-neuralcdm-fit
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: zhang-et-al-2026
    resource: "https://arxiv.org/abs/2604.16398"
    title: "Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai. (2026). A Framework for Human-AI Q-Matrix Refinement: A NeuralCDM Evaluation. https://arxiv.org/abs/2604.16398"
    author: Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Iterative prompt refinement from V1 to V3 improved NeuralCDM model fit across both cloud and local model classes

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Progression from V1 to V3 prompts yielded consistent NeuralCDM fit gains for cloud and local models alike: GPT-5's High-confidence AUC rose from 0.715 to 0.780 (a 6.5% gain) and Qwen3-8B's from 0.692 to 0.752. [→ Zhang et al. 2026](#zhang-et-al-2026)

## Evidence

### Zhang et al. 2026

Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai. (2026). A Framework for Human-AI Q-Matrix Refinement: A NeuralCDM Evaluation. https://arxiv.org/abs/2604.16398

`q2 · i?` · `causal · r1`

NeuralCDM fit comparison across prompt-engineering versions; "GPT-5’s AUC improved from 0.715 (V1) to 0.780 (V3) in the High-confidence tier, a gain of 6.5%" and "Qwen3-8B improved from 0.692 (V1) to 0.752 (V3), demonstrating that prompt optimization benefits both model classes".

> "GPT-5’s AUC improved from 0.715 (V1) to 0.780 (V3) in the High-confidence tier, a gain of 6.5%. For local models, Qwen3-8B improved from 0.692 (V1) to 0.752 (V3), demonstrating that prompt optimization benefits both model classes."

## Discussion


## Related Claims
- [A GPT-5 (V3) high-confidence Q-matrix achieved the best NeuralCDM fit, exceeding the expert baseline (AUC 0.780 vs 0.717)](gpt5-v3-high-confidence-qmatrix-exceeds-expert-baseline-fit.md) — related
- [Locally deployed Qwen3-8B (V3, High-Only) surpassed the expert baseline AUC (0.752 vs 0.717) despite far fewer parameters](qwen3-8b-v3-high-only-surpasses-expert-baseline-auc.md) — a narrower finding that bears on this claim
- [ChatGPT scores rose from V1 to V3 across assessment types in one uncontrolled pre-post study, with V3 achieving the highest average scores](rubric-integration-improves-chatgpt-scores.md) — related
- [Removing the Q-matrix or the monotonicity assumption from NeuralCDM makes its diagnosis results much less interpretable, as measured by Degree of Agreement](qmatrix-and-monotonicity-needed-for-interpretability.md) — related
- [Refining the Q-matrix with exercise text improves prediction performance of NeuralCDM+ over NeuralCDM](qmatrix-text-refining-improves-prediction.md) — related
