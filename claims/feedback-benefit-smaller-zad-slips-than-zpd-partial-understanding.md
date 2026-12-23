---
type: claim
title: At low prior correctness, feedback benefits are smaller for wrong answers suggesting slips (ZAD) than for answers suggesting partial understanding (within the ZPD)
description: At low prior correctness, feedback benefits are smaller for wrong answers suggesting slips (ZAD) than for answers suggesting partial understanding (within the ZPD)
id: feedback-benefit-smaller-zad-slips-than-zpd-partial-understanding
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: worden-2026
    resource: "https://arxiv.org/abs/2612.21169"
    title: "Worden, E., Zhang, J., Sonkar, S., Pei, Y., Miller, S., Lim, W.-C. I., Lee, M., Sales, A., & Heffernan, N. (2026). Is it “the student” or “the misconception”? Scaling feedback with large language models and examining when it helps. Preprint submitted to Elsevier. https://arxiv.org/abs/2612.21169"
    author: "Worden, E., Zhang, J., Sonkar, S., Pei, Y., Miller, S., Lim, W.-C. I., Lee, M., Sales, A., & Heffernan, N."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# At low prior correctness, feedback benefits are smaller for wrong answers suggesting slips (ZAD) than for answers suggesting partial understanding (within the ZPD)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Within-ZAD responses showed a significantly smaller feedback benefit at zero prior correctness than within-ZPD responses, partially supporting the close–medium–far hypothesis. [→ Worden 2026](#worden-2026)

## Evidence

### Worden 2026

Worden, E., Zhang, J., Sonkar, S., Pei, Y., Miller, S., Lim, W.-C. I., Lee, M., Sales, A., & Heffernan, N. (2026). Is it “the student” or “the misconception”? Scaling feedback with large language models and examining when it helps. Preprint submitted to Elsevier. https://arxiv.org/abs/2612.21169

`q3 · i?` · `causal · r2`

Study 3 post hoc extended logistic model on Study 1 data tested treatment effects across ZPD-informed error categories. The beyond-ZPD ratio was 0.91 (p=.080), significant only at α = 0.1, so not statistically significant.

> "At zero prior correctness, the treatment odds ratio for within-ZAD responses was 0.81 times that for within-ZPD responses (95% CI [0.69, 0.94],𝑝 =.007), indicating a significantly smaller feedback benefit for students whose answer demonstrates a slip."

## Discussion


## Related Claims
- [The category of a wrong answer predicts subsequent unassisted performance beyond recent correctness history](wrong-answer-category-predicts-subsequent-performance.md) — related
- [An LLM classifier can categorize wrong answers into ZPD-informed error categories with educator-level agreement (κ = .633)](llm-classifier-zpd-error-categories-kappa-633.md) — related
- [Retrieval Failure Reduces Benefit](retrieval-failure-reduces-benefit.md) — related
- [Feedback Enhances Retrieval Practice](feedback-enhances-retrieval-practice.md) — related
