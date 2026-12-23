---
type: claim
title: "The LR+SBERT model achieved the highest specificity and estimated time savings at 95% sensitivity among the tested learning algorithms"
description: "The LR+SBERT model achieved the highest specificity and estimated time savings at 95% sensitivity among the tested learning algorithms"
id: lr-sbert-highest-specificity-screening
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-21
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: campos-2024
    resource: "https://doi.org/10.1007/s10648-024-09862-5"
    title: "Campos, D. G., Fütterer, T., Gfrörer, T., Lavelle-Hill, R., Murayama, K., König, L., Hecht, M., Zitzmann, S., & Scherer, R. (2024). Screening Smarter, Not Harder: A Comparative Analysis of Machine Learning Screening Algorithms and Heuristic Stopping Criteria for Systematic Reviews in Educational Research. Educational Psychology Review. https://doi.org/10.1007/s10648-024-09862-5"
    author: "Campos, D. G., Fütterer, T., Gfrörer, T., Lavelle-Hill, R., Murayama, K., König, L., Hecht, M., Zitzmann, S., & Scherer, R."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The LR+SBERT model achieved the highest specificity and estimated time savings at 95% sensitivity among the tested learning algorithms

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` LR+SBERT outperformed the other nine tested algorithms, allowing reviewers to locate 95% of relevant studies without screening 65% (SD = 18%) of irrelevant abstracts, saving 1.80 days on average. [→ Campos 2024](#campos-2024)

## Evidence

### Campos 2024

Campos, D. G., Fütterer, T., Gfrörer, T., Lavelle-Hill, R., Murayama, K., König, L., Hecht, M., Zitzmann, S., & Scherer, R. (2024). Screening Smarter, Not Harder: A Comparative Analysis of Machine Learning Screening Algorithms and Heuristic Stopping Criteria for Systematic Reviews in Educational Research. Educational Psychology Review. https://doi.org/10.1007/s10648-024-09862-5

`q2 · i?` · `causal · r2`

Simulation comparison of ten learning algorithms across 27 abstract collections at 95% sensitivity. LR+SBERT reached "the highest specificity and estimated time savings", with mean ETS of 1.80 days (SD = 1.94); the lowest was SVM+Doc2Vec at 53% specificity.

> "The model with the highest specificity and estimated time savings was the LR+SBERT model. Using this model, a reviewer could, on average, locate 95% of all relevant studies in an abstract collection without having to screen 65% (SD = 18%) of the irrelevant abstracts."

## Discussion


## Related Claims
- [Sensitivity under mixed stopping criteria correlated positively with collection length in some strategy groups but not others](mixed-stopping-sensitivity-correlates-with-collection-length.md) — related
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](ml-screening-reduces-workload-follow-up.md) — related
- [In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened](asreview-simulation-wss95-average-83-percent.md) — related
