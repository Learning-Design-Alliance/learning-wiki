---
type: claim
title: "LLMs answered clinical/case-based pediatric dentistry questions more accurately (93.7%) than theoretical/knowledge-based questions (86.2%)"
description: "LLMs answered clinical/case-based pediatric dentistry questions more accurately (93.7%) than theoretical/knowledge-based questions (86.2%)"
id: llms-higher-accuracy-clinical-than-theoretical-questions
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: gümüş-hüsniye-2026
    resource: "https://doi.org/10.1186/s12909-026-10190-1"
    title: "Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke (2026). How reliable are large language models in pediatric dentistry? Performance of seven artificial intelligence models on dental specialty examination questions (2012–2024). BMC Medical Education. https://doi.org/10.1186/s12909-026-10190-1"
    author: Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: gümüş-hüsniye-2026-2
    resource: "https://doi.org/10.1186/s12909-026-10190-1"
    title: "Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke (2026). How reliable are large language models in pediatric dentistry? Performance of seven artificial intelligence models on dental specialty examination questions (2012–2024). BMC Medical Education. https://doi.org/10.1186/s12909-026-10190-1"
    author: Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: gümüş-hüsniye-2026-3
    resource: "https://doi.org/10.1186/s12909-026-10190-1"
    title: "Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke (2026). How reliable are large language models in pediatric dentistry? Performance of seven artificial intelligence models on dental specialty examination questions (2012–2024). BMC Medical Education. https://doi.org/10.1186/s12909-026-10190-1"
    author: Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LLMs answered clinical/case-based pediatric dentistry questions more accurately (93.7%) than theoretical/knowledge-based questions (86.2%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Overall accuracy was higher for clinical questions (295/315, 93.7%) than for theoretical questions (778/903, 86.2%). [→ Gümüş Hüsniye 2026](#gumus-husniye-2026)
`q2 i?` Among-model accuracy differences were non-significant for clinical questions (p = 0.861) but significant for theoretical questions (p = 0.023, Cramer's V = 0.13). [→ Gümüş Hüsniye 2026 (2)](#gumus-husniye-2026-2)
`q2 i?` Within each model, accuracy did not differ significantly between clinical and theoretical questions (all p > 0.05). [→ Gümüş Hüsniye 2026 (3)](#gumus-husniye-2026-3)

## Evidence

### Gümüş Hüsniye 2026

Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke (2026). How reliable are large language models in pediatric dentistry? Performance of seven artificial intelligence models on dental specialty examination questions (2012–2024). BMC Medical Education. https://doi.org/10.1186/s12909-026-10190-1

`q2 · i?` · `associational · r2`

Overall accuracy by question type in the cross-sectional evaluation of the seven models: "the overall accuracy rate was higher for clinical questions (295/315, 93.7%) than for theoretical questions (778/903, 86.2%)".

> "Table 4 shows that the overall accuracy rate was higher for clinical questions (295/315, 93.7%) than for theoretical questions (778/903, 86.2%)."

### Gümüş Hüsniye 2026 (2)

Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke (2026). How reliable are large language models in pediatric dentistry? Performance of seven artificial intelligence models on dental specialty examination questions (2012–2024). BMC Medical Education. https://doi.org/10.1186/s12909-026-10190-1

`q2 · i?` · `design · r2`

Chi-square tests of model differences within each question type: no difference for clinical questions ("p = 0.861") but significant differences for theoretical questions ("p = 0.023, Cramer's V = 0.13").

> "While accuracy rates did not differ among AI models for clinical questions (p = 0.861), significant differences were observed for theoretical questions (p = 0.023, Cramer's V = 0.13)."

### Gümüş Hüsniye 2026 (3)

Gümüş Hüsniye, Öztürk Gülce, Bahadır Sezer Aybüke (2026). How reliable are large language models in pediatric dentistry? Performance of seven artificial intelligence models on dental specialty examination questions (2012–2024). BMC Medical Education. https://doi.org/10.1186/s12909-026-10190-1

`q2 · i?` · `associational · r2`

Chi-square tests within each of the seven models comparing clinical and theoretical accuracy; the article reports "no statistically significant differences were found between clinical and theoretical questions (All p > 0.05)".

> "Within each model, no statistically significant differences were found between clinical and theoretical questions (All p > 0.05)."

## Discussion


## Related Claims
- [Accuracy rates on pediatric dentistry DSE questions differ significantly among the seven evaluated LLMs, with Gemini Advanced 2.5 Experimental highest (93.7%) and Claude Pro lowest (82.8%)](llm-accuracy-varies-dse-pediatric-dentistry-models.md) — related
- [Gemini 2.5 Pro achieved the highest accuracy (92.44%) on pediatric dentistry DUS questions, significantly outperforming most other LLMs](gemini-2-5-pro-highest-accuracy-pediatric-dus.md) — related
- [Incorrect chatbot responses concentrate in clinical dental sciences rather than fundamental medical sciences](llm-errors-concentrate-clinical-dental-sciences-dus.md) — reports the opposite
- [LLM accuracy did not differ significantly among the seven models within any individual pediatric dentistry subdomain](no-within-subdomain-model-accuracy-differences.md) — related
