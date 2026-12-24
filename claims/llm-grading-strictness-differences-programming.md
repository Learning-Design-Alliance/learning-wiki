---
type: claim
title: "LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades"
description: "LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades"
id: llm-grading-strictness-differences-programming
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
    kind: design
    rigour: 2
---

# LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Different LLMs show distinct grading distributions over scores 0, 0.5 and 1, with liberal, restrictive and balanced styles identifiable from grade frequencies. [→ Jukiewicz 2025](#jukiewicz-2025)

## Evidence

### Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i?` · `design · r2`

Descriptive analysis of grade distributions for 18 LLMs over 6081 question–answer pairs, presented in Figure 1 and Table 3. The article reports that models such as "gpt-4o, its mini variant, and claude-haiku-3.5" were liberal, while "deepseek-reasoner and gpt-4.1-nano were dominated by failing grades (0.0)"; balanced models like claude-sonnet-4 used the intermediate 0.5 grade extensively. No effect size is printed.

> "Models such as gpt-4o, its mini variant, and claude-haiku-3.5 exhibited a relatively high proportion of maximum scores (1.0), suggesting a more liberal grading approach"

## Discussion


## Related Claims
- [LLMs differ systematically in grading strictness, forming liberal, restrictive, and balanced grading styles on programming assignments](llms-differ-liberal-restrictive-balanced-grading-styles.md) — possibly the same claim (merge candidate)
- [LLM grading patterns cluster into six groups aligned with vendor families, with highest correlations within same-vendor model families](llm-grading-vendor-specific-six-clusters.md) — related
- [K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6](six-grading-style-clusters.md) — related
- [Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels](llm-tier-differentiation-dental-attending-exam.md) — related
