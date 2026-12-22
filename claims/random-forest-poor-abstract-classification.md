---
type: claim
title: The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)
description: The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)
id: random-forest-poor-abstract-classification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: chernikova-et-al-2024
    resource: "https://doi.org/10.1016/j.chb.2024.108215"
    title: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215"
    author: "Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer"
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Despite being more complex than logistic regression and SVM, the random forest model showed the weakest test performance of the four trained algorithms. [→ Chernikova et al. 2024](#chernikova-et-al-2024)

## Evidence

### Chernikova et al. 2024

Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215

`q2 · i?` · `design · r2`

Numerical testing result on the 10% test dataset. The article reports the random forest (4500 classification trees, eligible class weighted 13 times more) achieved "poor performance (F score = 0.21)" with recall 0.60 and precision 0.13.

> "For the rest 10% of data (test dataset) the recall of the model on the test dataset was 0.60 (15 out of 25 relevant studies), while the precision was 0.13. This model, even though it was more complex than the logistic regression and SVM models, exhibited poor performance (F score = 0.21)."

## Discussion


## Related Claims
- [A feedforward neural network achieved the best test-set performance for abstract eligibility classification, with recall of 0.8 and precision of 0.72](fnn-best-abstract-classification-performance.md) — related
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](ml-screening-reduces-workload-follow-up.md) — related
- [Random Forest is the best-performing classification model for predicting postgraduate public health students' CGPA category, with 71.43% accuracy and AUC 0.87](random-forest-best-classifier-ap.md) — reports the opposite
- [Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)](dt-competitive-with-black-box-classifiers.md) — related
- [A support vector machine classifier outperformed decision tree and random forest models in predicting cognitive engagement levels of online discussion posts](svm-outperforms-dt-rf-cognitive-engagement-prediction.md) — related
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — reports the opposite
- [Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting](rlr-test-performance-abstract-screening.md) — related
- [The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression](svm-highest-recall-test-set.md) — related
