---
type: claim
title: "Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality"
description: "Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality"
id: prompt-guidelines-halve-item-writing-flaws
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: gundam-rohit-2026
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: gundam-rohit-2026-2
    resource: "https://doi.org/10.3352/jeehp.2026.23.36"
    title: "Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36"
    author: Gundam Rohit
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Inserting 10 item-writing guidelines into the generation prompt halves the odds of a structural flaw (adjusted OR 0.50), reducing prevalence from 23.4% to 13.6%, but does not demonstrably improve content quality

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Guidelines in the prompt reduced the prevalence of any flaw from 23.4% to 13.6% (adjusted OR, 0.50; 95% CI, 0.45–0.56), with heterogeneous effects across models (I2=82%). [→ Gundam Rohit 2026](#gundam-rohit-2026)
`q3 i?` The guideline effect was robust to paraphrasing (OR, 0.51) and to using a neutral output template (OR, 0.46 under the neutral template). [→ Gundam Rohit 2026 (2)](#gundam-rohit-2026-2)

## Evidence

### Gundam Rohit 2026

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Prompt experiment across 15 LLMs generating 400 items per model×condition cell, analyzed by logistic regression with model and specialty covariates and topic-clustered errors. The article reports the guidelines "reduced the prevalence of any flaw from 23.4% to 13.6%" with significant effects for 12 of 15 models.

> "The guidelines reduced the prevalence of any flaw from 23.4% to 13.6% (adjusted OR, 0.50; 95% CI, 0.45–0.56; P<0.001). The effect was heterogeneous (I2=82%) and significant for 12 of 15 models"

### Gundam Rohit 2026 (2)

Gundam Rohit. (2026). Item-writing flaws and answer-position bias in large language model-generated medical multiple-choice questions: a benchmark study of 15 models with an open corpus and a rule-based detector. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2026.23.36

`q3 · i?` · `causal · r2`

Paraphrase arm (3,000 items) and guided-neutral arm (3,000 items) tested whether the effect depended on guideline wording or template. The article reports the paraphrased guidelines "reproduced the effect (OR, 0.51)" and the effect was equally large under the neutral template.

> "The paraphrased guidelines reproduced the effect (OR, 0.51; 95% CI, 0.45–0.57). In the guided-neutral arm, the guided prompt yielded a flaw rate similar to that under the standard template (12.6% vs. 13.6%; OR, 0.92; 95% CI, 0.81–1.04), and the guideline effect was equally large under the neutral template (OR, 0.46; 95% CI, 0.40–0.53)"

## Discussion


## Related Claims
- [Plain-prompt LLM-generated medical MCQs show no format flaws but 23.4% carry a structural cueing flaw, versus 17.3% of retired NBME 5-option items, with the longest-option key accounting for most of the gap](llm-mcq-plain-prompt-flaw-prevalence-vs-nbme.md) — related
- [No LLM judge tested reached the prespecified agreement with human labels on course items, and the best judge's agreement with physicians (κ=0.53–0.56 on differently defined composites) is preliminary, so physician review of content remains necessary](llm-judges-insufficient-agreement-physician-review-needed.md) — related
- [Answer-key position-A bias in LLM-generated MCQs arises mostly from the example letter in the output template: replacing it with a neutral placeholder cut keys at A from 54% to 23%](template-example-letter-causes-position-a-bias.md) — related
