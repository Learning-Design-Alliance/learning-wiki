---
type: claim
title: "GPT-5 achieves significantly higher item correctness than GPT-4 on the TUG-K, with a mean item improvement from 43% to 84%."
description: "GPT-5 achieves significantly higher item correctness than GPT-4 on the TUG-K, with a mean item improvement from 43% to 84%."
id: gpt5-outperforms-gpt4-tugk-item-correctness
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: antoinette-stone-2026
    resource: "https://arxiv.org/abs/2611.13404"
    title: "Antoinette Stone, Ruoning Zhang, Brian Utter (2026). AI is ready, but are the students? From answer-making to sensemaking. Physics Education Research Conference, University of California, Merced. https://arxiv.org/abs/2611.13404"
    author: Antoinette Stone, Ruoning Zhang, Brian Utter
    q: 2
    i: 3
    kind: design
    rigour: 2
---

# GPT-5 achieves significantly higher item correctness than GPT-4 on the TUG-K, with a mean item improvement from 43% to 84%.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i3` GPT-5 scored significantly higher than GPT-4 on TUG-K item correctness (paired-samples t-test, t(25) = 5.64, p < .001, Cohen's d = 1.11). [→ Antoinette Stone 2026](#antoinette-stone-2026)

## Evidence

### Antoinette Stone 2026

Antoinette Stone, Ruoning Zhang, Brian Utter (2026). AI is ready, but are the students? From answer-making to sensemaking. Physics Education Research Conference, University of California, Merced. https://arxiv.org/abs/2611.13404

`q2 · i3` · `design · r2`

Model-evaluation study presenting each of the 26 TUG-K questions to GPT-5 60 independent times with memory disabled. The paired-samples t-test "showed GPT-5 performance significantly higher than GPT-4" with d = 1.11; mean item correctness improved from 43% (SD=39) to 84%. The GPT-4 figures come from an earlier published study that the authors replicated.

> "A paired-samples t-test comparing item correctness between models showed GPT-5 performance significantly higher than GPT-4, 𝑡(25) = 5.64, a corresponding p value < .001, and Cohen’s d = 1.11"

## Discussion


## Related Claims
- [GPT-4V outperformed GPT-3.5 Turbo and GPT-4 on multiple-choice medical exam questions with images](gpt4v-outperforms-earlier-llms-image-questions.md) — a broader claim this one bears on
- [ChatGPT's TUG-K score distribution is much narrower than students' (interquartile range 2 vs 10)](chatgpt-tug-k-narrow-score-distribution.md) — related
