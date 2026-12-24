---
type: claim
title: Raising the answer-confidence threshold in validation reduces the number of retained MCQs but substantially improves their quality as measured by Phi-2-Gemini answer agreement
description: Raising the answer-confidence threshold in validation reduces the number of retained MCQs but substantially improves their quality as measured by Phi-2-Gemini answer agreement
id: gtv-confidence-threshold-quality-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: yumou-wei-2026
    resource: "https://doi.org/10.1145/3785022.3785100"
    title: "Yumou Wei, John Stamper, and Paulo F. Carvalho. (2026). Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM. https://doi.org/10.1145/3785022.3785100"
    author: Yumou Wei, John Stamper, and Paulo F. Carvalho
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Raising the answer-confidence threshold in validation reduces the number of retained MCQs but substantially improves their quality as measured by Phi-2-Gemini answer agreement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the ablation study, increasing the answer-confidence threshold from baseline to 95% halved retained MCQs (6,043 to about 2,856) while raising mean Cohen's kappa between Phi-2 and Gemini from 0.67 to 0.91. [→ Yumou Wei 2026](#yumou-wei-2026)

## Evidence

### Yumou Wei 2026

Yumou Wei, John Stamper, and Paulo F. Carvalho. (2026). Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM. https://doi.org/10.1145/3785022.3785100

`q2 · i?` · `design · r2`

Ablation study (Figure 5) repeated ten times with different random seeds over all 41 learning objectives, using Gemini as surrogate judge: retained MCQs fell from 6,043 at baseline to about 2,856 at the 95% threshold as answer agreement rose from kappa 0.67 to 0.91.

> "The average Cohen's kappa between Phi-2 and Gemini improved from 0.67 at the baseline to 0.91 at the 95% threshold, indicating a substantial increase in agreement on the correct answers."

## Discussion


## Related Claims
- [Raising the answer-confidence threshold reduces the number of retained MCQs but substantially improves their quality](answer-confidence-threshold-trades-quantity-for-quality.md) — possibly the same claim (merge candidate)
