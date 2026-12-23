---
type: claim
title: K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6
description: K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6
id: six-grading-style-clusters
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
---

# K-means and hierarchical clustering identify six optimal clusters of LLMs corresponding to distinct vendor-specific grading philosophies, with a silhouette maximum at k = 6

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Clustering of grading patterns yields six well-separated groups: gpt-5, gpt-4, Gemini, DeepSeek, Claude, and an outlier cluster (gpt-4.1-nano, claude-haiku-3.5). [→ Jukiewicz 2025](#jukiewicz-2025)

## Evidence

### Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i?` · `associational · r2`

K-means and hierarchical clustering (distance metric 1 − ρ) of models' grade distributions, shown in Figures 4–6. Clusters reflect grading styles: gpt-5 and Gemini clusters lean toward maximum scores, DeepSeek favors intermediate 0.5 scores, and the outlier cluster holds atypical models. Silhouette value printed; no effect size.

> "the silhouette coefficient, measuringcohesionandseparation, reacheditsmaximumatk= 6 (approximately0.5), suggesting a transparent partition of the data into six well-separated groups"

## Discussion


## Related Claims
- [LLMs differ systematically in grading strictness: liberal models (gpt-4o, claude-haiku-3.5) assign maximum grades frequently, while restrictive models (deepseek-reasoner, gpt-4.1-nano) are dominated by failing grades](llm-grading-strictness-differences-programming.md) — related
- [LLM grading patterns cluster into six groups aligned with vendor families, with highest correlations within same-vendor model families](llm-grading-vendor-specific-six-clusters.md) — related
- [LLMs differ systematically in grading strictness, forming liberal, restrictive, and balanced grading styles on programming assignments](llms-differ-liberal-restrictive-balanced-grading-styles.md) — related
- [Causal discovery analysis finds four of five LLMs prioritize lexical features in scoring, while DeepSeek R1 uniquely prioritizes syntactic complexity](llm-causal-feature-dependencies-lexical-versus-syntactic.md) — related
- [Six LLMs differ significantly in total scores, forming three performance tiers with distinct consistency levels](llm-tier-differentiation-dental-attending-exam.md) — related
