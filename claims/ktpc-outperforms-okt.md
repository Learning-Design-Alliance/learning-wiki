---
type: claim
title: A Knowledge Tracing model using partial credit input (KTPC) outperforms the original Knowledge Tracing model (OKT) reliably on real data
description: A Knowledge Tracing model using partial credit input (KTPC) outperforms the original Knowledge Tracing model (OKT) reliably on real data
id: ktpc-outperforms-okt
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: wang-2013
    resource: "https://doi.org/10.1007/978-3-642-39112-5_19"
    title: "Wang, Y., & Heffernan, N. (2013). Extending Knowledge Tracing to Allow Partial Credit: Using Continuous versus Binary Nodes. Artificial Intelligence in Education (AIED 2013), Lecture Notes in Computer Science vol. 7926. https://doi.org/10.1007/978-3-642-39112-5_19"
    author: "Wang, Y., & Heffernan, N."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A Knowledge Tracing model using partial credit input (KTPC) outperforms the original Knowledge Tracing model (OKT) reliably on real data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a real data experiment, the Knowledge Tracing model with partial credit input (KTPC) outperformed the original Knowledge Tracing model (OKT) reliably. [→ Wang 2013](#wang-2013)

## Evidence

### Wang 2013

Wang, Y., & Heffernan, N. (2013). Extending Knowledge Tracing to Allow Partial Credit: Using Continuous versus Binary Nodes. Artificial Intelligence in Education (AIED 2013), Lecture Notes in Computer Science vol. 7926. https://doi.org/10.1007/978-3-642-39112-5_19

`q2 · i?` · `design · r2`

Real data experiment reported in the article's abstract, comparing OKT against KTPC. The article reports that "The new model outperforms the traditional model reliably." No sample size, evaluation metric, test statistic, or effect size is printed in the supplied text.

> "We report our real data experiment result in which we compared the original Knowledge Tracing (OKT) model with this new Knowledge Tracing model that uses partial credit as input (KTPC). The new model outperforms the traditional model reliably."

## Discussion


## Related Claims
- [Knowledge Tracing and Performance Factors Analysis use binary correctness input, which the article argues continuous partial credit may represent better](kt-pfa-binary-correctness-input.md) — a broader claim this one bears on
- [Individualizing the initial knowledge parameter reliably improves prediction of real-world data](individualizing-initial-knowledge-improves-prediction.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
