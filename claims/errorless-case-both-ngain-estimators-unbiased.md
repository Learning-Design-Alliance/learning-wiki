---
type: claim
title: Without measurement errors, both learning-rate estimators (average ngain and ngain of the average learner) are unbiased, and any difference between them is random
description: Without measurement errors, both learning-rate estimators (average ngain and ngain of the average learner) are unbiased, and any difference between them is random
id: errorless-case-both-ngain-estimators-unbiased
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-20
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: jairo-navarrete-2024
    resource: "https://doi.org/10.48550/arXiv.2407.07730"
    title: "Jairo Navarrete, Valentina Giaconi, Gonzalo Contador, Mariano Vazquez. (2024). Another reason why normalized gain should continue to be used to analyze concept inventories (and estimate learning rates). arXiv. [doi:10.48550/arXiv.2407.07730](https://doi.org/10.48550/arXiv.2407.07730)"
    author: Jairo Navarrete, Valentina Giaconi, Gonzalo Contador, Mariano Vazquez
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# Without measurement errors, both learning-rate estimators (average ngain and ngain of the average learner) are unbiased, and any difference between them is random

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Under the LR-Model with errorless pretest and posttest scores, both ng and cng are unbiased estimators of the mean learning rate, so their difference reflects randomness only. [→ Jairo Navarrete 2024](#jairo-navarrete-2024)

## Evidence

### Jairo Navarrete 2024

Jairo Navarrete, Valentina Giaconi, Gonzalo Contador, Mariano Vazquez. (2024). Another reason why normalized gain should continue to be used to analyze concept inventories (and estimate learning rates). arXiv. [doi:10.48550/arXiv.2407.07730](https://doi.org/10.48550/arXiv.2407.07730)

`q2 · i?` · `theoretical · r3`

Analytical derivations in Section III (central limit theorem, delta method, tower property) show F is unbiased and the average-learner estimator is asymptotically unbiased: "any difference between them is due only to randomness".

> "To summarize, when there are no measurement errors, both estimators ng and cng are unbiased. It is worth emphasizing, in this case, that any difference between them is due only to randomness."

## Discussion


## Related Claims
- [Measurement errors in pretest and posttest scores induce a spurious negative pretest-ngain correlation even when prior knowledge and learning rate are independent](measurement-errors-induce-spurious-pretest-ngain-correlation.md) — related
- [ANCOVA provides an essentially unbiased estimate of treatment effect for shift effects, and a mean-baseline-patient estimate for ratio effects](ancova-treatment-effect-estimate-unbiased.md) — related
