---
type: claim
title: First-tier LLMs scored significantly higher than Kimi K2.5 and Qwen3.5-Plus but not higher than Baichuan-M3, with no significant differences within the first tier
description: First-tier LLMs scored significantly higher than Kimi K2.5 and Qwen3.5-Plus but not higher than Baichuan-M3, with no significant differences within the first tier
id: post-hoc-first-tier-versus-lower-tier-models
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

# First-tier LLMs scored significantly higher than Kimi K2.5 and Qwen3.5-Plus but not higher than Baichuan-M3, with no significant differences within the first tier

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Post hoc Wilcoxon signed-rank tests with Holm correction showed the 3 first-tier models scored significantly higher than Kimi K2.5 (P=.009-.03) and Qwen3.5-Plus (all P<.001), but not significantly higher than Baichuan-M3 (P=.28-.50), and no significant differences within the first tier (all P>.99). [→ Shen Weibin 2026](#shen-weibin-2026)

## Evidence

### Shen Weibin 2026

Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193

`q2 · i?` · `design · r2`

Post hoc pairwise comparisons on question-level scores from the same 6-model, 3-round evaluation. The article reports the named pairwise contrasts; equivalence between tiers was not tested.

> "Post hoc pairwise comparisons based on question-level scores (Wilcoxon signed-rank tests with Holm correction) showed that the 3 first-tier models scored significantly higher than Kimi K2.5 ( P=.009-.03) and Qwen3.5-Plus (all P<.001), but not significantly higher than Baichuan-M3 ( P=.28-.50)"

## Discussion
Problems in the article itself, found on checking this page against it: The Jaccard range for the 22 unsolved questions is printed as 0.30–0.83, yet the same paragraph gives values of about 0.25, 0.28 and 0.07.

## Related Claims
- [Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels](llm-tier-differentiation-dental-attending-exam.md) — related
- [Gemini 2.5 Pro significantly outperformed GPT-5 on EDAIC questions as the only significant pairwise difference after Holm correction](gemini-outperformed-gpt5-edaic-pairwise.md) — related
