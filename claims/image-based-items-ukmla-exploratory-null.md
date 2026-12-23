---
type: claim
title: "On 20 image-based items o1-Pro scored 90% versus GPT-4o's 75%, a non-significant difference presented as exploratory"
description: "On 20 image-based items o1-Pro scored 90% versus GPT-4o's 75%, a non-significant difference presented as exploratory"
id: image-based-items-ukmla-exploratory-null
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-05
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: vakili-b-2025
    resource: "https://doi.org/10.3352/jeehp.2025.22.30"
    title: "Vakili B, Ahmad A, Zolfaghari M. (2025). Performance of GPT-4o and o1-Pro on United Kingdom Medical Licensing Assessment-style items: a comparative study. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2025.22.30"
    author: Vakili B, Ahmad A, Zolfaghari M.
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# On 20 image-based items o1-Pro scored 90% versus GPT-4o's 75%, a non-significant difference presented as exploratory

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The image-based subset showed 90.0% accuracy for o1-Pro and 75.0% for GPT-4o, not statistically significant (P=0.25). [→ Vakili B 2025](#vakili-b-2025)

## Evidence

### Vakili B 2025

Vakili B, Ahmad A, Zolfaghari M. (2025). Performance of GPT-4o and o1-Pro on United Kingdom Medical Licensing Assessment-style items: a comparative study. Journal of Educational Evaluation for Health Professions. https://doi.org/10.3352/jeehp.2025.22.30

`q3 · i?` · `causal · r2`

Separate analysis of 20 image-based items (clinical photographs, radiology, ECG, histopathology): "o1-Pro achieved an accuracy of 90.0%, while GPT-4o reached 75.0%". McNemar's test gave P=0.25; corrected OR 7.00 with wide 95% CI 0.36–135.52 due to a zero cell.

> "o1-Pro achieved an accuracy of 90.0%, while GPT-4o reached 75.0% (Fig. 3). The contingency table showed that both models answered 15 items correctly, with o1-Pro uniquely answering an additional 3 items that GPT-4o missed."

## Discussion


## Related Claims
- [o1-Pro significantly outperforms GPT-4o on UKMLA-style single-best-answer items (93.0% vs 88.8% accuracy)](mcnemar-significant-o1-pro-advantage-ukmla.md) — related
- [Model strengths differ by question type: Gemini 1.5 Pro leads on A1 recall and image-based questions, Claude 3.5 Sonnet on A2 application, and Gemini and GPT-4o on case analysis](llm-strengths-vary-by-srtp-question-type.md) — related
- [GPT-4o answered image-based USMLE sample items with 89.5% accuracy versus GPT-4's 73.4%, a numerically higher but not statistically significant difference](gpt4o-89-5-percent-image-usmle-accuracy.md) — related
- [GPT-4o answered both image-based PNA questions correctly](gpt-4o-answered-image-questions-correctly.md) — related
- [A sensitivity analysis excluding not-applicable answers (e.g., image-based items) yielded results similar to the main accuracy comparison](cineca-accuracy-sensitivity-analysis-similar-results.md) — related
- [Image-based TMLSE items were more challenging than text-based items, with GPT-5.2 achieving the highest image-based accuracy of 73.3%](image-based-items-challenge-llms-gpt-5-2-best.md) — related
