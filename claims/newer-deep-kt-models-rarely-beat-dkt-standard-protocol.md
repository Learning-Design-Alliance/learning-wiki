---
type: claim
title: Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy
description: A benchmark of ten deep knowledge-tracing models on seven datasets with shared preprocessing and five-fold cross-validation found that most models proposed after deep knowledge tracing (DKT) did not outperform it, that only AKT led on almost every dataset, and that evaluating expanded knowledge-component sequences one by one leaks answers and inflates AUC.
id: newer-deep-kt-models-rarely-beat-dkt-standard-protocol
status: review
generated:
  by: "process:article-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2022
source_checked: 2026-12-05
recheck_by: 2025
sources:
  - id: liu-et-al-2022
    resource: "https://doi.org/10.52202/068431-1347"
    title: "Liu, Z., Liu, Q., Chen, J., Huang, S., Tang, J., & Luo, W. (2022). pyKT: A Python library to benchmark deep learning based knowledge tracing models. In *Advances in Neural Information Processing Systems 35* (Datasets and Benchmarks Track), 18542–18555. [doi:10.52202/068431-1347](https://doi.org/10.52202/068431-1347)"
    author: "Liu, Z., Liu, Q., Chen, J., Huang, S., Tang, J., & Luo, W."
    q: 2
    i: "?"
    n: 7 datasets, 10 models
    kind: design
    rigour: 2
---

# Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2` · n=7 datasets, 10 models
> **Currency** · newest study 2022 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

Knowledge tracing predicts whether a learner will answer the next question correctly from their history, and adaptive systems use it to decide what a learner has mastered. This claim concerns how far published accuracy gains for deep learning knowledge-tracing models hold up when every model is run on the same data splits and preprocessing; it does not test any model's effect on learning.

## Subclaims
`q2 i?` With shared preprocessing, five-fold cross-validation and Bayesian hyper-parameter search, the majority of recently proposed models did not beat the original deep knowledge tracing model (DKT); AKT outperformed almost all other models on all seven datasets, by 3.06%, 1.50%, 1.62% and 1.60% AUC over the second-best model on AS2009, AL2005, BD2006 and NIPS34, and by only 0.30% and 1.08% on Statics2011 and POJ. [→ Liu et al. 2022](#liu-et-al-2022)

`q2 i?` Predicting a question's expanded knowledge-component (KC) sequence one KC at a time lets the model see the answer to the same question, and inflated AUC by a mean of 8.38% on ASSISTments 2009 and 13.09% on Algebra 2005, the datasets where questions carry more KCs (1.1970 and 1.3634 per question); the authors recommend against this evaluation and say it may explain why they could not reproduce several published results. [→ Liu et al. 2022](#liu-et-al-2022)

`q2 i?` The original implementation of one model (ATKT) used the future ground truth to predict the current question, and its published results could not be reproduced once this was fixed. [→ Liu et al. 2022](#liu-et-al-2022)

`q2 i?` Prediction on programming exercises was much harder than on mathematics: models reached AUCs around 0.8 on the mathematics datasets but around 0.6 on the POJ programming dataset. [→ Liu et al. 2022](#liu-et-al-2022)

## Evidence

### Liu et al. 2022

Liu, Z., Liu, Q., Chen, J., Huang, S., Tang, J., & Luo, W. (2022). pyKT: A Python library to benchmark deep learning based knowledge tracing models. In *Advances in Neural Information Processing Systems 35* (Datasets and Benchmarks Track), 18542–18555. [doi:10.52202/068431-1347](https://doi.org/10.52202/068431-1347)

`q2 · benchmark comparison of prediction models on existing datasets` · `i? · differences reported in AUC, not as a standardised effect size` · `n=7 datasets, 10 models` · `design · r2`

The authors built an open-source library (pyKT) with standard preprocessing for seven public datasets (ASSISTments 2009 and 2015, Algebra 2005 and Bridge to Algebra 2006 from the KDD Cup 2010, NIPS 2020 Education Challenge task 3 and 4, Statics 2011 and the POJ programming dataset) and implementations of ten deep learning knowledge-tracing models chosen from those most often compared in AI and machine-learning venues from 2015 to 2021 (DKT, DKT+, DKT-F, KQN, DKVMN, ATKT, GKT, SAKT, SAINT, AKT). Every model was tuned and tested with five-fold cross-validation and AUC compared with paired t-tests at the 0.01 level. Self-attention models (SAKT, SAINT) did worse than the recurrent ones in most cases, which the authors attribute to distant past interactions mattering little for predicting the next answer. They note that all the datasets and models assume binary correct/incorrect responses and that none of the baselines uses side information such as time spent. The numbers above were checked against both the proceedings version and the arXiv version (v5), which reports re-run results differing from the original by less than 0.005 AUC.

## Discussion

The benchmark compares models from the deep learning family only; it does not include logistic regression or Bayesian knowledge tracing baselines. For an adaptive course the practical reading is that a reported accuracy gain for a newer knowledge-tracing model should be checked against DKT under the same protocol, and that a KC-level evaluation done question by question overstates accuracy.

## Related Claims

- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — the general claim this finding bears on, with the studies behind it
- [The survey states that deep learning knowledge tracing models exhibit superior performance to Bayesian and logistic models but have significant room for improvement in interpretability.](deep-learning-knowledge-tracing-outperforms-but-lacks-interpretability.md) — qualifies it
- [Simple IRT-based models do as well or significantly better than DKT across all three evaluated datasets on online response prediction](irt-models-match-or-beat-dkt-online-prediction.md) — related
- [Context-aware question and response representations improve AKT's prediction over raw embeddings](akt-context-aware-representations-improve-prediction.md) — related
- [AKT's monotonic attention mechanism outperforms positional-encoding attention variants by about 1% to 6% AUC](akt-monotonic-attention-beats-positional-encoding.md) — related
- [AKT outperforms existing knowledge tracing methods on benchmark datasets in predicting future learner responses](akt-outperforms-kt-baselines-auc-benchmarks.md) — possibly the same claim (merge candidate)
- [DKT-based environments converge faster in training, but DKT struggles to estimate higher knowledge levels, unlike the more comprehensive AKT assessments](dkt-faster-convergence-but-poor-high-level-estimates.md) — related
- [Concatenating SANN code vectors with DKT inputs improves next-attempt prediction by about 10% AUC over original DKT](sann-code-vectors-improve-knowledge-tracing.md) — related
- [AKT-MLd achieves the best overall performance across benchmarks, with gains most pronounced on high-KC datasets](akt-mld-best-overall-benchmarks.md) — related
- [SBRKT achieves the highest AUC on several knowledge tracing benchmarks and ranks second on the others, despite sparse discrete representations](sbrkt-auc-vs-baselines.md) — related
- [Instantiating TASA with DKT as the knowledge tracing model yields the highest average learning gain among five KT variants](dkt-best-kt-backbone-for-tasa.md) — related
- [Fine-tuned LLaMA NTKT models outperform deep learning KT baselines on the Eedi dataset, exceeding 10 percentage points in AUC over the best baseline](ntkt-outperforms-kt-baselines-edi.md) — related
- [Asymmetric DKT prediction improvement indicates prerequisite direction between knowledge concepts](dkt-asymmetric-prediction-pr-direction.md) — related
- [DKVMN reaches higher prediction accuracy than DKT with substantially fewer parameters, especially at low state dimensions](dkvmn-better-accuracy-fewer-parameters.md) — reports the opposite
- [DKVMN consistently outperforms BKT, DKT and a MANN baseline in knowledge-tracing prediction AUC across four datasets](dkvmn-outperforms-dkt-mann-bkt-auc.md) — related
- [HawkesKT outperforms state-of-the-art knowledge tracing baselines on three benchmark datasets in AUC](hawkeskt-outperforms-kt-baselines.md) — related
- [HawkesKT trains faster with fewer parameters than state-of-the-art baselines, making it applicable to large-scale educational settings](hawkeskt-training-efficiency-advantage.md) — related
- [Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy](iekt-best-auc-xes3g5m-benchmark.md) — related
- [Temporal features like timestamps improve knowledge tracing: DKT-F outperforms DKT on XES3G5M](timestamps-improve-kt-dktf-vs-dkt.md) — related
- [A Knowledge Tracing model using partial credit input (KTPC) outperforms the original Knowledge Tracing model (OKT) reliably on real data](ktpc-outperforms-okt.md) — related
- [DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)](dkt-25-percent-auc-gain-assistments.md) — related
- [LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68](dkt-lstm-auc-0-85-khan-math.md) — related
- [KC-supervised fine-tuned BERT initialization yields small test-AUC gains over matched baselines on ASSISTments 2009 and 2012, with unchanged or lower accuracy](kc-supervised-bert-small-auc-gains.md) — related
- [PSI-KT achieves robustly higher within-learner prediction accuracy than baselines on three online-learning datasets, except in the largest cohorts](psi-kt-superior-within-learner-prediction.md) — related
- [Unsupervised clustering diagnostics alone do not select the knowledge-component partition that optimizes downstream knowledge tracing.](clustering-diagnostics-insufficient-for-kc-selection.md) — related
- [Initializing Deep Knowledge Tracing with pretrained semantic representations does not consistently improve performance over standard sparse baselines.](dkt-semantic-initialization-no-benefit.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — related
- [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets](bktransformer-rivals-deep-kt-auc.md) — related
- [A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets](ktst-state-of-the-art-auc-pykt-benchmark.md) — related
- [A deep learning model using a student's whole response history predicted hint-taking 12 to 15 AUC percentage points better than one using only the last four actions](memory-augmented-model-improves-hint-prediction.md) — related
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](sakt-underperforms-dkt-all-datasets.md) — related
- [IKT-3 has better average AUC and RMSE than well-known knowledge tracing models, including deep learning ones, across three public datasets, though AKT-R beats it on ASSISTments 2012](ikt-outperforms-kt-models-auc-rmse.md) — related
