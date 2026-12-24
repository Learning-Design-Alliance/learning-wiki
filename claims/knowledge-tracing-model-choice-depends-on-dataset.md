---
type: claim
title: Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones
description: In a comparison on nine tutoring-system datasets, a logistic regression model with well-chosen features predicted best on four and deep knowledge tracing on five, depending mainly on how many learners attempted each item, how sequentially learners moved through the material and how long each learner's history was.
id: knowledge-tracing-model-choice-depends-on-dataset
status: review
generated:
  by: "process:article-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2020
source_checked: 2026-12-05
recheck_by: 2023
sources:
  - id: gervet-et-al-2020
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is deep learning the best approach to knowledge tracing? *Journal of Educational Data Mining, 12*(3), 31–54. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    n: 9 tutoring-system datasets
    kind: design
    rigour: 2
---

# Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2` · n=9 tutoring-system datasets
> **Currency** · newest study 2020 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

This is about the accuracy of the learner model an adaptive system relies on to estimate what a learner knows and predict the next answer. Accuracy was measured by area under the ROC curve (AUC) and root mean squared error on learners held out of training.

## Subclaims
`q2 i?` A logistic regression model with the authors' best features (Best-LR) predicted best on four of nine datasets (algebra05, bridge06, assistments09, spanish) and deep knowledge tracing (DKT) on the other five (assistments12, assistments17, statics, squirrel, assistments15); Bayesian Knowledge Tracing lagged behind both, and a self-attention model (SAKT) did worse than DKT on every dataset. [→ Gervet et al. 2020](#gervet-et-al-2020)

`q2 i?` When the training data on one dataset (squirrel) were subsampled, Best-LR led below about one million interactions and DKT above it; the authors found the number of learners per item and per knowledge component a better measure of a dataset's effective size than its number of interactions. [→ Gervet et al. 2020](#gervet-et-al-2020)

`q2 i?` DKT led where learners worked through the material most sequentially, and kept its lead on two of them (assistments17, statics) when restricted to one model per knowledge component; where DKT led, its AUC margin over Best-LR was +0.007 to +0.029, and +0.056 on assistments17, a dataset that records repeated attempts (+0.016 when restricted to first attempts). [→ Gervet et al. 2020](#gervet-et-al-2020)

`q2 i?` On datasets with thousands of interactions per learner (spanish, bridge06), DKT stopped improving after about 1,000 interactions on a student while Best-LR kept improving; on a new student, DKT came close to its peak accuracy after 10 interactions where Best-LR needed 60 (squirrel). [→ Gervet et al. 2020](#gervet-et-al-2020)

## Evidence

### Gervet et al. 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is deep learning the best approach to knowledge tracing? *Journal of Educational Data Mining, 12*(3), 31–54. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · empirical comparison of prediction models on existing datasets` · `i? · differences reported in AUC, not as a standardised effect size` · `n=9 tutoring-system datasets` · `design · r2`

The authors compared Markov-process models (Bayesian Knowledge Tracing and a variant), logistic regression models (item response theory, performance factors analysis, DAS3H and their own feature sets) and deep learning models (DKT, SAKT, feedforward networks) on nine datasets from tutoring systems and online practice: three ASSISTments datasets plus ASSISTments 2015, the two KDD Cup 2010 datasets, an engineering statics course, a middle-school mathematics tutor (Squirrel AI) and a Spanish vocabulary course, ranging from 189,297 to 6,003,641 interactions and from 182 to 29,018 learners. Models were trained and tested with five-fold cross-validation across learners, with hyper-parameters chosen by grid search. The authors note that they did not cross-validate across items, so the results show how models generalise to new learners but not to new items, and that this setup does not do justice to item response theory, whose learner ability parameter is never fitted. They conclude that in their view the weakest links of tutoring systems today are often the adaptive instructional policy and the knowledge-component model rather than the performance prediction model.

## Studies bearing on this claim

<!-- synthesis:start -->
*Is one kind of learner model best at predicting a learner's next answers, or does it depend on the data?* This table gathers the studies behind this claim and the 8 narrower claims that bear on it: **9 distinct studies** (8 design, 1 review), `q2`, 0 of 9 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Gervet et al. 2020](https://doi.org/10.5281/zenodo.4143614) | q2 · design · r2 | i? | this claim |
| [Liu et al. 2022](https://doi.org/10.52202/068431-1347) | q2 · design · r2 | i? | [Under one standardised evaluation, most deep knowledge-tracing models published after the ](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) (qualifies) |
| [Shuanghong Shen 2021](https://doi.org/10.48550/arxiv.2105.15106) | q2 · review · r? | i? | [The survey reports, citing Pavlik et al., that no single knowledge tracing model was alway](no-single-knowledge-tracing-model-is-always-best.md) (supports) |
| [Shuyan Huang 2026](https://doi.org/10.48550/arxiv.2605.01097) | q2 · design · r2 | i? | [Among deep learning KT models, simpler DKT performs comparably to complex architectures un](dkt-comparable-to-complex-kt-architectures.md) (qualifies) |
| Piech et al. 2015 | q2 · design · r2 | i? | [LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data,](dkt-lstm-auc-0-85-khan-math.md) (supports) |
| [Jia Nan 2026](https://doi.org/10.1038/s41598-026-50711-y) | q2 · design · r2 | i? | [Adaptive G-UKT had the highest AUC of the knowledge tracing models compared on four benchm](adaptive-g-ukt-competitive-performance-sparse-regimes.md) (qualifies) |
| Khajah 2024 | q2 · design · r2 | i? | [Bayesian knowledge tracing extended with problem difficulty, student ability or skill disc](bkt-extensions-close-to-state-of-art-auc.md) (qualifies) |
| Badrinath 2023 | q2 · design · r2 | i? | [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' ans](bktransformer-rivals-deep-kt-auc.md) (qualifies) |
| [Zhang et al. 2017](https://doi.org/10.1145/3038912.3052580) | q2 · design · r2 | i? | [DKVMN consistently outperforms BKT, DKT and a MANN baseline in knowledge-tracing predictio](dkvmn-outperforms-dkt-mann-bkt-auc.md) (counts against) |
<!-- synthesis:end -->

## Discussion

The study compares prediction accuracy only; it does not test whether a more accurate learner model produces more learning when it drives an adaptive system. The datasets were chosen to cover a range of properties, and the dataset characteristics the authors link to each model's lead (learners per item, sequential progression, history length) were identified across nine datasets, with the size explanation tested by subsampling one of them.

## Related Claims
- [On some tutoring datasets, the most accurate learner performance models are severely biased outside the interval containing most of the data, which limits their use in adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — the same study
- [Expert-designed knowledge-component models add little to the accuracy of logistic-regression learner models on most tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — the same study
- [The survey reports, citing Pavlik et al., that no single knowledge tracing model was always the best, and that a better model must consider multiple student features and the learning context.](no-single-knowledge-tracing-model-is-always-best.md) — related
- [No single learner model was best across the six datasets, justifying a broad multi-model approach](no-single-learner-model-best-across-datasets.md) — related
- [Model error varies by more than two orders of magnitude with network size, small datasets induce overlearning, and training time depends quasi-linearly on dataset size](nn-dataset-size-fresnel.md) — related
- [A logistic regression model using topic success and topic skip features predicts next-exercise success with 80% accuracy](logistic-regression-predicts-next-exercise-success-80-percent.md) — related
- [SHAP analysis on a logistic regression surrogate over One Encoder's size-1 embeddings makes the deep model interpretable at the feature level with similar predictive performance (0.880 accuracy, 0.878 ROCAUC)](shap-logistic-surrogate-feature-interpretation.md) — related
- [Cross-skill effects exist in knowledge tracing: mastery of a target skill depends on previous interactions with other, related skills, not only the same skill](cross-skill-effects-in-knowledge-tracing.md) — related
- [LKT-LASSO models with approximately 25 features outperformed DKT, SAKT, and IKT on two of three datasets, and fit benefits diminish as retained features increase](lkt-lasso25-feature-plateau.md) — a narrower finding that bears on this claim
- [Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets](lkt-search-outperforms-dkt-sakt-ikt.md) — reports the opposite
- [Bayesian knowledge tracing captures temporal learning dynamics, achieving a mean 11% relative improvement in prediction over a stationary-response baseline across the five datasets](bkt-captures-learning-dynamics-11-percent.md) — related
- [Finer-grained skill models predict student performance better on online ASSISTment tutoring data](finer-granularity-better-online-prediction-bayes-nets.md) — related
- [DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets](das3h-outperforms-edm-models-three-datasets.md) — reports the opposite
- [DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013](dash-items-vs-kc-comparable-auc.md) — related
- [Prior ITS assessment work focused on predicting immediate next performance rather than long-term retention](its-work-focused-on-immediate-performance.md) — related
- [Under reduced behavioral data, semantic initialization improves test AUC at eight of nine nested sample sizes on ASSISTments 2017, with weak or unstable effects on 2009 and 2012](semantic-initialization-reduced-data-2017-gain.md) — related
- [SPARFA-Trace outperforms knowledge tracing in predicting responses for new learners in an OpenStax Tutor computer engineering course](sparfa-trace-beats-kt-new-learners.md) — related
- [Small differences in a student model’s predictive accuracy can go with sizeable differences in how much students over- or under-practise](small-predictive-differences-change-student-practice-amount.md) — related
- [Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more](dataset-size-moderates-lr-versus-dkt.md) — a narrower finding that bears on this claim
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](dkt-better-exploits-temporal-order.md) — a narrower finding that bears on this claim
- [Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question](dkt-input-output-representation-affects-performance.md) — related
- [Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000](dkt-long-term-information-and-faster-burn-in.md) — a narrower finding that bears on this claim
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](sakt-underperforms-dkt-all-datasets.md) — related
- [Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression](time-window-features-null-for-lr-boost-nonlinear.md) — related
- [Static NeuralCD models are applicable to both examination logs and self-learning logs because student knowledge states are comparably stable in both datasets](static-models-applicable-stable-knowledge-states.md) — related
