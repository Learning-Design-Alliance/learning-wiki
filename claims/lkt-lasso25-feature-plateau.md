---
type: claim
title: LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT on two of three datasets, and fit benefits diminish as retained features increase
description: LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT on two of three datasets, and fit benefits diminish as retained features increase
id: lkt-lasso25-feature-plateau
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

# LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT on two of three datasets, and fit benefits diminish as retained features increase

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT in two of the three datasets. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023](#philip-i-pavlik-jr-and-luke-g-eglington-2023)
`q2 i?` Across all datasets, diminishing fit benefits appear as the number of retained LKT-LASSO features increases, with clear inflection points in the AUC curves. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)](#philip-i-pavlik-jr-and-luke-g-eglington-2023-2)

## Evidence

### Philip I. Pavlik Jr. and Luke G. Eglington 2023

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Crossvalidated comparison across the three datasets; the article reports that 'In two of the three datasets, the LKT-LASSO models with approximately 25 features outperformed those models', where those models are DKT, SAKT, and IKT.

> "In two of the three datasets, the LKT-LASSO models with approximately 25 features outperformed those models."

### Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Numerical LASSO results across 100 lambda values, plotted as test AUC versus retained features in Figure 8 for each dataset; the text states there are 'diminishing fit benefits as the number of features increases' with 'clear inflection points'.

> "For all datasets, there are diminishing fit benefits as the number of features increases (from a smaller lambda). All curves have clear inflection points, which are used to provide example LKT-LASSO models."

## Discussion


## Related Claims
- [Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets](lkt-search-outperforms-dkt-sakt-ikt.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — a broader claim this one bears on
