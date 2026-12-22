---
type: claim
title: "The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression"
description: "The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression"
id: svm-highest-recall-test-set
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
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

# The support vector machine classifier achieved the highest recall (84%) on the test set, improving on regularized logistic regression

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The linear SVM correctly classified 21 of 25 relevant test examples (recall 84%, precision 20%, F score 0.32), an improvement over regularized logistic regression. [→ Chernikova et al. 2024](#chernikova-et-al-2024)

## Evidence

### Chernikova et al. 2024

Olga Chernikova, Matthias Stadler, Ivan Melev, & Frank Fischer. (2024). Using machine learning for continuous updating of meta-analysis in educational context. Computers in Human Behavior. https://doi.org/10.1016/j.chb.2024.108215

`q2 · i?` · `design · r2`

Numerical testing result on the 10% test dataset of the labeled meta-analysis corpus. The article reports the SVM "correctly classified 21 of the 25 relevant examples, representing a recall of 84%" with precision 20% and F score 0.32, better than logistic regression (recall 0.71, precision 0.17).

> "For the rest 10% of data (test dataset) the SVM classifier correctly classified 21 of the 25 relevant examples, representing a recall of 84%. At the same time, its precision was 20%. This result is an improvement compared to the logistic regression model, which had a slightly worse overall recall and precision."

## Discussion


## Related Claims
- [Applying trained ML algorithms to a follow-up meta-analysis reduced manual screening from 2373 to 711 abstracts and saved approximately two-thirds of screening time](ml-screening-reduces-workload-follow-up.md) — related
- [Regularized logistic regression achieved recall of 0.71 and precision of 0.17 on the test set, with LASSO regularization and class weighting](rlr-test-performance-abstract-screening.md) — related
- [The random forest classifier exhibited poor performance for abstract classification (recall 0.60, precision 0.13, F score 0.21)](random-forest-poor-abstract-classification.md) — related
- [Decision trees achieve accuracy competitive with LR, RF and SVM, which scored slightly higher in three of four courses but are less interpretable (RF and SVM black-box, LR partially explainable)](dt-competitive-with-black-box-classifiers.md) — related
- [A support vector machine classifier outperformed decision tree and random forest models in predicting cognitive engagement levels of online discussion posts](svm-outperforms-dt-rf-cognitive-engagement-prediction.md) — related
- [In Count Vector experiments, Multinomial Naïve Bayes outperformed the other classifiers, reaching 86.47% with combined unigrams and bigrams.](mnb-best-with-count-vectors-86-47.md) — related
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — a broader claim this one bears on
- [Machine learning models classify the three learning stages from EEG features with over 80% test accuracy, SVM highest at 82.6%](eeg-stage-classification-over-80.md) — related
- [Rayyan's SVM-based prediction classifier achieves AUC = 0.87 and WSS@95 = 0.49 across 15 systematic review topics, saving about half the screening workload at 95% recall](rayyan-svm-classifier-auc-wss95.md) — related
