---
type: claim
title: "Fitting knowledge-tracing parameters per KC indicated 58% of practices and 31% of exercise questions occurred after students had reached mastery"
description: "Fitting knowledge-tracing parameters per KC indicated 58% of practices and 31% of exercise questions occurred after students had reached mastery"
id: post-mastery-practice-58-percent-of-practices
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: moderate
newest_evidence: 2007
recheck_by: 2010
sources:
  - id: cen-et-al-2007
    resource: "http://www.learnlab.org/technologies/datashop"
    title: "Hao CEN, Kenneth KOEDINGER, Brian JUNKER. (2007). Is Over Practice Necessary? – Improving Learning Efficiency with the Cognitive Tutor through Educational Data Mining. http://www.learnlab.org/technologies/datashop"
    author: Hao CEN, Kenneth KOEDINGER, Brian JUNKER
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: cen-et-al-2007-2
    resource: "http://www.learnlab.org/technologies/datashop"
    title: "Hao CEN, Kenneth KOEDINGER, Brian JUNKER. (2007). Is Over Practice Necessary? – Improving Learning Efficiency with the Cognitive Tutor through Educational Data Mining. http://www.learnlab.org/technologies/datashop"
    author: Hao CEN, Kenneth KOEDINGER, Brian JUNKER
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Fitting knowledge-tracing parameters per KC indicated 58% of practices and 31% of exercise questions occurred after students had reached mastery

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly
> **Design limits** · Cen et al. 2007: no comparison group · Cen et al. 2007 (2): no comparison group (read from the study by two models, 2026-12-12)

## Subclaims
`q2 i?` With per-KC fitted parameters, 58% of 4102 practices and 31% of 636 exercise questions were done after students had reached mastery. [→ Cen et al. 2007](#cen-et-al-2007)
`q2 i?` 119 more practices were needed for all students to master the under-practiced KCs. [→ Cen et al. 2007 (2)](#cen-et-al-2007-2)

## Evidence

### Cen et al. 2007

Hao CEN, Kenneth KOEDINGER, Brian JUNKER. (2007). Is Over Practice Necessary? – Improving Learning Efficiency with the Cognitive Tutor through Educational Data Mining. http://www.learnlab.org/technologies/datashop

`q2 · i?` · `causal · r2`

The four knowledge-tracing parameters were fit for each KC from student log data and used to estimate practice amounts in the same 1997 dataset: "58% out of 4102 practices and 31% of 636 exercise questions were done after" mastery.

> "We found that 58% out of 4102 practices and 31% of 636 exercise questions were done after the students had reached mastery."

### Cen et al. 2007 (2)

Hao CEN, Kenneth KOEDINGER, Brian JUNKER. (2007). Is Over Practice Necessary? – Improving Learning Efficiency with the Cognitive Tutor through Educational Data Mining. http://www.learnlab.org/technologies/datashop

`q2 · i?` · `causal · r2`

The same parameter-fitting analysis of the 1997 tutor log data applied to under-practiced KCs; the article reports "119 more practices were needed for all students to master those under-practiced KCs".

> "On the other hand, 119 more practices were needed for all students to master those under-practiced KCs."

## Discussion

## Related Claims

- [With simulated learners in a fraction tutor, Bayesian Knowledge Tracing assigns the fewest problems but sometimes stops too early, while three correct in a row assigns somewhat more than needed](simulated-students-evaluate-online-knowledge-tracing.md) — the general claim this finding bears on, with the studies behind it
- [LFA analysis of 1997 Cognitive Tutor log data identified over-practiced easy KCs and under-practiced difficult KCs](lfa-identified-over-and-under-practiced-kcs.md) — related
- [Individualized Knowledge Tracing parameters fit student data significantly better and change mastery-learning practice decisions for many students](individualized-kt-parameters-change-practice-decisions.md) — related
- [Allowing knowledge-tracing learning and performance parameters to vary across rules substantially improves fit to tutor performance data](kt-per-rule-parameter-fit.md) — related
- [Learner models with population-level parameters systematically misestimate the trial of mastery for most students whose learning rates vary](population-parameters-systematic-mastery-error.md) — related
- [Knowledge-tracing mastery decisions are more equitable than fixed practice but can still under-serve some students when the learner model is fit to the aggregate population or makes wrong assumptions](knowledge-tracing-equity-depends-on-model-accuracy.md) — related
- [Standard knowledge tracing models in use do not allow individual learning rates or individualized initial knowledge](standard-knowledge-tracing-lacks-individualization.md) — related
