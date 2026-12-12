---
type: claim
title: Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities
description: Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities
id: contextual-guess-slip-algebra-degenerate-slip-failure
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: moderate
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
---

# Without truncation, the contextual guess-and-slip model significantly underperforms Dirichlet Priors in the Algebra data set because it estimates degenerate slip probabilities

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the Algebra data set, the non-truncated Contextual approach was statistically significantly worse than the Dirichlet Priors approach. [→ Baker et al. 2008](#baker-et-al-2008)
`q2 i?` The Algebra Contextual model estimated an average slip probability of 0.67 across actions, far above the other two models' averages. [→ Baker et al. 2008 (2)](#baker-et-al-2008-2)

## Evidence

### Baker et al. 2008

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q2 · i?` · `design · r2`

Model-comparison result within the Algebra data set, using per-student A' and Stouffer's Z: the non-truncated Contextual approach was "statistically significantly worse than the Dirichlet Priors approach" (Z= -27.76, p<0.0001).

> "However, the Contextual approach is statistically significantly worse than the Dirichlet Priors approach, Z= -27.76, p\<0.0001."

### Baker et al. 2008 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q2 · i?` · `design · r2`

Slip-parameter averages reported for the Algebra data set: P(S) averaged 0.19 in the Dirichlet Priors model and 0.38 in Contextual-Trunc, while in the Algebra Contextual model it "was 0.67" across actions.

> "Whereas the average value of P(**S**) (across skills) in the Algebra Dirichlet Priors model was 0.19, and the average value of P(**S**) (across actions) in the Algebra Contextual-Trunc model was 0.38, the average value of P(**S**) (across actions) in the Algebra Contextual model was 0.67."

## Discussion


## Related Claims
- [Truncation Beats Non Truncated Contextual Ms Algebra](truncation-beats-non-truncated-contextual-ms-algebra.md)
- [Truncating the contextual guess-and-slip training set yields significantly better prediction of future performance than the Dirichlet Priors approach in all three Cognitive Tutor data sets](contextual-trunc-beats-dirichlet-priors-three-tutors.md) — related
- [The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models](contextual-guess-slip-higher-accuracy.md) — related
- [The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models](contextual-guess-slip-less-degenerate.md) — related
- [The Dirichlet Priors and baseline BKT fitting approaches produce theoretically degenerate models for approximately three-quarters of skills](dirichlet-priors-baseline-bkt-theoretically-degenerate.md) — related
- [The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach](dirichlet-baseline-fail-empirical-degeneracy-test2.md) — related
