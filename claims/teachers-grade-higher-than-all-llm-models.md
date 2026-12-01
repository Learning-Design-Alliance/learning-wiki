---
type: claim
title: Teachers systematically assign higher grades than all evaluated LLM grading models
description: Teachers systematically assign higher grades than all evaluated LLM grading models
id: teachers-grade-higher-than-all-llm-models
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

# Teachers systematically assign higher grades than all evaluated LLM grading models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Teachers obtained the highest mean score (0.726, SD = 0.391) and highest median (1, 63.38% of cases) among all grading sources; no model approached this level. [→ Marcin Jukiewicz 2025](#marcin-jukiewicz-2025)

## Evidence

### Marcin Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)

`q2 · i?` · `associational · r2`

Descriptive comparison of human teachers' grades with all 18 models' grades on the same submissions. The study reports "Teachers obtained the highest mean score (0.726, SD = 0.391)", indicating models tended to be stricter, assigning lower scores more frequently while teachers rewarded higher grades more often.

> "Teachers obtained the highest mean score (0.726, SD = 0.391) and the highest median score (1, occurring 3 854 times, 63.38% of all cases) among
all grading sources."

## Discussion


## Related Claims
- [Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability](llm-grading-moderate-human-agreement-icc.md) — related
- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — related
- [In one reviewed study, GPT-4 automated essay scoring showed score inflation, with AI–human rating discrepancies exceeding 1.5 standard deviations in 38% of graduate-level bibliographies](gpt4-essay-score-inflation.md) — related
- [Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-3.5 ICC 0.470), and teachers assign systematically higher mean scores (0.726) than all models](moderate-human-ai-grading-agreement.md) — possibly the same claim (merge candidate)
