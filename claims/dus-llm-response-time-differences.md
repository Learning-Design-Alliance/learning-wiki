---
type: claim
title: Response times differ substantially across LLM-based systems on DUS questions, with Claude Sonnet 4 fastest (2.53 s) and Gemini-2.5 Pro slowest (23.08 s)
description: Response times differ substantially across LLM-based systems on DUS questions, with Claude Sonnet 4 fastest (2.53 s) and Gemini-2.5 Pro slowest (23.08 s)
id: dus-llm-response-time-differences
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
    kind: associational
    rigour: 2
  - id: şahin-nisa-özge-2026-2
    resource: "https://doi.org/10.1186/s12903-026-09323-1"
    title: "Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1"
    author: Şahin Nisa Özge, Kuştarcı Alper
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Response times differ substantially across LLM-based systems on DUS questions, with Claude Sonnet 4 fastest (2.53 s) and Gemini-2.5 Pro slowest (23.08 s)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Between-model response-time differences on the endodontics subset were statistically significant. [→ Şahin Nisa Özge 2026](#sahin-nisa-ozge-2026)
`q2 i?` Claude Sonnet 4 was the fastest model and Gemini-2.5 Pro the slowest. [→ Şahin Nisa Özge 2026 (2)](#sahin-nisa-ozge-2026-2)

## Evidence

### Şahin Nisa Özge 2026

Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1

`q2 · i?` · `associational · r2`

Observational timing analysis on the same endodontics question set answered by each model, timed manually through native interfaces; the Kruskal-Wallis test yielded "epsilon-squared = 0.637", which the authors call user-facing observational estimates rather than technical latency benchmarks.

> "Response times were compared using 127 measurements per model (total N = 1,016), revealing significant between-model differences (Kruskal-Wallis H(7) = 649.243; p < 0.001; epsilon-squared = 0.637)."

### Şahin Nisa Özge 2026 (2)

Şahin Nisa Özge, Kuştarcı Alper. (2026). Benchmarking large language models on Turkish dental specialty examination questions: effects of model, discipline, and question format. BMC Oral Health. https://doi.org/10.1186/s12903-026-09323-1

`q2 · i?` · `associational · r2`

Same endodontics-subset timing measurements; descriptive timings of the speed ranking put "Claude Sonnet 4 was the fastest model (2.53 s)" and Gemini-2.5 Pro slowest, with no standardized effect size printed for this pairwise contrast.

> "Claude Sonnet 4 was the fastest model (2.53 s), followed by Copilot (2.82 s), whereas Gemini-2.5 Pro was the slowest (23.08 s)."

## Discussion


## Related Claims
- [Chatbots differ significantly in response time and word count, with Gemini 1.5 fastest and DeepSeek slowest and least accurate](chatbot-response-time-length-differences.md) — related
- [All four LLMs completed the 240-question assessment in under 3 minutes, far faster than the human time allocation](llms-complete-frcs-urol-under-three-minutes.md) — related
