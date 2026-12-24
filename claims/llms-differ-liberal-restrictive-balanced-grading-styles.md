---
type: claim
title: LLMs differ systematically in grading strictness, forming liberal, restrictive, and balanced grading styles on programming assignments
description: LLMs differ systematically in grading strictness, forming liberal, restrictive, and balanced grading styles on programming assignments
id: llms-differ-liberal-restrictive-balanced-grading-styles
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: marcin-jukiewicz-2025
    resource: "https://doi.org/10.48550/arxiv.2509.26483"
    title: "Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)"
    author: Marcin Jukiewicz
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LLMs differ systematically in grading strictness, forming liberal, restrictive, and balanced grading styles on programming assignments

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Models such as gpt-4o and claude-haiku-3.5 assign high proportions of maximum grades, deepseek-reasoner and gpt-4.1-nano are dominated by failing grades, and models such as claude-sonnet-4 and gemini-2.0-flash-lite extensively use the intermediate 0.5 grade. [→ Marcin Jukiewicz 2025](#marcin-jukiewicz-2025)

## Evidence

### Marcin Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)

`q2 · i?` · `associational · r2`

Descriptive analysis of grade distributions (0, 0.5, 1) across 18 LLMs grading 6,081 programming submissions, shown in Figure 1 and Table 3. The study reports that "Models such as gpt-4o, its mini variant, and claude-haiku-3.5 exhibited a relatively high proportion of maximum scores (1.0)" while deepseek-reasoner and gpt-4.1-nano were dominated by failing grades. Table 3 does not bear this out for gpt-4o-mini, which used the 0.5 grade most (3,096 answers) and gave 1.0 to 1,581. Every model's mean grade (0.290 to 0.608) was below the teachers' mean of 0.726.

> "Models such as gpt-4o, its mini variant, and claude-haiku-3.5 exhibited a relatively high proportion of maximum scores (1.0), suggesting a more liberal grading approach and a tendency to recognize solutions as correct more frequently."

## Discussion
Problems in the article itself, found on checking this page against it: The article contradicts itself: the text calls gpt-4o-mini a high scorer and the clustering section says the gpt-5 and Gemini models mainly give 1.0 with few zeros, but Table 3 shows 0 as the most frequent grade for the gpt-5 models and most Gemini models.

## Related Claims
- [LLM grading patterns cluster into six groups aligned with vendor families, with highest correlations within same-vendor model families](llm-grading-vendor-specific-six-clusters.md) — related
- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — related
- [Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability](llm-grading-moderate-human-agreement-icc.md) — related
- [LLM graders show model-specific precision/recall trade-offs, so a single metric is insufficient to judge grading quality](llm-grader-precision-recall-tradeoffs-single-metric-insufficient.md) — a narrower finding that bears on this claim
- [gpt-4o graded student submissions most correctly in almost all assignments, but gemini-1.0-pro graded the boolean-algebra assignment most correctly](grader-llm-correctness-comparison-socrates.md) — related
- [Three LLMs showed inconsistent systematic bias on multimodal OSPE grading: Claude over-scored by +2.5 points (proportional), Gemini under-scored by −5.0 and ChatGPT by −10.0 points (non-proportional)](llm-ospe-systematic-bias-bland-altman.md) — a narrower finding that bears on this claim
- [Claude-3.7-Sonnet LLM grading preserved student performance rankings relative to human graders (R² = 0.83) while being systematically more stringent](claude-llm-grading-rank-preservation.md) — related
- [LLM error profiles differ by model: GPT-4o shows frequent hallucination, Gemini 2.5 Flash systematic visual-interpretation errors, Gemini 2.5 Pro balanced but reasoning-limited performance](model-specific-llm-error-profiles-csat.md) — related
- [LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades](llm-grading-strictness-differences-programming.md) — possibly the same claim (merge candidate)
- [K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6](six-grading-style-clusters.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
