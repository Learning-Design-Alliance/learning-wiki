---
type: claim
title: Cloud-hosted GPT-5 reproduced expert misconception mappings with higher recall and F1 than local Llama-3.1-8B
description: Cloud-hosted GPT-5 reproduced expert misconception mappings with higher recall and F1 than local Llama-3.1-8B
id: cloud-gpt5-higher-expert-alignment-than-local-llama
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
    kind: design
    rigour: 2
---

# Cloud-hosted GPT-5 reproduced expert misconception mappings with higher recall and F1 than local Llama-3.1-8B

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the High-Only confidence configuration, GPT-5 achieved the highest Recall (0.5395) and Micro-F1 (0.4852) against the expert-defined Q-matrix, outperforming the Llama-3.1-8B baseline (Recall=0.1842; Micro-F1=0.2105). [→ Zhang et al. 2026](#zhang-et-al-2026)

## Evidence

### Zhang et al. 2026

Ying Zhang, Ningxi Cheng, Yizhu Gao, Hongmei Li, Lehong Shi, Nicholas Young, Geng Yuan, and Xiaoming Zhai. (2026). A Framework for Human-AI Q-Matrix Refinement: A NeuralCDM Evaluation. https://arxiv.org/abs/2604.16398

`q2 · i?` · `design · r2`

Confusion-matrix consistency analysis treating the expert-defined Q-matrix as the reference standard; in the High-Only configuration "GPT-5 achieved the highest Recall (0.5395) and Micro-F1 (0.4852), significantly outperforming the Llama-3.1-8B baseline (Recall=0.1842; Micro-F1=0.2105)".

> "GPT-5 achieved the highest Recall (0.5395) and Micro-F1 (0.4852), significantly outperforming the Llama-3.1-8B baseline (Recall=0.1842; Micro-F1=0.2105)."

## Discussion


## Related Claims
- [Self-hosted open-weight LLMs offer privacy, reproducibility, and environmental advantages over commercial LLM interfaces in educational ITSs](self-hosted-llm-advantages-education.md) — related
- [Fine-tuned Llama-3.1-8B model outperforms GPT-4o and Claude-3.5-Sonnet at rating the four resistance-response mechanisms](finetuned-llama-outperforms-baselines-resistance-mechanisms.md) — related
- [GPT-3's recall varies significantly across talk moves, performing far worse than RoBERTa for Connecting](gpt3-recall-varies-connecting-worst.md) — related
- [Under identical LoRA hyperparameters and training data, the 27B Gemma model outperforms the 70B LLaMA model on every computed essay-scoring metric](model-scale-not-predictor-lora-scoring.md) — related
- [A GPT-5 (V3) high-confidence Q-matrix achieved the best NeuralCDM fit, exceeding the expert baseline (AUC 0.780 vs 0.717)](gpt5-v3-high-confidence-qmatrix-exceeds-expert-baseline-fit.md) — related
