---
type: claim
title: Misclassified assessments cluster near placement cut scores
description: Misclassified assessments cluster near placement cut scores
id: misclassifications-cluster-near-cut-scores
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2021
source_checked: 2026-12-06
recheck_by: 2024
sources:
  - id: matayoshi-2021
    resource: "https://doi.org/10.1007/s40593-021-00240-8"
    title: "Matayoshi, J., Cosyn, E., & Uzun, H. (2021). Are We There Yet? Evaluating the Effectiveness of a Recurrent Neural Network-Based Stopping Algorithm for an Adaptive Assessment. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-021-00240-8"
    author: "Matayoshi, J., Cosyn, E., & Uzun, H."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Misclassified assessments cluster near placement cut scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2021 · checked against its sources 2026-12-06 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Of 285 misclassified assessments (GRU, α = 0.99), about 52% are within two items of a cut score and about 78% within five items. [→ Matayoshi 2021](#matayoshi-2021)

## Evidence

### Matayoshi 2021

Matayoshi, J., Cosyn, E., & Uzun, H. (2021). Are We There Yet? Evaluating the Effectiveness of a Recurrent Neural Network-Based Stopping Algorithm for an Adaptive Assessment. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-021-00240-8

`q2 · i?` · `design · r2`

Histogram analysis (Fig. 9) of the difference between item scores and nearest cut scores for the 285 assessments misclassified by the GRU model at α = 0.99. The article notes that when an item score is within a handful of items of a cut score, it is unclear which placement is truly appropriate.

> "149 of these misclassified assessments (about 52%) are within two items of a cut score, and 222 assessments (about 78%) are within five items of a cut score"

## Discussion

## Related Claims

- [DC estimates tend to be lowest when the cut score is set at the peak of the score distribution, where inconsistent decisions are most likely](dc-lowest-at-score-distribution-peak.md) — the general claim this finding bears on, with the studies behind it
- [Feeding ALEKS assessment state to an RNN classifier yields a large boost in placement accuracy over the assessment alone at early stopping points](rnn-boost-over-aleks-alone-early-stopping.md) — related
- [Cut scores for transfer-level mathematics placement vary considerably across California community colleges, sending mixed signals about college readiness](cut-score-variation-mixed-readiness-signals.md) — related
- [Passing the college algebra placement test near the cut-off and enrolling in dual enrollment college algebra was associated with a 16 percent higher likelihood of going to college](dual-enrollment-college-algebra-16-percent-college-enrollment.md) — related
- [Dual enrollment college algebra near the cut-off was associated with a 23 percent higher likelihood of earning a college degree](dual-enrollment-college-algebra-23-percent-degree-attainment.md) — related
- [Regression-discontinuity studies of developmental education apply only near the placement cut score and aggregate across institutions, risking false negatives about effective local practices](rd-studies-cut-score-aggregation-false-negatives.md) — related
