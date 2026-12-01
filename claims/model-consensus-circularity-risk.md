---
type: claim
title: "Most LLMs show high agreement with their own consensus (most models ICC > 0.8), but the article cautions this may reflect consistent replication of shared systematic errors rather than correctness"
description: "Most LLMs show high agreement with their own consensus (most models ICC > 0.8), but the article cautions this may reflect consistent replication of shared systematic errors rather than correctness"
id: model-consensus-circularity-risk
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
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
  - id: jukiewicz-2025-2
    resource: "https://arxiv.org/abs/2509.26483"
    title: "Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483"
    author: Marcin Jukiewicz
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Most LLMs show high agreement with their own consensus (most models ICC > 0.8), but the article cautions this may reflect consistent replication of shared systematic errors rather than correctness

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`–`q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When the majority-vote model grade is the reference, most models reach ICC above 0.8 (gpt-4.1-mini highest at 0.892), while gpt-4.1-nano (0.599) and claude-haiku-3.5 (0.664) diverge. [→ Jukiewicz 2025](#jukiewicz-2025)
`q1 i?` The article warns that evaluating models against their own consensus risks circular reasoning: agreement does not guarantee correctness and may only reflect consistent repetition of the same mistake. [→ Jukiewicz 2025 (2)](#jukiewicz-2025-2)

## Evidence

### Jukiewicz 2025

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q2 · i?` · `design · r2`

ICC(2,1) analysis using the most frequent grade across the 18 models as the reference (Table 6). Most models exceeded 0.8, indicating good agreement with consensus; the lowest were gpt-4.1-nano (0.599) and claude-haiku-3.5 (0.664). Printed ICC values; no standardized effect size.

> "Thehighestagreementwiththisconsensusgradewasobtainedby gpt-4.1-mini (ICC = 0.892), followed closely by claude-opus-4.1 (0.888) and gpt-5-mini (0.877)"

### Jukiewicz 2025 (2)

Marcin Jukiewicz. (2025). A systematic comparison of Large Language Models for automated assignment assessment in programming education: Exploring the importance of architecture and vendor. arXiv preprint. https://arxiv.org/abs/2509.26483

`q1 · i?` · `design · r2`

Authors' methodological interpretation (Section 3.6) of the consensus-reference analysis, citing Wong et al. (2022) on aggregation not necessarily improving reliability. This is an interpretive caution, not a tested result.

> "Evaluating models against their own consensus risks circular reasoning: models similar to the group appear more accurate, while outliers are penalized, even if sometimes correct"

## Discussion


## Related Claims
- [LLMs agree strongly with their own consensus grades (most ICC > 0.8), far more than with human teachers' grades](llm-high-consensus-agreement-circularity-risk.md) — possibly the same claim (merge candidate)
