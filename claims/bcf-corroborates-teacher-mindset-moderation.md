---
type: claim
title: "A Bayesian Causal Forest analysis corroborates the moderation: teachers' mindsets correlate r(223) = .55 with classroom treatment effects, with no overlap in posterior IQRs between fixed- and growth-mindset teachers"
description: "A Bayesian Causal Forest analysis corroborates the moderation: teachers' mindsets correlate r(223) = .55 with classroom treatment effects, with no overlap in posterior IQRs between fixed- and growth-mindset teachers"
id: bcf-corroborates-teacher-mindset-moderation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2021
sources:
  - id: yeager-et-al-2021
    resource: "https://osf.io/tn6g4"
    title: "David S. Yeager, Jamie M. Carroll, Jenny Buontempo, Andrei Cimpian, Spencer Woody, Robert Crosnoe, Chandra Muller, Jared S. Murray, Pratik Mhatre, Nicole B. Kersting, Christopher S. Hulleman, Molly Kudym, Mary C. Murphy, Angela L. Duckworth, Gregory M. Walton, & Carol S. Dweck. (2021). Teacher Mindsets Help Explain Where a Growth Mindset Intervention Does and Doesn't Work. In press at Psychological Science. https://osf.io/tn6g4"
    author: "David S. Yeager, Jamie M. Carroll, Jenny Buontempo, Andrei Cimpian, Spencer Woody, Robert Crosnoe, Chandra Muller, Jared S. Murray, Pratik Mhatre, Nicole B. Kersting, Christopher S. Hulleman, Molly Kudym, Mary C. Murphy, Angela L. Duckworth, Gregory M. Walton, & Carol S. Dweck"
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: yeager-et-al-2021-2
    resource: "https://osf.io/tn6g4"
    title: "David S. Yeager, Jamie M. Carroll, Jenny Buontempo, Andrei Cimpian, Spencer Woody, Robert Crosnoe, Chandra Muller, Jared S. Murray, Pratik Mhatre, Nicole B. Kersting, Christopher S. Hulleman, Molly Kudym, Mary C. Murphy, Angela L. Duckworth, Gregory M. Walton, & Carol S. Dweck. (2021). Teacher Mindsets Help Explain Where a Growth Mindset Intervention Does and Doesn't Work. In press at Psychological Science. https://osf.io/tn6g4"
    author: "David S. Yeager, Jamie M. Carroll, Jenny Buontempo, Andrei Cimpian, Spencer Woody, Robert Crosnoe, Chandra Muller, Jared S. Murray, Pratik Mhatre, Nicole B. Kersting, Christopher S. Hulleman, Molly Kudym, Mary C. Murphy, Angela L. Duckworth, Gregory M. Walton, & Carol S. Dweck"
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# A Bayesian Causal Forest analysis corroborates the moderation: teachers' mindsets correlate r(223) = .55 with classroom treatment effects, with no overlap in posterior IQRs between fixed- and growth-mindset teachers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The BCF model found a positive zero-order correlation of r(223) = .55 between teachers' mindsets and the estimated classroom treatment effect, and no overlap between the posterior IQRs for growth-mindset (5 or 5.5) versus fixed-mindset (4 or lower) teachers. [→ Yeager et al. 2021](#yeager-et-al-2021)
`q2 i?` The BCF analysis found a non-linearity: treatment effects rose linearly with teacher mindset for most of the distribution but showed no marginal increase once teachers were already high on the scale. [→ Yeager et al. 2021 (2)](#yeager-et-al-2021-2)

## Evidence

### Yeager et al. 2021

David S. Yeager, Jamie M. Carroll, Jenny Buontempo, Andrei Cimpian, Spencer Woody, Robert Crosnoe, Chandra Muller, Jared S. Murray, Pratik Mhatre, Nicole B. Kersting, Christopher S. Hulleman, Molly Kudym, Mary C. Murphy, Angela L. Duckworth, Gregory M. Walton, & Carol S. Dweck. (2021). Teacher Mindsets Help Explain Where a Growth Mindset Intervention Does and Doesn't Work. In press at Psychological Science. https://osf.io/tn6g4

`q2 · i?` · `causal · r2`

Bayesian Causal Forest machine-learning analysis of the NSLM data, using a conservative prior centered at a homogeneous treatment effect of zero. The article reports "r(223) = .55" and no IQR overlap between the two teacher groups in Figure 2.

> "First, there was a positive zero-order correlation of r(223) = .55 between teachers' mindsets and the estimated magnitude of the classroom's treatment effect (i.e., the posterior mean for the CATE for each teacher)"

### Yeager et al. 2021 (2)

David S. Yeager, Jamie M. Carroll, Jenny Buontempo, Andrei Cimpian, Spencer Woody, Robert Crosnoe, Chandra Muller, Jared S. Murray, Pratik Mhatre, Nicole B. Kersting, Christopher S. Hulleman, Molly Kudym, Mary C. Murphy, Angela L. Duckworth, Gregory M. Walton, & Carol S. Dweck. (2021). Teacher Mindsets Help Explain Where a Growth Mindset Intervention Does and Doesn't Work. In press at Psychological Science. https://osf.io/tn6g4

`q2 · i?` · `causal · r2`

Numerical pattern shown in Figure 2 of the BCF posterior distributions. The authors suggest teachers already endorsing a very high growth mindset may encourage growth mindset behaviors in all students, including controls, potentially narrowing the treatment-control contrast.

> "Figure 2 shows that teachers' growth mindsets were related to higher treatment effect sizes in a linear fashion for most of the distribution, but there was no marginal increase in treatment effects when teachers endorsed a growth mindset to an even greater extent once they were already high on the scale"

## Discussion


## Related Claims
- [Treatment effect heterogeneity on math grades was about as large across teachers (47% of variation) as across schools (49%)](treatment-effect-heterogeneity-teachers-versus-schools.md) — related
