---
type: claim
title: LLaMA4-Maverick achieves the highest BERTScore F1 (0.8347) among 13 LLMs predicting prerequisite skills zero-shot against expert-defined ESCO ground truth
description: LLaMA4-Maverick achieves the highest BERTScore F1 (0.8347) among 13 LLMs predicting prerequisite skills zero-shot against expert-defined ESCO ground truth
id: llama4-maverick-highest-f1-zero-shot-prereq
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: le-and-abel-2025
    resource: "https://arxiv.org/abs/2507.18479"
    title: "Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479"
    author: Ngoc Luyen Le and Marie-Hélène Abel
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLaMA4-Maverick achieves the highest BERTScore F1 (0.8347) among 13 LLMs predicting prerequisite skills zero-shot against expert-defined ESCO ground truth

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a zero-shot evaluation against expert-defined ESCO prerequisite links, LLaMA4-Maverick achieved the highest F1 BERTScore (0.8347), followed closely by Qwen2-72B (0.8262), LLaMA4-Scout (0.8256), and Gemini-2.0-Flash (0.8238). [→ Le and & Abel 2025](#le-and-abel-2025)

## Evidence

### Le and & Abel 2025

Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479

`q2 · i?` · `design · r2`

Quantitative evaluation of 13 LLMs on the ESCO-PrereqSkill benchmark under a standardized zero-shot prompt, scored with Sentence-BERT semantic similarity and BERTScore averaged over the full test set. The results table reports that LLaMA4-Maverick "achieved the highest F 1BERT score (0.8347)". No effect size is printed.

> "LLaMA4-Maverick achieved the highest F 1BERT score (0.8347), followed closely by Qwen2-72B (0.8262), LLaMA4-Scout (0.8256), and Gemini-2.0-Flash (0.8238)."

## Discussion


## Related Claims
- [Bertscore Semantic Similarity Divergence Llm Prereq](bertscore-semantic-similarity-divergence-llm-prereq.md)
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](llms-infer-prerequisite-relationships-zero-shot.md) — a broader claim this one bears on
- [Several strong prerequisite-predicting LLMs respond in under 2 seconds on average, and top performers combine high accuracy with low-to-moderate latency](llm-prereq-latency-under-two-seconds.md) — related
