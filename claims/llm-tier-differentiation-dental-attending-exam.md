---
type: claim
title: Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels
description: Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels
id: llm-tier-differentiation-dental-attending-exam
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

# Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The Friedman test showed significant score differences among the 6 models (χ²5=13.1; P=.02); DeepSeek-V3.2, Gemini 3.0 Pro, and Doubao-Seed-2.0-Pro formed a first tier with medians 315.5-319.5 and ICCs 0.73-0.79, Baichuan-M3 and Kimi K2.5 a second tier, and Qwen3.5-Plus a third tier with the lowest, most unstable scores. [→ Shen Weibin 2026](#shen-weibin-2026)

## Evidence

### Shen Weibin 2026

Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193

`q2 · i?` · `design · r2`

Cross-sectional comparative evaluation of 6 LLMs on 400 mock questions across 3 independent testing rounds (7200 evaluations). The omnibus Friedman test was significant, and Table 2 reports medians of 300.0, 319.5, 315.5, 316.5, 288.0, and 270.0 with ICCs including 0.909 for Baichuan-M3 and 0.50 for Qwen3.5-Plus.

> "The Friedman test showed significant differences in scores among the 6 models (χ²5=13.1; P=.02), indicating potential hierarchical differentiation among models"

## Discussion
Problems in the article itself, found on checking this page against it: The Jaccard range for the 22 unsolved questions is printed as 0.30–0.83, yet the same paragraph gives values of about 0.25, 0.28 and 0.07.

## Related Claims
- [Statistical tests show significant grading differences among nearly all pairs of LLMs, with only 7 of 153 pairs statistically indistinguishable](friedman-posthoc-llm-grading-pairs-differ.md) — related
- [DeepSeek-R1 and Qwen2.5-32B significantly outperformed GPT-4o on both question-level and case-level accuracy](deepseek-qwen32b-outperform-gpt4o-clinical-cases.md) — related
- [K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6](six-grading-style-clusters.md) — related
- [LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades](llm-grading-strictness-differences-programming.md) — related
- [Across all question types and languages, Doubao-1.5-pro achieved the highest accuracy (92.0% ± 1.3%) and ChatGPT-4o the lowest (82.8% ± 3.7%) among six LLMs benchmarked](doubao-highest-chatgpt4o-lowest-accuracy.md) — related
- [First-tier LLMs scored significantly higher than Kimi K2.5 and Qwen3.5-Plus but not higher than Baichuan-M3, with no significant differences within the first tier](post-hoc-first-tier-versus-lower-tier-models.md) — related
- [Models exhibited three distinct answer selection patterns on case analysis questions: cautious (Gemini 3.0 Pro), expansive (Doubao-Seed-2.0-Pro and DeepSeek-V3.2), and low accuracy (Qwen3.5-Plus)](three-answer-selection-patterns-omission-extra-selection.md) — related
- [On the 22 hardest case analysis questions, model-standard answer overlap ranged from 0.30 to 0.83 Jaccard similarity, revealing three error patterns](jaccard-error-patterns-case-analysis.md) — related
