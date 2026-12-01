---
type: claim
title: Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models
description: Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models
id: moderate-human-ai-grading-agreement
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
---

# Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` No model reaches the ICC ≥ 0.75 threshold for good agreement with human teachers; all obtained ICC values are below 0.5, formally indicating poor reliability of measurement. [→ Jukiewicz 2025](#jukiewicz-2025)
`q2 i?` Teachers obtained the highest mean score (0.726, SD = 0.391) among all grading sources, indicating models were stricter than teachers. [→ Jukiewicz 2025 (2)](#jukiewicz-2025-2)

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

## Discussion


## Related Claims
- [Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability](llm-grading-moderate-human-agreement-icc.md) — possibly the same claim (merge candidate)
- [Teachers systematically assign higher grades than all evaluated LLM grading models](teachers-grade-higher-than-all-llm-models.md) — possibly the same claim (merge candidate)
- [More advanced LLMs (ChatGPT 4.0, Claude 3.0 Haiku) did not improve criterion-based grading over ChatGPT 3.5 with the same prompt](advanced-llms-no-grading-improvement.md) — reports the opposite
- [Claude-3.7-Sonnet LLM grading preserved student performance rankings relative to human graders (R² = 0.83) while being systematically more stringent](claude-llm-grading-rank-preservation.md) — related
- [Llama 4 Maverick shows the strongest human-LLM alignment, while Claude Sonnet 4 performs weakest with poor calibration](llama-strongest-human-llm-alignment-claude-weakest.md) — related
