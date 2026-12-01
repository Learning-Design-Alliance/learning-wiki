---
type: claim
title: BIC stepwise search simplified canonical AFM and BestLR starting models, and empty starts matched expert-chosen starts
description: BIC stepwise search simplified canonical AFM and BestLR starting models, and empty starts matched expert-chosen starts
id: stepwise-simplifies-canonical-lkt-models
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: philip-i-pavlik-jr-and-luke-g-eglington-2023
    resource: "https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    title: "Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    author: Philip I. Pavlik Jr. and Luke G. Eglington
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: philip-i-pavlik-jr-and-luke-g-eglington-2023-2
    resource: "https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    title: "Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html"
    author: Philip I. Pavlik Jr. and Luke G. Eglington
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# BIC stepwise search simplified canonical AFM and BestLR starting models, and empty starts matched expert-chosen starts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Stepwise search from AFM and BestLR starting points arrived at models fitting better or equivalently with fewer parameters, showing these canonical models are not local minima in the model space. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023](#philip-i-pavlik-jr-and-luke-g-eglington-2023)
`q2 i?` For the cloze data, all three start models produced final stepwise models with no fixed student parameters, unlike AFM and BestLR which relied on fixed student intercepts. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)](#philip-i-pavlik-jr-and-luke-g-eglington-2023-2)

## Evidence

### Philip I. Pavlik Jr. and Luke G. Eglington 2023

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Stepwise searches on the cloze, MATHia, and ASSISTments datasets using AFM, BestLR, and empty starts; the article concludes that 'prior models produced by humans (in this case, AFM and BestLR) do not produce better results in the model space' than an empty start.

> "It appears that prior models produced by humans (in this case, AFM and BestLR) do not produce better results in the model space than simply starting with an empty null hypothesis for the model."

### Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

In the cloze stepwise analysis, 'all three start models result in final models with no fixed student parameters', which the article says should transfer to new similar populations without modification.

> "Furthermore, all three start models result in final models with no fixed student parameters, so they should work for new similar populations without modifications, unlike AFM and BestLR, which relied on fixed student intercepts."

## Discussion


## Related Claims
- [In stepwise combined models, relative delayed start, early stop, and idle time each negatively correlate with final math scores beyond prior performance](stepwise-combined-predictive-models.md) — related
- [Relative delayed start is the strongest individual session-level predictor of final math scores, outperforming time on task, attendance, and gaming tendency](relative-delayed-start-strongest-predictor.md) — related
- [Relative delayed start generalizes across systems, predicting grade 7 state test scores in i-Ready data](relative-delayed-start-cross-system-generalizability.md) — related
