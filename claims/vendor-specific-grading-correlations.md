---
type: claim
title: Grading patterns of LLMs from the same vendor correlate strongly, with Spearman coefficients up to about 0.89 within the gpt-5 family
description: Grading patterns of LLMs from the same vendor correlate strongly, with Spearman coefficients up to about 0.89 within the gpt-5 family
id: vendor-specific-grading-correlations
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
    i: 1
    kind: associational
    rigour: 2
---

# Grading patterns of LLMs from the same vendor correlate strongly, with Spearman coefficients up to about 0.89 within the gpt-5 family

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2` · `i1` small
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i1` Spearman correlations between models' grading patterns range from approximately 0.55 to 0.89, with the highest values within vendor families. [→ Jukiewicz 2025](#jukiewicz-2025)

## Evidence

### Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i1` · `associational · r2`

Spearman rank correlation analysis of grading patterns across all 18 models (Figure 2). The article reports intra-vendor correlations such as "ρ≈0.80–0.89" for the gpt-5 group and ρ≈0.79–0.83 within the Gemini family, with lower values (0.55–0.68) for deviating models like claude-haiku-3.5 and gpt-4.1-nano.

> "The highest correlations are observed within groups of models provided by the same vendor, particularly between gpt-5-mini, gpt-5, and gpt-5-nano (ρ≈0.80–0.89)"

## Discussion


## Related Claims
- [LLM grading patterns cluster into six groups aligned with vendor families, with highest correlations within same-vendor model families](llm-grading-vendor-specific-six-clusters.md) — possibly the same claim (merge candidate)
- [LLM-generated difficulty ratings show only moderate rank alignment with empirical student performance on basic arithmetic items](llm-difficulty-moderate-rank-alignment-arithmetic.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — related
