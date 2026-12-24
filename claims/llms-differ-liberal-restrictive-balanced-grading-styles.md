---
type: claim
title: "Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers"
description: "Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers"
id: llms-differ-liberal-restrictive-balanced-grading-styles
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-24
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

# Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Models such as gpt-4o and claude-haiku-3.5 assign high proportions of maximum grades, deepseek-reasoner and gpt-4.1-nano are dominated by failing grades, and models such as claude-sonnet-4 and gemini-2.0-flash-lite extensively use the intermediate 0.5 grade. [→ Marcin Jukiewicz 2025](#marcin-jukiewicz-2025)

## Evidence

### Marcin Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)

`q2 · i?` · `associational · r2`

Descriptive analysis of grade distributions (0, 0.5, 1) across 18 LLMs grading 6,081 programming submissions, shown in Figure 1 and Table 3. The study reports that "Models such as gpt-4o, its mini variant, and claude-haiku-3.5 exhibited a relatively high proportion of maximum scores (1.0)" while deepseek-reasoner and gpt-4.1-nano were dominated by failing grades. Table 3 does not bear this out for gpt-4o-mini, which used the 0.5 grade most (3,096 answers) and gave 1.0 to 1,581. Every model's mean grade (0.290 to 0.608) was below the teachers' mean of 0.726.

> "Models such as gpt-4o, its mini variant, and claude-haiku-3.5 exhibited a relatively high proportion of maximum scores (1.0), suggesting a more liberal grading approach and a tendency to recognize solutions as correct more frequently."

## Studies bearing on this claim

<!-- synthesis:start -->
*Do AI markers err in a predictable direction, too lenient or too strict, or does it depend on the model and prompt?* This table gathers the studies behind this claim and the 10 narrower claims that bear on it: **11 distinct studies** (5 design, 3 associational, 3 causal), `q2`–`q3`, 1 of 11 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Marcin Jukiewicz 2025](https://doi.org/10.48550/arxiv.2509.26483) | q2 · associational · r2 | i? | this claim |
| [Pecuchova 2025](https://doi.org/10.1007/s40593-025-00517-2) | q2 · design · r2 | i? | [GenAI models differ in how leniently they grade the same answers, with GPTo1, PaLM2 and Cl](genai-grade-differences-wilcoxon.md) (supports) |
| [Baicheng Lin 2026](https://doi.org/10.48550/arxiv.2608.01783) | q2 · design · r2 | i? | [Prompting strategies produce distinct directional bias profiles: Fs+CoT under-scores (bias](strategy-specific-bias-profiles.md) (qualifies) |
| [Akhund 2026](https://doi.org/10.1080/10872981.2026.2684837) | q3 · associational · r2 | i? | [Three LLMs showed inconsistent systematic bias on multimodal OSPE grading: Claude over-sco](llm-ospe-systematic-bias-bland-altman.md) (supports) |
| [Habibullah 2026](https://doi.org/10.48550/arxiv.2609.29333) | q2 · causal · r2 | i3 | [The strict-persona vulnerability replicates on an independent machine-learning exam, but i](strict-persona-effect-exam-specific.md) (qualifies) |
| [Tongxi Liu 2026](https://doi.org/10.1016/j.caeai.2026.100565) | q2 · associational · r1 | i? | [In one study of five LLMs scoring 60 undergraduate essays on IELTS rubric dimensions, syst](llm-essay-scoring-systematic-underestimation.md) (qualifies) |
| [Will Yeadon 2026](https://doi.org/10.48550/arxiv.2603.14732) | q2 · causal · r2 | i? | [Blind AI essay marking is harsher and more variable than human marking, and adding a marki](llm-essay-marking-harsh-low-rank-agreement.md) (qualifies) |
| [Fianko 2026](https://doi.org/10.1007/s44217-026-01837-8) | q3 · causal · r1 | i? | [GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human exami](unguided-ai-overscoring-significant-three-models.md) (qualifies) |
| [Mok 2025](https://doi.org/10.1088/1361-6552/adb92b) | q2 · design · r2 | i? | [Blind LLM grading of undergraduate physics solutions is substantially more lenient than hu](llm-blind-grading-lenient-hallucinations.md) (qualifies) |
| [Jonah L. Donaldson 2026](https://doi.org/10.48550/arxiv.2605.23660) | q2 · design · r2 | i? | [When six earlier LLMs graded university physics solutions with a mark scheme, most over-ma](pb1-ai-grading-over-marking-o3-alignment.md) (qualifies) |
| [Gerd Kortemeyer 2024](https://doi.org/10.1103/physrevphyseducres.20.020144) | q2 · design · r2 | i? | [AI grades more leniently than teaching assistants and clusters rubric item grades more str](ai-grades-leniently-and-holistically.md) (qualifies) |
<!-- synthesis:end -->

## Discussion
Problems in the article itself, found on checking this page against it: The article contradicts itself: the text calls gpt-4o-mini a high scorer and the clustering section says the gpt-5 and Gemini models mainly give 1.0 with few zeros, but Table 3 shows 0 as the most frequent grade for the gpt-5 models and most Gemini models.

## Related Claims
- [LLM grading patterns cluster into six groups aligned with vendor families, with highest correlations within same-vendor model families](llm-grading-vendor-specific-six-clusters.md) — related
- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — related
- [Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability](moderate-human-ai-grading-agreement.md) — related
- [LLM graders show model-specific precision/recall trade-offs, so a single metric is insufficient to judge grading quality](llm-grader-precision-recall-tradeoffs-single-metric-insufficient.md) — a narrower finding that bears on this claim
- [gpt-4o graded student submissions most correctly in almost all assignments, but gemini-1.0-pro graded the boolean-algebra assignment most correctly](grader-llm-correctness-comparison-socrates.md) — related
- [Three LLMs showed inconsistent systematic bias on multimodal OSPE grading: Claude over-scored by +2.5 points (proportional), Gemini under-scored by −5.0 and ChatGPT by −10.0 points (non-proportional)](llm-ospe-systematic-bias-bland-altman.md) — a narrower finding that bears on this claim
- [Claude-3.7-Sonnet LLM grading preserved student performance rankings relative to human graders (R² = 0.83) while being systematically more stringent](claude-llm-grading-rank-preservation.md) — related
- [LLM error profiles differ by model: GPT-4o shows frequent hallucination, Gemini 2.5 Flash systematic visual-interpretation errors, Gemini 2.5 Pro balanced but reasoning-limited performance](model-specific-llm-error-profiles-csat.md) — related
- [LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades](llm-grading-strictness-differences-programming.md) — possibly the same claim (merge candidate)
- [K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6](six-grading-style-clusters.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
