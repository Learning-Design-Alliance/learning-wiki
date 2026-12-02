---
type: claim
title: Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time
description: Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time
id: ml-screening-reduces-workload-follow-up
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: chernikova-et-al-2024
    resource: "https://doi.org/10.1016/j.chb.2024.108215"
    title: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215"
    author: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer"
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: chernikova-et-al-2024-2
    resource: "https://doi.org/10.1016/j.chb.2024.108215"
    title: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215"
    author: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer"
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Using SVM and regularized logistic regression to pre-classify 2373 abstracts published between 2018 and 2020 reduced the studies requiring manual screening to 711, with 458 abstracts subjected to full-text review. [→ Chernikova et al. 2024](#chernikova-et-al-2024)
`q2 i?` An adequacy check of 165 abstracts labeled non-eligible by both algorithms found none that should have entered full-text review, supporting the algorithm decisions. [→ Chernikova et al. 2024 (2)](#chernikova-et-al-2024-2)

## Evidence

### Chernikova et al. 2024

Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215

`q2 · i?` · `design · r2`

Application of the trained SVM and RLR algorithms to the follow-up meta-analysis corpus of 2373 studies (2018–2020). The algorithms agreed on 2062 (87%) abstracts; 311 disagreements were human-reviewed, and "458 abstracts (19% from the initial abstracts) were subjected to full-text review".

> "In total, 458 abstracts (19% from the initial abstracts) were subjected to full-text review. The use of algorithms saved approximately two-thirds of the time required for human raters to perform the abstract screening (based on records from the initial meta-analysis)."

### Chernikova et al. 2024 (2)

Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215

`q2 · i?` · `design · r2`

Adequacy check on the follow-up meta-analysis screening: an experienced rater blind to algorithm decisions rated 165 randomly selected non-eligible abstracts, and "No abstracts from this set were included in the full-text review".

> "10% of randomly selected abstracts (N = 165) labeled as “not eligible” by both algorithms were rated by an experienced rater blind to the algorithm’s decisions. No abstracts from this set were included in the full-text review, which supported the algorithm decisions."

## Discussion


## Related Claims
- [The LR+SBERT model achieved the highest specificity and estimated time savings at 95% sensitivity among the tested learning algorithms](lr-sbert-highest-specificity-screening.md) — related
- [The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression](svm-highest-recall-test-set.md) — related
- [Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting](rlr-test-performance-abstract-screening.md) — related
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — related
- [Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall](rayyan-svm-classifier-auc-wss95.md) — related
- [In ASReview simulation studies on four labelled datasets, average work saved over sampling at 95% recall was 83% (range 67–92%), with 70–100% of relevant abstracts found in the first 10% screened](asreview-simulation-wss95-average-83-percent.md) — related
