---
type: claim
title: "Large language models scoring ten NAEP maths items showed no meaningful demographic bias relative to human scores"
description: "Large language models scoring ten NAEP maths items showed no meaningful demographic bias relative to human scores"
id: no-meaningful-demographic-bias-naep-scoring-models
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: morris-2025
    resource: "https://doi.org/10.1007/s40593-024-00418-w"
    title: "Morris, W., Holmes, L., Choi, J. S., & Crossley, S. (2025). Automated Scoring of Constructed Response Items in Math Assessment Using Large Language Models. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00418-w"
    author: "Morris, W., Holmes, L., Choi, J. S., & Crossley, S."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Large language models scoring ten NAEP maths items showed no meaningful demographic bias relative to human scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Pairwise standardized mean differences between demographic groups showed no evidence of bias, and in a linear mixed-effects model demographic variables explained almost none of the prediction error (marginal R² = 0.0003); the one significant effect was a score 0.02 points lower for American Indian/Alaska Native students than for White students. [→ Morris 2025](#morris-2025)

## Evidence

### Morris 2025

Morris, W., Holmes, L., Choi, J. S., & Crossley, S. (2025). Automated Scoring of Constructed Response Items in Math Assessment Using Large Language Models. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00418-w

`q2 · i?` · `design · r2`

The article reports a post-hoc bias analysis using pairwise SMDs and a linear mixed-effects regression on prediction error. The article states that "No pairwise Standardized Mean Difference value was greater than 1.6e-8" and that the marginal R² was 0.0003, concluding no meaningful demographic bias. Error was measured against human scores, so any bias in the human scoring was not examined.

> "No pairwise Standardized Mean Difference value was greater than 1.6e-8, indicating no evidence of bias toward or against any specific demographic group contained in the training dataset."

## Discussion


## Related Claims
- [A baseline logistic-regression model predicting student pass/fail from virtual learning environment data had unequal true-positive rates across demographic subgroups](baseline-ml-models-biased-tpr-oulad.md) — reports the opposite
