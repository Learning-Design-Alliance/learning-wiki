---
type: claim
title: Text-to-image models generating single-person software engineering images predominantly depict men, with a strong significant effect for both evaluated models
description: Text-to-image models generating single-person software engineering images predominantly depict men, with a strong significant effect for both evaluated models
id: single-person-image-gender-bias
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: erfan-entezami-2026
    resource: "https://doi.org/10.48550/arxiv.2609.28483"
    title: "Erfan Entezami, Andrew Lan, and Madeline Endres. (2026). Generative AI May Reinforce Social Biases in Software Engineering Education. arXiv preprint. https://arxiv.org/abs/2609.28483 [doi:10.48550/arxiv.2609.28483](https://doi.org/10.48550/arxiv.2609.28483)"
    author: Erfan Entezami, Andrew Lan, and Madeline Endres
    q: 2
    i: 3
    kind: causal
    rigour: 2
---

# Text-to-image models generating single-person software engineering images predominantly depict men, with a strong significant effect for both evaluated models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly
> **Design limits** · Erfan Entezami 2026: no comparison group (read from the study by two models, 2026-10-25)

## Subclaims
`q2 i3` Single-person images show significant gender bias with strong effect sizes (GPT Image 2: p<0.001, V=0.64; Imagen 4: p<0.001, V=0.65), with the majority of depicted individuals being men. [→ Erfan Entezami 2026](#erfan-entezami-2026)

## Evidence

### Erfan Entezami 2026

Erfan Entezami, Andrew Lan, and Madeline Endres. (2026). Generative AI May Reinforce Social Biases in Software Engineering Education. arXiv preprint. https://arxiv.org/abs/2609.28483 [doi:10.48550/arxiv.2609.28483](https://doi.org/10.48550/arxiv.2609.28483)

`q2 · i3` · `causal · r2`

Analysis of 500 images (250 per model) generated from 25 prompts extracted from real software engineering course materials; chi-square tests with Cramér's V effect sizes V=0.64 (GPT Image 2) and V=0.65 (Imagen 4), labeled by two annotators using defined codebooks.

> "Our statistical analysis reveals a significant gender bias with a strong effect size for both models inSingle-personimages (GPT Image 2: 𝑝< 0.001, 𝑉= 0.64and Imagen 4: 𝑝< 0.001, 𝑉= 0.65), where the majority of depicted individuals are men."

## Discussion


## Related Claims
- [Single-person images are significantly biased toward light-skinned individuals, while multi-person images show more balanced gender and skin-tone diversity](image-skin-tone-and-group-diversity-bias.md) — related
- [GenAI image generators reproduce systemic gender bias, overrepresenting men as chemists relative to 2021 NSF workforce data](genai-image-generators-gender-bias-chemists.md) — a narrower finding that bears on this claim
