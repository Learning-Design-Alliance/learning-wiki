---
type: theory
id: deep-learning-knowledge-tracing-models
title: Deep Learning Knowledge Tracing Models
description: "The survey reviews deep learning KT in four sub-categories: deep knowledge tracing with recurrent networks, memory-aware tracing such as DKVMN with key and value matrices, attentive tracing such as SAKT, SAINT and AKT..."
canonical: true
status: review
generated:
  by: "process:article-ingest"
  at: 2026-11-05
sources:
  - id: shuanghong-shen-2021
    resource: "https://arxiv.org/abs/2105.15106"
    title: "Shuanghong Shen, Qi Liu, Zhenya Huang, Yonghe Zheng, Minghao Yin, Minjuan Wang, and Enhong Chen. (2021). A Survey of Knowledge Tracing: Models, Variants, and Applications. https://arxiv.org/abs/2105.15106"
    author: Shuanghong Shen, Qi Liu, Zhenya Huang, Yonghe Zheng, Minghao Yin, Minjuan Wang, and Enhong Chen
---

# Deep Learning Knowledge Tracing Models

> **Theory** · [All theories](index.md)
> **Evidence** · 33 claims (18 for, 12 mixed, 3 against) · 22 studies (17 design, 2 causal, 2 associational, 1 review), `q1`–`q2` · 0 of 22 report an effect size · 32 claims rest on one study

## Description
The survey reviews deep learning KT in four sub-categories: deep knowledge tracing with recurrent networks, memory-aware tracing such as DKVMN with key and value matrices, attentive tracing such as SAKT, SAINT and AKT built on self-attention, and graph-based tracing over knowledge-concept graphs. It argues deep learning is suited to "modeling complex learning processes, particularly when a significant amount of learning interaction data" is available.

## Design Implications

### Context
#### Requirements
- A significant amount of learning interaction data, since the survey says deep learning models are predominantly data-driven and benefit from large-scale student learning data
#### Constraints
- The survey reports DKT's lack of interpretability and two phenomena identified by Yeung and Yeung: inability to reconstruct observed input and inconsistent predicted knowledge states across time-steps

### Target Learners
- Students whose exercise-answering interactions are recorded by online learning systems such as ASSISTments, Junyi Academy, Eedi and EdNet's Santa tutor

### Target Learning Objectives
- Monitoring students' evolving knowledge states on knowledge concepts and predicting performance on future exercises

### Claims

- [Deep Learning Knowledge Tracing Outperforms But Lacks Interpretability](../claims/deep-learning-knowledge-tracing-outperforms-but-lacks-interpretability.md) [~W]
- [Attentive Knowledge Tracing Benefits From Repeated Interactions](../claims/attentive-knowledge-tracing-benefits-from-repeated-interactions.md) [~W]
- [Xai Interpretation Of Dkt Enhances Trust](../claims/xai-interpretation-of-dkt-enhances-trust.md) [+W]
- [Responsible-DKT outperforms a neural-symbolic baseline without knowledge injection and a fully data-driven PyTorch DKT in predictive accuracy across training ratios and sequence lengths](../claims/responsible-dkt-outperforms-baselines-predictive-accuracy.md) [+M] — attached 2026-10-11 from Hooshyar et al. (2026), which proposed "Responsible-DKT: a neural-symbolic deep knowledge tracing framework injecting symbolic educational knowledge into sequential neural architectures".
- [Under causally valid, tuned settings, code-level embeddings do not consistently improve performance: rectified Code-DKT underperforms tuned DKT on several assignments, while ECKT remains competitive](../claims/code-embeddings-inconsistent-under-rectified-settings.md) [~M]
- [Injecting the collaborative prior redistributes AKT's attention from local recency bias toward long-range dependencies](../claims/mbp-kt-attention-recency-to-long-range.md) [~W]
- [Supplementary nonlinear models yield only modest AUC gains over the calibrated logistic baseline](../claims/nonlinear-models-modest-auc-gains-over-logistic-baseline.md) [-W]
- [Sequential deep learning models outperform static models for concepts mapped to multiple post-test questions](../claims/sequential-models-outperform-static-multi-question-concepts.md) [+W]
- [Task-specific hyperparameter optimization substantially raises baseline DKT performance, indicating prior DKT-vs-PKT gaps partly reflect insufficient baseline tuning](../claims/task-specific-hyperparameter-tuning-raises-dkt-baseline.md) [~W]
- [DKT+ regularization addresses two DKT deficits: failure to reconstruct observed interactions and inconsistent knowledge-state transitions across time steps.](../claims/dkt-plus-regularization-addresses-reconstruction-and-transition-consistency.md) [~W]
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](../claims/knowledge-tracing-model-choice-depends-on-dataset.md) [~M] — deep knowledge tracing led on five of nine datasets and logistic regression on four
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](../claims/newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) [~M] — a benchmark of ten deep models on seven datasets under one protocol
- [AKT outperforms existing knowledge tracing methods on benchmark datasets in predicting future learner responses](../claims/akt-outperforms-kt-baselines-auc-benchmarks.md) [+W] — attached 2026-11-18 from Context-Aware Attentive Knowledge Tracing, which proposed "Attentive Knowledge Tracing (AKT): a context-aware, interpretable attention-based knowledge tracing model".
- [Fine-tuned LLaMA NTKT models outperform deep learning KT baselines on the Eedi dataset, exceeding 10 percentage points in AUC over the best baseline](../claims/ntkt-outperforms-kt-baselines-edi.md) [+W] — attached 2026-11-21 from Max Norris et al. (2026), which proposed "NTKT framework: knowledge tracing reformulated as causal next-token prediction over text-serialised student histories".
- [DKVMN consistently outperforms BKT, DKT and a MANN baseline in knowledge-tracing prediction AUC across four datasets](../claims/dkvmn-outperforms-dkt-mann-bkt-auc.md) [+W] — attached 2026-11-26 from Jiani Zhang et al. (2017), which proposed "DKVMN: a key-value memory architecture separating concept representations (static key matrix) from evolving mastery states (dynamic value matrix)".
- [DKVMN's correlation weights automatically discover underlying concepts of exercises without expert annotation](../claims/dkvmn-automatic-concept-discovery.md) [+W] — attached 2026-11-26 from Jiani Zhang et al. (2017), which proposed "DKVMN: a key-value memory architecture separating concept representations (static key matrix) from evolving mastery states (dynamic value matrix)".
- [LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68](../claims/dkt-lstm-auc-0-85-khan-math.md) [+W] — attached 2026-12-10 from Chris Piech et al. (2015), which proposed "Deep Knowledge Tracing: RNN/LSTM models of latent student knowledge state"; tests this page's relationship.
- [DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)](../claims/dkt-25-percent-auc-gain-assistments.md) [+W] — attached 2026-12-10 from Chris Piech et al. (2015), which proposed "Deep Knowledge Tracing: RNN/LSTM models of latent student knowledge state"; tests this page's relationship.
- [On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased](../claims/dkt-matches-oracle-simulated-data.md) [+W] — attached 2026-12-10 from Chris Piech et al. (2015), which proposed "Deep Knowledge Tracing: RNN/LSTM models of latent student knowledge state"; tests this page's relationship.
- [DKT achieves higher AUC when trained on DAG-based causal subsets of exercise relations than on size-matched random subsets across three Assistments datasets](../claims/dkt-causal-subsets-higher-auc.md) [+W] — attached 2026-12-10 from Kevin Hong et al. (2025), which proposed "Causal-structure account of DKT: influence scores approximate prerequisite dependencies between knowledge components rather than bidirectional relations".
- [KCGen-KT with LLM-generated KCs outperforms existing KT methods and human-written KCs on predicting future student performance on open-ended programming problems](../claims/kcgen-kt-generated-kcs-outperform-baselines.md) [+W] — attached 2026-12-10 from Zhangqi Duan et al. (2026), which proposed "KCGen-KT: an LLM-based knowledge tracing framework with interpretable per-KC mastery levels injected as soft tokens".
- [TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets](../claims/transkt-outperforms-kt-baselines-cross-course.md) [+W] — attached 2026-12-10 from Wenkang Han et al. (2025), which proposed "TransKT: contrastive cross-course knowledge tracing via concept graph guided knowledge transfer".
- [Ablations show every TransKT component contributes, with the cross-course concept graph the most critical](../claims/transkt-ablation-component-contributions.md) [+W] — attached 2026-12-10 from Wenkang Han et al. (2025), which proposed "TransKT: contrastive cross-course knowledge tracing via concept graph guided knowledge transfer".
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](../claims/bkt-best-post-test-prediction-intervention-tutors.md) [-W]
- [Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more](../claims/dataset-size-moderates-lr-versus-dkt.md) [~W]
- [In a simulated-student test, a tutor using Deep Knowledge Tracing to decide mastery kept treating skills in multi-step problems as unmastered and assigned nearly every problem of one type](../claims/dkt-limitation-multi-step-mastery-learning.md) [-W]
- [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets](../claims/bktransformer-rivals-deep-kt-auc.md) [~W]
- [A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did](../claims/lstm-best-learning-gain-prediction.md) [+W]
- [A deep learning model using a student's whole response history predicted hint-taking 12 to 15 AUC percentage points better than one using only the last four actions](../claims/memory-augmented-model-improves-hint-prediction.md) [+W]
- [A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets](../claims/ktst-state-of-the-art-auc-pykt-benchmark.md) [+W]
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](../claims/dkt-better-exploits-temporal-order.md) [~W]
- [Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent](../claims/optimnn-lower-rmse-than-em-cgd-sgd.md) [+W]
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](../claims/sakt-underperforms-dkt-all-datasets.md) [~W]

## The evidence by question

- *How accurately does BKT predict a learner's next answers, compared with other knowledge-tracing models, and do its assumptions and fitted parameters hold up?* [The survey states that deep learning knowledge tracing models exhibit superior performance to Bayesian and logistic models but have significant room for improvement in interpretability.](../claims/deep-learning-knowledge-tracing-outperforms-but-lacks-interpretability.md) [~M]

## Related Theories

- [Knowledge Tracing Model Taxonomy](knowledge-tracing-model-taxonomy.md)
- [Adaptive G-UKT: a unified probabilistic knowledge tracing framework coupling Gaussian state representations, adaptive graph topology learning, Wasserstein attention, and uncertainty-gated contrastive regularization](../research-methods/adaptive-g-ukt.md)
- [Colearn: a multi-task memory-augmented deep learning model jointly predicting knowledge state and hint-taking](colearn-multi-task-hint-knowledge-model.md)

## Examples

- [Deploy knowledge-tracing models that expose per-concept mastery levels so platforms can tailor practice and students can target their own gaps](../strategies/concept-level-mastery-visibility-for-practice-personalization.md)

## Key Sources
- Shuanghong Shen, Qi Liu, Zhenya Huang, Yonghe Zheng, Minghao Yin, Minjuan Wang, and Enhong Chen. (2021). A Survey of Knowledge Tracing: Models, Variants, and Applications. https://arxiv.org/abs/2105.15106
