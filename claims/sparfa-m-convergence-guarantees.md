---
type: claim
title: SPARFA-M provably converges from any starting point to a critical point of its objective, and to a global optimum when initialized near one
description: SPARFA-M provably converges from any starting point to a critical point of its objective, and to a global optimum when initialized near one
id: sparfa-m-convergence-guarantees
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: lan-et-al-2014
    resource: "https://jmlr.org/papers/v15/lan14a.html"
    title: "Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk. (2014). Sparse Factor Analysis for Learning and Content Analytics. Journal of Machine Learning Research 15 (2014) 1959-2008. https://jmlr.org/papers/v15/lan14a.html"
    author: Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# SPARFA-M provably converges from any starting point to a critical point of its objective, and to a global optimum when initialized near one

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Theorem 2 establishes that the SPARFA-M estimate sequence converges to a critical point of the objective from any starting point, and to a global optimum if started within a close neighborhood of one. [→ Lan et al. 2014](#lan-et-al-2014)

## Evidence

### Lan et al. 2014

Andrew S. Lan, Andrew E. Waters, Christoph Studer, and Richard G. Baraniuk. (2014). Sparse Factor Analysis for Learning and Content Analytics. Journal of Machine Learning Research 15 (2014) 1959-2008. https://jmlr.org/papers/v15/lan14a.html

`q1 · i?` · `theoretical · r3`

Analytical convergence proof (Theorem 2, proved in Appendix B using results of Xu and Yin): the SPARFA-M estimate sequence "converges to the ﬁnite limit point ˆx, which is a critical point of (P)", with global convergence only under a near-optimal start.

> "Then, the sequence {xt} converges to the ﬁnite limit point ˆx, which is a critical point of (P). Moreover, if the starting point x0 is within a close neighborhood of a global optimum of (P), then SPARFA-M converges to this global optimum."

## Discussion


## Related Claims
- [SPARFA-Trace parameter estimation improves as the number of learners increases, remaining accurate even with 50 learners](sparfa-trace-parameter-estimation-scales-with-learners.md) — related
- [Cold-start initialization converges faster than starting from an inconsistent student model](cold-start-faster-than-inconsistent-model.md) — related
