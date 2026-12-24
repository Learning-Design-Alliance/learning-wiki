---
type: claim
title: Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models
description: Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models
id: moderate-human-ai-grading-agreement
aliases: [llm-grading-moderate-human-agreement-icc]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: jukiewicz-2025
    resource: "https://arxiv.org/abs/2509.26483"
    title: "Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483"
    author: Marcin Jukiewicz
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: jukiewicz-2025-2
    resource: "https://arxiv.org/abs/2509.26483"
    title: "Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483"
    author: Marcin Jukiewicz
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: marcin-jukiewicz-2025
    resource: "https://doi.org/10.48550/arxiv.2509.26483"
    title: "Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)"
    author: Marcin Jukiewicz
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims

`q2 i?` No model reaches the ICC ≥ 0.75 threshold for good agreement with human teachers; all obtained ICC values are below 0.5, formally indicating poor reliability of measurement. [→ Jukiewicz 2025](#jukiewicz-2025)
`q2 i?` Teachers obtained the highest mean score (0.726, SD = 0.391) among all grading sources, indicating models were stricter than teachers. [→ Jukiewicz 2025 (2)](#jukiewicz-2025-2)

`q2 i?` The highest human-model agreement was claude-haiku-3.5 at ICC(2,1) = 0.470 (moderate); the lowest was gpt-4.1-nano at 0.204 (slight); all values below 0.5 formally indicate poor reliability. [→ Marcin Jukiewicz 2025](#marcin-jukiewicz-2025)

## Evidence

### Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i?` · `associational · r2`

ICC(2,1) analysis comparing each of the 18 models' grades against human teacher grades on the same 6081 submissions (Table 5). Lowest was gpt-4.1-nano at ICC = 0.204; most models fell around 0.30–0.43. ICC indices are printed; no standardized effect size.

> "The highest level of agreement was obtained by claude-haiku-3.5, with an ICC value of 0.470, corresponding to a moderate level of agreement"

### Jukiewicz 2025 (2)

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i?` · `design · r2`

Descriptive comparison of teacher grades against all model grades (Section 3.5). The article reports teachers awarded higher scores more often and that none of the models reached a mean close to the teacher level, suggesting a systematic human–machine difference in grading leniency. Printed statistics only; no standardized effect size.

> "Teachers obtained the highest mean score (0.726, SD = 0.391) and the highest median score (1, occurring 3 854 times, 63.38% of all cases) among all grading sources"

### Marcin Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)

`q2 · i?` · `design · r2`

Comparison of each model's grades with human teachers' grades using ICC(2,1) over the 6,081 submissions (Table 5). The study reports claude-haiku-3.5 achieved "an ICC value of 0.470, corresponding to a moderate level of agreement", and that all values below 0.5 formally indicate poor reliability, below the ICC≥0.75 'good' threshold.

> "The highest level of agreement was obtained by claude-haiku-3.5, with an ICC value of 0.470, corresponding to a moderate level of agreement. This is the highest score among the compared models."

## Discussion

*Merged from “Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability” (llm-grading-moderate-human-agreement-icc):* Problems in the article itself, found on checking this page against it: The article contradicts itself: the text calls gpt-4o-mini a high scorer and the clustering section says the gpt-5 and Gemini models mainly give 1.0 with few zeros, but Table 3 shows 0 as the most frequent grade for the gpt-5 models and most Gemini models.

## Related Claims

- [Teachers systematically assign higher grades than all evaluated LLM grading models](teachers-grade-higher-than-all-llm-models.md) — possibly the same claim (merge candidate)
- [More advanced LLMs (ChatGPT 4.0, Claude 3.0 Haiku) did not improve criterion-based grading over ChatGPT 3.5 with the same prompt](advanced-llms-no-grading-improvement.md) — reports the opposite
- [Claude-3.7-Sonnet LLM grading preserved student performance rankings relative to human graders (R² = 0.83) while being systematically more stringent](claude-llm-grading-rank-preservation.md) — related
- [Llama 4 Maverick shows the strongest human-LLM alignment, while Claude Sonnet 4 performs weakest with poor calibration](llama-strongest-human-llm-alignment-claude-weakest.md) — related
- [In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11](llm-grading-mixed-against-human-raters.md) — the general claim this finding bears on, with the studies behind it
- [Sentence embedding models reach only moderate agreement and need human supervision for open-ended grading](embedding-models-moderate-agreement-need-supervision.md) — related
- [Full-scale LLM versions consistently achieve higher agreement with human grades than their mini and nano counterparts](full-scale-llms-outperform-mini-nano-grading.md) — related
- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — related
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — related
- [Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers](llms-differ-liberal-restrictive-balanced-grading-styles.md) — related
- [Claude3 and PaLM2 show substantial agreement but fall short on identifying failing grades](claude3-palm2-substantial-agreement-failing-grades.md) — reports the opposite
- [Frontier open-source LLMs translated complex typed student physics responses at about 88% accuracy, 8.5% below the 96.5% human-grader agreement threshold](llm-equation-extraction-88-percent-below-human-threshold.md) — related
