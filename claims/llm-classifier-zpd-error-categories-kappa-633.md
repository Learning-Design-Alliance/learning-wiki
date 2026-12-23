---
type: claim
title: An LLM classifier can categorize wrong answers into ZPD-informed error categories with educator-level agreement (κ = .633)
description: An LLM classifier can categorize wrong answers into ZPD-informed error categories with educator-level agreement (κ = .633)
id: llm-classifier-zpd-error-categories-kappa-633
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: worden-2026
    resource: "https://arxiv.org/abs/2612.21169"
    title: "Worden, E., Zhang, J., Sonkar, S., Pei, Y., Miller, S., Lim, W.-C. I., Lee, M., Sales, A., & Heffernan, N. (2026). Is it “the student” or “the misconception”? Scaling feedback with large language models and examining when it helps. Preprint submitted to Elsevier. https://arxiv.org/abs/2612.21169"
    author: "Worden, E., Zhang, J., Sonkar, S., Pei, Y., Miller, S., Lim, W.-C. I., Lee, M., Sales, A., & Heffernan, N."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# An LLM classifier can categorize wrong answers into ZPD-informed error categories with educator-level agreement (κ = .633)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A 14-shot Qwen classifier with self-consistency agreed with educator consensus labels at κ = .633, enabling scalable ZPD-informed error categorization. [→ Worden 2026](#worden-2026)

## Evidence

### Worden 2026

Worden, E., Zhang, J., Sonkar, S., Pei, Y., Miller, S., Lim, W.-C. I., Lee, M., Sales, A., & Heffernan, N. (2026). Is it “the student” or “the misconception”? Scaling feedback with large language models and examining when it helps. Preprint submitted to Elsevier. https://arxiv.org/abs/2612.21169

`q2 · i?` · `causal · r2`

Methodological analysis of LLM categorization of 3,379 CWAs: educators double-coded 200 CWAs reaching Cohen's κ=.60 before resolving disagreements, and the resulting classifier assigned 1,936 beyond ZPD, 991 within ZPD, and 452 within ZAD.

> "We developed a 14-shot prompt for Qwen-3.8-27B and incorporated self-consistency for better performance.Agreementbetweenthemodelandtheeducators’consensuslabelswas𝜅 =.633."

## Discussion


## Related Claims
- [At low prior correctness, feedback benefits are smaller for wrong answers suggesting slips (ZAD) than for answers suggesting partial understanding (within the ZPD)](feedback-benefit-smaller-zad-slips-than-zpd-partial-understanding.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — reports the opposite
- [The category of a wrong answer predicts subsequent unassisted performance beyond recent correctness history](wrong-answer-category-predicts-subsequent-performance.md) — related
- [The LLM judge agrees with human annotators at 87.7% (κ = 0.842) on consensus pairs, but severity-rating agreement is uneven and medium-tier boundaries are uncertain](judge-calibration-labels-strong-severity-uneven.md) — related
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [Adding regex-based rules to few-shot LLM labeling improves agreement with human annotation (0.818 to 0.852 overall)](regex-rules-improve-fewshot-llm-labeling-accuracy.md) — related
