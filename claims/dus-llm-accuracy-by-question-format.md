---
type: claim
title: "Accuracy on DUS questions is strongly sensitive to question format, highest for standard items (89.61%), lower for K-type items (75.71%), and lowest for visual items (55.56%)"
description: "Accuracy on DUS questions is strongly sensitive to question format, highest for standard items (89.61%), lower for K-type items (75.71%), and lowest for visual items (55.56%)"
id: dus-llm-accuracy-by-question-format
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: şahin-nisa-özge-2026
    resource: "https://doi.org/10.1186/s12903-026-09323-1"
    title: "Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1"
    author: Şahin Nisa Özge, Kuştarcı Alper
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Accuracy on DUS questions is strongly sensitive to question format, highest for standard items (89.61%), lower for K-type items (75.71%), and lowest for visual items (55.56%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Accuracy was significantly associated with question format, ordered standard > K-type > visual, with all pairwise comparisons significant. [→ Şahin Nisa Özge 2026](#sahin-nisa-ozge-2026)

## Evidence

### Şahin Nisa Özge 2026

Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1

`q2 · i?` · `design · r2`

Format-level analysis of the same 1,027-question benchmark across eight models, with model-level responses grouped into standard, K-type, and visual items; the association yielded "Cramer's V = 0.218", and all pairwise format comparisons were significant (all p < 0.001).

> "Accuracy was significantly associated with question format (chi-square(2) = 391.690; p < 0.001; Cramer's V = 0.218): 89.61% for standard items (95% CI: 88.87–90.30), 75.71% for K-type items (95% CI: 72.77–78.42), and 55.56% for visual items (95% CI: 49.78–61.18)."

## Discussion


## Related Claims
- [ChatGPT-4o's accuracy on Chinese questions varied by question type, highest for A1-type (76%) and lowest for A2-type (61%)](chatgpt-4o-chinese-question-type-accuracy-varies.md) — related
- [All seven LLMs showed markedly lower accuracy on image-based than text-based DUS questions, with significant text-image gaps for five models but not Gemini or Claude](llms-lower-accuracy-image-based-dus-questions.md) — a narrower finding that bears on this claim
- [Chatbot performance on image-based questions is inconsistent, with most models at 50–75% accuracy](chatbot-image-based-question-weakness.md) — related
- [Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted](llm-x-type-accuracy-penalty-medical-exams.md) — related
