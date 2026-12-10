---
type: claim
title: On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased
description: On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased
id: dkt-matches-oracle-simulated-data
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
  - id: piech-et-al-2015-2
    resource: "https://arxiv.org/abs/1506.05908"
    title: "Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908"
    author: Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: piech-et-al-2015-3
    resource: "https://arxiv.org/abs/1506.05908"
    title: "Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908"
    author: Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On simulated student data, both RNN and LSTM models predicted responses as well as an oracle with perfect knowledge of all model parameters. [→ Piech et al. 2015](#piech-et-al-2015)
`q2 i?` In the same simulations, BKT prediction degraded substantially as the number of hidden concepts increased. [→ Piech et al. 2015 (2)](#piech-et-al-2015-2)
`q2 i?` The simulations were run without hidden concept labels, with models receiving only exercise index and correctness, demonstrating prediction without expert annotation. [→ Piech et al. 2015 (3)](#piech-et-al-2015-3)

## Evidence

### Piech et al. 2015

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Simulation study of virtual students with latent concept knowledge answering generated exercises, evaluated on held-out simulated test students. Both RNN and LSTM "did as well at predicting student responses as an oracle which had perfect knowledge of all model parameters".

> "Both the LSTM and RNN models did as well at predicting student responses as an oracle which had perfect knowledge of all model parameters"

### Piech et al. 2015 (2)

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Same simulation study, run across varying numbers of hidden concepts. The article reports that "the BKT prediction degraded substantially as the number of hidden concepts increased" because it lacks a mechanism to learn unlabelled concepts.

> "In contrast, the BKT prediction degraded substantially as the number of hidden concepts increased as it doesn’t have a mechanism to learn unlabelled concepts."

### Piech et al. 2015 (3)

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Setup of the simulated-data experiment in the datasets section: "we do not provide models with the hidden concept labels", so models received only the exercise index and whether the exercise was answered correctly.

> "To understand how the different models can incorporate unlabelled data, we do not provide models with the hidden concept labels"

## Discussion


## Related Claims
- [DKT conditional-influence graphs recovered latent concept structure: perfect clustering of five synthetic concepts and a graph of eighth-grade Common Core concept relationships](dkt-influence-graphs-recover-concept-structure.md) — related
- [LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68](dkt-lstm-auc-0-85-khan-math.md) — related
- [An LSTM-based DLKT model achieves an overall prediction accuracy of 0.75 on ASSISTment 2009–2010 answering records](lstm-dlkt-075-accuracy-assistment.md) — related
