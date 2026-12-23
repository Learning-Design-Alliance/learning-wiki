---
type: claim
title: On the 22 hardest case analysis questions, model-standard answer overlap ranged from 0.30 to 0.83 Jaccard similarity, revealing three error patterns
description: On the 22 hardest case analysis questions, model-standard answer overlap ranged from 0.30 to 0.83 Jaccard similarity, revealing three error patterns
id: jaccard-error-patterns-case-analysis
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: shen-weibin-2026
    resource: "https://doi.org/10.2196/106193"
    title: "Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193"
    author: Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# On the 22 hardest case analysis questions, model-standard answer overlap ranged from 0.30 to 0.83 Jaccard similarity, revealing three error patterns

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For 22 case analysis questions where no model achieved full marks, Jaccard similarity indexes ranged from 0.30 to 0.83, with three typical patterns: high-overlap near-miss (Jaccard ≥0.80), low-overlap knowledge gap (≈0.25), and model differentiation on the same question (e.g., question 26: 0.81 DeepSeek-V3.2 vs 0.62 Doubao-Seed-2.0-Pro vs 0.28 Gemini 3.0 Pro and Qwen3.5-Plus). [→ Shen Weibin 2026](#shen-weibin-2026)

## Evidence

### Shen Weibin 2026

Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193

`q2 · i?` · `design · r2`

Error pattern analysis of Jaccard similarity between model answers and verified standard answers on the 22 unsolved case analysis questions. The authors interpret that rigid scoring may underestimate models' true cognition where overlap is high.

> "For the 22 case analysis questions where no model achieved full marks, the Jaccard similarity indexes ranged from 0.30 to 0.83, revealing 3 typical error patterns (Figure 6)."

## Discussion
Problems in the article itself, found on checking this page against it: The Jaccard range for the 22 unsolved questions is printed as 0.30–0.83, yet the same paragraph gives values of about 0.25, 0.28 and 0.07.

## Related Claims
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — related
- [Pairwise essay similarity was low across the whole sample, with a median Jaccard similarity index of 0.002](low-pairwise-essay-similarity-jaccard.md) — related
- [Models exhibited three distinct answer selection patterns on case analysis questions: cautious (Gemini 3.0 Pro), expansive (Doubao-Seed-2.0-Pro and DeepSeek-V3.2), and low accuracy (Qwen3.5-Plus)](three-answer-selection-patterns-omission-extra-selection.md) — related
- [Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels](llm-tier-differentiation-dental-attending-exam.md) — related
