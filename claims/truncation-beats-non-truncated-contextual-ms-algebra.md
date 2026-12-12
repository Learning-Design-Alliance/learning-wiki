---
type: claim
title: Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry
description: Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry
id: truncation-beats-non-truncated-contextual-ms-algebra
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: mixed
newest_evidence: 2008
recheck_by: 2011
sources:
  - id: baker-et-al-2008
    resource: "https://learnlab.web.cmu.edu/datashop/"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: baker-et-al-2008-2
    resource: "https://learnlab.web.cmu.edu/datashop/"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: baker-et-al-2008-3
    resource: "https://learnlab.web.cmu.edu/datashop/"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the Middle School data set, Contextual-Trunc was statistically significantly better than the non-truncated Contextual approach. [→ Baker et al. 2008](#baker-et-al-2008)
`q2 i?` In the Algebra data set, Contextual-Trunc was statistically significantly better than the non-truncated Contextual approach. [→ Baker et al. 2008 (2)](#baker-et-al-2008-2)
`q2 i?` In the Geometry data set, the difference between Contextual-Trunc and the non-truncated Contextual approach was not statistically significant. [→ Baker et al. 2008 (3)](#baker-et-al-2008-3)

## Evidence

### Baker et al. 2008

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q2 · i?` · `design · r2`

Model-comparison result within the Middle School data set, using per-student A' and Stouffer's Z: "The Contextual-Trunc approach is statistically significantly better than the Contextual approach" (Z=4.59, p<0.0001).

> "The Contextual-Trunc approach is statistically significantly better than the Contextual approach, Z=4.59, p\<0.0001."

### Baker et al. 2008 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q2 · i?` · `design · r2`

Model-comparison result within the Algebra data set, using per-student A' and Stouffer's Z: "The Contextual-Trunc approach is statistically significantly better than the Contextual Approach" (Z= 30.65, p<0.0001).

> "The Contextual-Trunc approach is statistically significantly better than the Contextual Approach, Z= 30.65, p\<0.0001."

### Baker et al. 2008 (3)

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q2 · i?` · `design · r2`

Model-comparison result within the Geometry data set, using per-student A' and Stouffer's Z: "The difference between the Contextual and Contextual-Trunc approaches is not significant" (Z=0.92, p=0.35); equivalence was not tested.

> "The difference between the Contextual and Contextual-Trunc approaches is not significant, Z=0.92, p=0.35."

## Discussion


## Related Claims
- [Contextual Trunc Beats Dirichlet Priors Three Tutors](contextual-trunc-beats-dirichlet-priors-three-tutors.md)
- [Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities](contextual-guess-slip-algebra-degenerate-slip-failure.md) — related
- [The impact of slip and guess parameters on knowledge estimates diminishes as the prior probability of knowing a skill approaches 1 or 0, so guess-and-slip accuracy matters most at moderate priors](guess-slip-impact-diminishes-at-extreme-priors.md) — related
- [The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models](contextual-guess-slip-higher-accuracy.md) — related
