---
type: claim
title: Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach
description: Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach
id: cosine-similarity-merging-improves-llm-kc-model
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wang-et-al-2025
    resource: "https://arxiv.org/abs/2511.09935"
    title: "Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935"
    author: Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Merging KCs whose labels have cosine similarity above 0.8 improved the item-blocked RMSE from 0.4285 to 0.4259 (t(18) = 5.1306, p < .001), indicating a smaller discrepancy with the expert-designed model. [→ Wang et al. 2025](#wang-et-al-2025)

## Evidence

### Wang et al. 2025

Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935

`q2 · i?` · `design · r2`

Three-fold cross-validation with an Additive Factor Model over ten random seeds compared KC models merged via OpenAI text-embedding cosine similarity at thresholds near 1. The 0.8-threshold model "significantly improves the RMSE from 0.4285 in the vanilla simulated textbook approach to 0.4259", with 428 KCs versus 569.

> "The best model, obtained at a cosine threshold of 0.8, significantly improves the RMSE from 0.4285 in the vanilla simulated textbook approach to 0.4259 (𝑡(18) = 5.1306, 𝑝 < .001), indicating a smaller discrepancy with the expert-designed model LOs-new-MCQ."

## Discussion


## Related Claims
- [KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270](kc-merge-threshold-rmse-tradeoff.md) — a narrower finding that bears on this claim
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](llm-simulated-textbook-kc-worse-than-expert-model.md) — related
- [LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC](llm-kc-labels-superfluous-wording.md) — related
- [DKT-derived KC relation graphs align only weakly and inconsistently with text-derived semantic cosine-similarity structures across datasets, embedding models, and pipelines](dkt-relations-weakly-semantic-aligned.md) — related
