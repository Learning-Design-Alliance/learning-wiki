---
type: claim
title: "DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)"
description: "DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)"
id: dkt-25-percent-auc-gain-assistments
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2015
recheck_by: 2018
sources:
  - id: piech-et-al-2015
    resource: "https://arxiv.org/abs/1506.05908"
    title: "Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908"
    author: Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# DKT achieved a 25% AUC gain over the previous best reported result on the Assistments benchmark (AUC 0.86 vs 0.69)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the Assistments 2009-2010 benchmark dataset, DKT reached AUC 0.86, a 25% gain over the previous best reported result of 0.69. [→ Piech et al. 2015](#piech-et-al-2015)

## Evidence

### Piech et al. 2015

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Benchmark evaluation on the Assistments 2009-2010 public dataset with 5-fold cross validation. DKT reached "AUC = 0.86" against "the previous best reported result" at 0.69, which the article reports as a 25% gain.

> "On the Assistments dataset the DKT had a 25% gain on the previous best reported result (AUC = 0.86 and 0.69 respectively)"

## Discussion


## Related Claims
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
- [SBRKT achieves the highest AUC on several knowledge tracing benchmarks and ranks second on the others, despite sparse discrete representations](sbrkt-auc-vs-baselines.md) — related
- [HawkesKT outperforms state-of-the-art knowledge tracing baselines on three benchmark datasets in AUC](hawkeskt-outperforms-kt-baselines.md) — related
- [DKVMN consistently outperforms BKT, DKT and a MANN baseline in knowledge-tracing prediction AUC across four datasets](dkvmn-outperforms-dkt-mann-bkt-auc.md) — related
- [Fine-tuned LLaMA NTKT models outperform deep learning KT baselines on the Eedi dataset, exceeding 10 percentage points in AUC over the best baseline](ntkt-outperforms-kt-baselines-edi.md) — related
- [AKT outperforms existing knowledge tracing methods on benchmark datasets in predicting future learner responses](akt-outperforms-kt-baselines-auc-benchmarks.md) — related
- [Temporal features like timestamps improve knowledge tracing: DKT-F outperforms DKT on XES3G5M](timestamps-improve-kt-dktf-vs-dkt.md) — related
- [Models integrating both question and KC representations outperform KC-only models on XES3G5M, with IEKT achieving the best AUC and accuracy](iekt-best-auc-xes3g5m-benchmark.md) — related
- [KC-supervised fine-tuned BERT initialization yields small test-AUC gains over matched baselines on ASSISTments 2009 and 2012, with unchanged or lower accuracy](kc-supervised-bert-small-auc-gains.md) — related
- [Initializing Deep Knowledge Tracing with pretrained semantic representations does not consistently improve performance over standard sparse baselines.](dkt-semantic-initialization-no-benefit.md) — related
