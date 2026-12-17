---
type: claim
title: "Overall accuracy on DUS Clinical Sciences questions differs significantly across eight deployed LLM-based systems, with ChatGPT-5 Thinking highest (94.26%) and DeepSeek-v3.1 lowest (80.92%)"
description: "Overall accuracy on DUS Clinical Sciences questions differs significantly across eight deployed LLM-based systems, with ChatGPT-5 Thinking highest (94.26%) and DeepSeek-v3.1 lowest (80.92%)"
id: dus-llm-accuracy-varies-by-model
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: şahin-nisa-özge-2026
    resource: "https://doi.org/10.1186/s12903-026-09323-1"
    title: "Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1"
    author: Şahin Nisa Özge, Kuştarcı Alper
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: şahin-nisa-özge-2026-2
    resource: "https://doi.org/10.1186/s12903-026-09323-1"
    title: "Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1"
    author: Şahin Nisa Özge, Kuştarcı Alper
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Overall accuracy on DUS Clinical Sciences questions differs significantly across eight deployed LLM-based systems, with ChatGPT-5 Thinking highest (94.26%) and DeepSeek-v3.1 lowest (80.92%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Overall accuracy differed significantly across the eight models in paired and aggregate analyses. [→ Şahin Nisa Özge 2026](#sahin-nisa-ozge-2026)
`q2 i?` ChatGPT-5 Thinking achieved the highest accuracy (94.26%) and DeepSeek-v3.1 the lowest (80.92%), with the top two models outperforming the rest. [→ Şahin Nisa Özge 2026 (2)](#sahin-nisa-ozge-2026-2)

## Evidence

### Şahin Nisa Özge 2026

Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1

`q2 · i?` · `design · r2`

Paired benchmark of eight LLM-based systems each answering the same 1,027 DUS Clinical Sciences questions once (N = 8,216 model responses); between-model accuracy differences tested with Cochran's Q and Pearson chi-square, yielding "Cramer's V = 0.136".

> "Overall accuracy differed significantly across models in the paired analysis (Cochran's Q(7) = 247.27; p < 0.001; Kendall's W = 0.034) and in the aggregate comparison (Pearson chi-square(7) = 151.412; N = 8,216; p < 0.001; Cramer's V = 0.136)."

### Şahin Nisa Özge 2026 (2)

Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1

`q2 · i?` · `design · r2`

Same paired benchmark; model-level accuracies with 95% CIs ranked ChatGPT-5 Thinking highest at "(94.26%; 95% CI: 92.66–95.52)" and DeepSeek-v3.1 lowest. Holm-adjusted McNemar tests grouped the top two models together, both ahead of the remaining models.

> "ChatGPT-5 Thinking achieved the highest accuracy (94.26%; 95% CI: 92.66–95.52), followed by Gemini-2.5 Pro (92.50%; 95% CI: 90.73–93.96), whereas DeepSeek-v3.1 showed the lowest accuracy (80.92%; 95% CI: 78.40–83.20)."

## Discussion


## Related Claims
- [Eight LLMs differ significantly in overall accuracy on DUS oral pathology multiple-choice questions, with ChatGPT o1 highest (96/100) and Copilot lowest (61/100)](llm-accuracy-differences-dus-oral-pathology.md) — related
- [LLM accuracy varied by subject area, with oral pathology (94%) and salivary gland diseases (91.8%) highest and radiological anatomy (67.3%) lowest; only Copilot showed a statistically significant across-subject difference](subject-area-accuracy-variation-dus-llms.md) — related
- [On the CDLE benchmark, DeepSeek-R1, GPT-5 Thinking, Gemini 2.5 Pro, and OpenAI o3 significantly outperform GPT-4o in overall accuracy, with Gemini 2.5 Pro highest at 91.67%](cdle-four-llms-outperform-gpt4o-overall.md) — related
