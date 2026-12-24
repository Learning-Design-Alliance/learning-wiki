---
type: claim
title: "Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets"
description: "Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets"
id: bkt-extensions-close-to-state-of-art-auc
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-27
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: khajah-2024
    resource: "https://eric.ed.gov/?id=EJ1430505"
    title: "Khajah, M. M. (2024). Supercharging BKT with Multidimensional Generalizable IRT and Skill Discovery. Journal of Educational Data Mining, 16(1). https://eric.ed.gov/?id=EJ1430505"
    author: Khajah, M. M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On seven of eight real-world datasets, the best published model's advantage over extended Bayesian knowledge tracing (BKT) in predicting whether new students answer correctly was at most 0.04 AUC-ROC points; on the eighth (ASSISTments 2017) it was 0.07. The best-performing extension usually combined problem difficulty with student ability: that version drew level with the neural network model Deep Knowledge Tracing on ASSISTments 2009 and Bridge to Algebra 2006, while on ASSISTments 2015, with one problem per skill, problem information added nothing. [→ Khajah 2024](#khajah-2024)

## Evidence

### Khajah 2024

Khajah, M. M. (2024). Supercharging BKT with Multidimensional Generalizable IRT and Skill Discovery. Journal of Educational Data Mining, 16(1). https://eric.ed.gov/?id=EJ1430505

`q2 · i?` · `design · r2`

Six BKT versions were compared on eight existing datasets (182 to 22,589 students each; mathematics tutors, Spanish vocabulary and engineering statics), scored by AUC-ROC (0.5 is chance, 1.0 is perfect) in five-fold cross-validation where every test student was new to the model. The scores of Deep Knowledge Tracing and of the best model were taken from Gervet et al. (2020), not re-run, and no significance tests are reported. Letting student ability vary on several dimensions helped slightly on some datasets and did slightly worse than a single ability on ASSISTments 2009 and 2012. The study measured prediction of answers, not whether students learned more.

> "On seven out of eight real-world datasets, our novel extensions achieve prediction performance that is within 0.04 AUC-ROC points of state-of-the-art models."

## Discussion

## Related Claims

- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — the general claim this finding bears on, with the studies behind it
- [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets](bktransformer-rivals-deep-kt-auc.md) — related
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — related
- [In one small equation-solving dataset, a knowledge-tracing model that worked out the skills from problem text predicted answers as well as one using expert-assigned skills](skill-discovery-matches-expert-skills-fewer-kcs.md) — a narrower finding that bears on this claim
- [Replacing the fixed learning rate in Bayesian Knowledge Tracing with recency weights did not improve prediction of held-out answers: classic BKT had the higher AUC on four of six datasets, by small margins](ms-bkt-performs-similarly-to-classic-bkt-on-holdout-data.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
- [A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets](ktst-state-of-the-art-auc-pykt-benchmark.md) — related
- [Problem difficulty is the most influential feature for knowledge tracing prediction in an ablation of the IKT model, raising AUC by roughly 10% to 15% when added](problem-difficulty-most-influential-kt-feature.md) — related
