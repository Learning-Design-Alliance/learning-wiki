---
type: claim
title: "Iterative KC ontology induction grouped same-KC question pairs without labels, reaching 65% pair accuracy for Chemistry but only 17.5% for E-Learning"
description: "Iterative KC ontology induction grouped same-KC question pairs without labels, reaching 65% pair accuracy for Chemistry but only 17.5% for E-Learning"
id: kc-ontology-induction-grouping-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: moore-et-al-2024
    resource: "https://doi.org/10.1145/3657604.3662030"
    title: "Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030"
    author: Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: moore-et-al-2024-2
    resource: "https://doi.org/10.1145/3657604.3662030"
    title: "Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030"
    author: Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Iterative KC ontology induction grouped same-KC question pairs without labels, reaching 65% pair accuracy for Chemistry but only 17.5% for E-Learning

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For Chemistry, the algorithm converged to a KCM close to the expert model, with 65% of question pairs correctly co-located and refinement 0.804. [→ Moore et al. 2024](#moore-et-al-2024)
`q2 i?` For E-Learning, the algorithm converged to a KCM exceeding the expert model's KC count, with grouping accuracy of 17.5% and refinement 0.848. [→ Moore et al. 2024 (2)](#moore-et-al-2024-2)

## Evidence

### Moore et al. 2024

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q2 · i?` · `design · r2`

Evaluation of the algorithm's induced groupings against the expert KCM for 80 Chemistry MCQs; it "converges within 6 iterations to a KCM that groups the 80 questions into 42 different KCs–close to the expert model with 40 KCs", with "65% of the question pairs are matched correctly".

> "the algorithm converges within 6 iterations to a KCM that groups the 80 questions into 42 different KCs–close to the expert model with 40 KCs. At time of convergence the grouping accuracy indicates that 65% of the question pairs are matched correctly"

### Moore et al. 2024 (2)

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q2 · i?` · `design · r2`

Evaluation against the expert KCM for 80 E-Learning MCQs; the algorithm "converges within 5 iterations to a KCM that groups the 80 questions into 63 different KCs-exceeding the expert model with 40 KCs", with grouping accuracy 17.5% and refinement 0.848.

> "the algorithm converges within 5 iterations to a KCM that groups the 80 questions into 63 different KCs-exceeding the expert model with 40 KCs. At the time of convergence, the grouping accuracy is 17.5% and the grouping refinement is 0.848."

## Discussion


## Related Claims
- [Unsupervised hierarchical clustering of knowledge vectors recovers expert bundle structure without bundle labels](clustering-recovers-expert-bundles.md) — related
- [Pattern-based KC similarity retrieves bundle-aligned programming learning items better than code-embedding and other KC baselines in both retrieval directions](pattern-kc-retrieval-outperforms-baselines.md) — related
- [Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none](llm-top-five-kc-suggestions-partial-match.md) — related
