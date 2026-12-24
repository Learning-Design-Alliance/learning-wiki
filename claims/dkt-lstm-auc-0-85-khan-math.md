---
type: claim
title: "LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68"
description: "LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68"
id: dkt-lstm-auc-0-85-khan-math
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

# LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On Khan Academy eighth-grade math interaction data, an LSTM deep knowledge tracing model achieved AUC 0.85, notably better than a standard BKT at AUC 0.68. [→ Piech et al. 2015](#piech-et-al-2015)

## Evidence

### Piech et al. 2015

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Results-section comparison on anonymized Khan Academy eighth-grade Common Core interaction data, evaluated with 5-fold cross validation. The LSTM-based DKT reached AUC 0.85, "a notable improvement over the performance of a standard BKT (AUC = 0.68)".

> "On the Khan dataset using a LSTM neural network model led to an AUC of 0.85 which was a notable improvement over the performance of a standard BKT (AUC = 0.68)"

## Discussion

## Related Claims

- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — the general claim this finding bears on, with the studies behind it
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
- [On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased](dkt-matches-oracle-simulated-data.md) — related
- [DKT conditional-influence graphs recovered latent concept structure: perfect clustering of five synthetic concepts and a graph of eighth-grade Common Core concept relationships](dkt-influence-graphs-recover-concept-structure.md) — related
