---
type: claim
title: Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets
description: Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets
id: lkt-search-outperforms-dkt-sakt-ikt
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

# Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` An LKT-LASSO model with lambda set to retain approximately 100 features achieved higher cross-validated AUC than DKT, SAKT, and IKT on the cloze, MATHia, and ASSISTments 2012-2013 datasets. [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023](#philip-i-pavlik-jr-and-luke-g-eglington-2023)
`q2 i?` On the MATHia dataset, LKT-LASSO100 reached AUC 0.8294(0.0057), above DKT 0.8252(0.0044), LKT-LASSO25, Stepwise LKT, SAKT 0.8058(0.0048), and IKT 0.7926(0.0137). [→ Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)](#philip-i-pavlik-jr-and-luke-g-eglington-2023-2)

## Evidence

### Philip I. Pavlik Jr. and Luke G. Eglington 2023

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Student-stratified 5-fold crossvalidated comparison across three datasets (cloze, MATHia, ASSISTments 2012-2013). The article reports that the LKT-LASSO model retaining approximately 100 features 'outperformed DKT, SAKT, and IKT on all datasets'.

> "An LKT-LASSO model with lambda set to the value that would retain approximately 100 features outperformed DKT, SAKT, and IKT on all datasets."

### Philip I. Pavlik Jr. and Luke G. Eglington 2023 (2)

Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

`q2 · i?` · `design · r2`

Average 5-fold cross-validated results for the MATHia dataset (Table 14), sorted by AUC: 'LKT-LASSO100  0.8294(0.0057)' leads, with 'DKT 0.8252(0.0044)' second and IKT lowest at 0.7926(0.0137).

> "LKT-LASSO100  0.8294(0.0057) 0.3814(0.0019) DKT 0.8252(0.0044) 0.3845(0.0023) LKT-LASSO25  0.8166(0.0070) 0.3882(0.0019) Stepwise LKT 0.8122(0.0060) 0.3896 (0.0021) SAKT 0.8058(0.0048) 0.3955(0.0025) IKT 0.7926(0.0137) 0.3988(0.0084)"

## Discussion


## Related Claims
- [LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT on two of three datasets, and fit benefits diminish as retained features increase](lkt-lasso25-feature-plateau.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — reports the opposite
- [Adding k-means-compressed problem-difficulty-level intercepts raised the ASSISTments stepwise model's cross-validated AUC by about .06](difficulty-level-compression-assistments-auc-gain.md) — related
- [IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012](ikt-outperforms-kt-models-auc-rmse.md) — related
