---
type: claim
title: "DKT conditional-influence graphs recovered latent concept structure: perfect clustering of five synthetic concepts and a graph of eighth-grade Common Core concept relationships"
description: "DKT conditional-influence graphs recovered latent concept structure: perfect clustering of five synthetic concepts and a graph of eighth-grade Common Core concept relationships"
id: dkt-influence-graphs-recover-concept-structure
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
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
    kind: associational
    rigour: 2
---

# DKT conditional-influence graphs recovered latent concept structure: perfect clustering of five synthetic concepts and a graph of eighth-grade Common Core concept relationships

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the synthetic dataset, the DKT model's conditional-influence graph revealed a perfect clustering of the five latent concepts without concept labels. [→ Piech et al. 2015](#piech-et-al-2015)
`q2 i?` Applied to Khan Academy data, the same technique produced a graph articulating how eighth-grade Common Core concepts relate to each other. [→ Piech et al. 2015 (2)](#piech-et-al-2015-2)

## Evidence

### Piech et al. 2015

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Graph analysis of a trained DKT model's conditional influences on the synthetic dataset, using the article's influence function. The graph "reveals a perfect clustering of the ﬁve latent concepts", recovered without hidden concept labels.

> "The graph of our model’s conditional inﬂuences for the synthetic dataset reveals a perfect clustering of the ﬁve latent concepts (see Figure 4), with directed edges set using the inﬂuence function in Equation 4."

### Piech et al. 2015 (2)

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `associational · r2`

Same influence-graph technique applied to Khan Academy eighth-grade data: "The resulting graph is a compelling articulation of how the concepts in the 8th grade Common Core are related to each other".

> "We analyzed the Khan dataset using the same technique. The resulting graph is a compelling articulation of how the concepts in the 8th grade Common Core are related to each other"

## Discussion


## Related Claims
- [Visualization analysis indicates the learned graph topology recovers interpretable relational structures such as modular node clusters and directed dependency hierarchies](adaptive-g-ukt-learned-topology-interpretable.md) — a broader claim this one bears on
- [DKVMN's correlation weights automatically discover underlying concepts of exercises without expert annotation](dkvmn-automatic-concept-discovery.md) — related
- [On simulated students, RNN and LSTM knowledge tracing matched an oracle with perfect knowledge of model parameters without concept labels, while BKT prediction degraded as hidden concepts increased](dkt-matches-oracle-simulated-data.md) — related
- [LSTM-based Deep Knowledge Tracing reached AUC 0.85 on Khan Academy eighth-grade math data, a notable improvement over standard BKT's AUC 0.68](dkt-lstm-auc-0-85-khan-math.md) — related
- [Stabilized probing changes the top predicted knowledge components after concept 278, surfacing integer-operation exercises more directly relevant than the DKT method's geometry-related picks](stabilized-probing-changes-top-kc-predictions-concept-278.md) — related
