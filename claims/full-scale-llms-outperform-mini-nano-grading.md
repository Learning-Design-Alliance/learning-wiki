---
type: claim
title: Full-scale LLM versions consistently achieve higher agreement with human grades than their mini and nano counterparts
description: Full-scale LLM versions consistently achieve higher agreement with human grades than their mini and nano counterparts
id: full-scale-llms-outperform-mini-nano-grading
aliases: [model-size-grading-agreement]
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
  - id: jukiewicz-2025
    resource: "https://arxiv.org/abs/2509.26483"
    title: "Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483"
    author: Marcin Jukiewicz
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Full-scale LLM versions consistently achieve higher agreement with human grades than their mini and nano counterparts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims

`q2 i?` Full-scale models outperform their simplified counterparts on human-agreement ICC: gpt-4.1 (0.421) vs gpt-4.1-nano (0.204), gpt-5 (0.378) vs gpt-5-nano (0.314), gpt-4o (0.438) vs gpt-4o-mini (0.365). [→ Marcin Jukiewicz 2025](#marcin-jukiewicz-2025)

`q2 i?` Full-scale models outperform their mini and nano counterparts on ICC(2,1) agreement with human teacher grades. [→ Jukiewicz 2025](#jukiewicz-2025)

## Evidence

### Marcin Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483 [doi:10.48550/arxiv.2509.26483](https://doi.org/10.48550/arxiv.2509.26483)

`q2 · i?` · `associational · r2`

ICC(2,1) comparison with human grades across model size variants (Table 5). The study reports "the full gpt-4.1 (0.421) significantly outperforms gpt-4.1-nano (0.204)" and similar patterns for gpt-5 and gpt-4o families, suggesting reduced model complexity diminishes consistency.

> "For instance, the full gpt-4.1 (0.421) significantly outperforms gpt-4.1-nano (0.204).
Similarly, gpt-5 (0.378) performs better than gpt-5-nano (0.314), and gpt-4o
(0.438) outperforms gpt-4o-mini (0.365)."

### Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i?` · `associational · r2`

ICC(2,1) comparison of each model's grades against human teacher grades (Table 5). The printed ICC values for each full-scale/small pair are reported verbatim; the article suggests reducing model complexity diminishes consistency. ICC values are printed as agreement indices; no standardized effect size.

> "For instance, the full gpt-4.1 (0.421) significantly outperforms gpt-4.1-nano (0.204). Similarly, gpt-5 (0.378) performs better than gpt-5-nano (0.314), and gpt-4o (0.438) outperforms gpt-4o-mini (0.365)"

## Discussion



## Related Claims

- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — related
- [Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability](llm-grading-moderate-human-agreement-icc.md) — related
- [LLM ratings of classroom transcripts are more correlated with each other than with expert human ratings, across the same and different tasks](llm-llm-agreement-exceeds-llm-human-classroom-ratings.md) — related
- [GPT-4o mini achieved the lowest ACT balance MAE (6.12) in replicating human supervisor ratings across 49 full transcripts](gpt-4o-mini-lowest-act-balance-mae.md) — related
- [ChatGPT LLM scores showed only moderate agreement with human transcript scores.](llm-moderate-agreement-human-scores.md) — related
- [GPT-4o with few-shot learning offers the best balance of performance, cost, and speed for large-scale assessment, far cheaper than human grading](gpt4o-fewshot-preferred-cost-speed.md) — related
- [GPT-4o self-consistency mode grading of physics explanations reaches agreement with human graders almost identical to the agreement between the human graders themselves](gpt4o-self-consistency-human-level-grading-agreement.md) — related
- [Frontier open-source LLMs translated complex typed student physics responses at about 88% accuracy, 8.5% below the 96.5% human-grader agreement threshold](llm-equation-extraction-88-percent-below-human-threshold.md) — related
- [Sycophancy effects are generally much larger for smaller LLMs, and the newer GPT-4.1 shows more sycophancy than GPT-4o](sycophancy-larger-in-smaller-models.md) — related
- [LLM-scored open responses show predictive validity comparable to human scoring via correlation with MCQ scores on the same learning objectives](predictive-validity-llm-scoring-mcq-correlation.md) — related
- [On the LearnArena benchmark, GPT-4o achieves the best average win rate (0.77), and learning ability improves with model scale but with diminishing gains](learnarena-gpt4o-best-scale-diminishing-gains.md) — related
