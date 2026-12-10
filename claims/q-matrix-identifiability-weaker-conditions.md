---
type: claim
title: Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives
description: Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives
id: q-matrix-identifiability-weaker-conditions
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2012
source_checked: 2026-12-10
recheck_by: 2015
sources:
  - id: liu-jingchen-2012
    resource: "https://doi.org/10.1177/0146621612456591"
    title: "Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591"
    author: Liu Jingchen, Xu Gongjun, and Ying Zhiliang
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: liu-jingchen-2012-2
    resource: "https://doi.org/10.1177/0146621612456591"
    title: "Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591"
    author: Liu Jingchen, Xu Gongjun, and Ying Zhiliang
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2012 · checked against its sources 2026-12-10 (automated, 2 of 2 entries) · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Absent a complete Q-matrix or with unknown guessing parameters, the identifiability of the Q-matrix is weaker, corresponding to a coarser quotient set of distinguishable matrices. [→ Liu Jingchen 2012](#liu-jingchen-2012)
`q1 i?` The article's worked example Q-matrix cannot be distinguished from Q′=(100111) because another parameter set implies the same response distribution. [→ Liu Jingchen 2012 (2)](#liu-jingchen-2012-2)

## Evidence

### Liu Jingchen 2012

Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591

`q1 · i?` · `theoretical · r3`

Analytical discussion of the estimator's theoretical properties, with proven guarantees established elsewhere under stronger conditions: with a complete Q-matrix and known guessing parameters, recovery up to attribute relabeling is the strongest possible result, while under weaker conditions "the identifiability of the Q-matrix may be weaker, which corresponds to a coarser quotient set."

> "Under weaker conditions, such as absence of completeness in the Q-matrix or the presence of unknown guessing parameter, the identifiability of the Q-matrix may be weaker, which corresponds to a coarser quotient set."

### Liu Jingchen 2012 (2)

Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591

`q1 · i?` · `theoretical · r3`

Worked counterexample in the article's discussion of theoretical properties: the example Q-matrix "cannot be distinguished from Q′=(100111)" because another set of slipping, guessing probabilities and attribute distribution implies the same response distribution.

> "This Q-matrix cannot be distinguished from Q′=(100111); that is, one can find another set of slipping, guessing probabilities and pα′ that implies the same distribution of the response vector."

## Discussion


## Related Claims
- [With partial Q-matrix information, items whose learned row requires more attributes are harder to estimate](partial-information-q-matrix-item-recovery.md) — related
- [The Q-matrix is identifiable under the DINA and DINO diagnostic classification models under stated completeness, discrimination, and items-per-attribute conditions](qmatrix-identifiability-dina-dino.md) — related
- [Under general RLCMs, each attribute being required by at least three items is necessary for generic identifiability of the Q-matrix and model parameters](general-rlcm-repetition-necessary-generic.md) — related
- [The identifiability of guessing parameters in latent trait models is raised and discussed as an open question.](guessing-parameter-identifiability-question.md) — related
