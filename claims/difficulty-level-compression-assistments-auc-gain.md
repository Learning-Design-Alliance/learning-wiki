---
type: claim
title: "Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06"
description: "Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06"
id: difficulty-level-compression-assistments-auc-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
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

# Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Compressing problem_ids into difficulty levels and adding difficulty-level intercepts produced a relatively large AUC increase of .06, bringing the stepwise model near the levels of alternative methods. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023](#philip-i-pavlik-jr-and-luke-g-eglington-2023)
`q2 i?` The difficulty-augmented model crossvalidated on the held-out 95% of the ASSISTments data produced an AUC of 0.7590 (SD = 0.0006). [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)](#philip-i-pavlik-jr-and-luke-g-eglington-2023-2)

## Evidence

### Philip I. Pavlik Jr. and Luke G. Eglington 2023

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

ASSISTments 2012-2013 analysis: after a stepwise search on a 5% subset, problem_ids were grouped into difficulty levels inspired by IKT's approach and added as intercepts, causing 'a relatively large increase in AUC of .06'.

> "We found that this caused a relatively large increase in AUC of .06, with the resulting model comparing well with the alternatives, as we saw in Section 4.3."

### Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Crossvalidation of the difficulty-level-augmented stepwise model on the 95% held-out remainder of the ASSISTments data 'produced an AUC of 0.7590, SD = 0.0006'.

> "The 5-fold CV in this 95 produced an AUC of 0.7590, SD = 0.0006."

## Discussion


## Related Claims
- [A one-parameter IRT model outperforms global and per-pitch baselines on AUC, BCE and Brier score but not on threshold accuracy for held-out singing attempts](irt-outperforms-baselines-discrimination-not-accuracy.md) — related
- [Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets](lkt-search-outperforms-dkt-sakt-ikt.md) — related
- [Adding ability profile yields only a mild AUC improvement (smaller than 1.4%) over skill mastery alone](ability-profile-mild-auc-improvement.md) — related
- [Problem difficulty is the most influential feature for knowledge tracing prediction in an ablation of the IKT model, raising AUC by roughly 10% to 15% when added](problem-difficulty-most-influential-kt-feature.md) — related
