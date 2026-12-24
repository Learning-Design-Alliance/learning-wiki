---
type: claim
title: Individualized Knowledge Tracing parameters fit student data significantly better and change mastery-learning practice decisions for many students
description: Individualized Knowledge Tracing parameters fit student data significantly better and change mastery-learning practice decisions for many students
id: individualized-kt-parameters-change-practice-decisions
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2012
recheck_by: 2015
sources:
  - id: kenneth-r-koedinger-2012
    resource: "http://learnlab.org/datashop"
    title: "Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper. (2012). New Potentials for Data-Driven Intelligent Tutoring System Development and Optimization. http://learnlab.org/datashop"
    author: Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Individualized Knowledge Tracing parameters fit student data significantly better and change mastery-learning practice decisions for many students

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Fitting Knowledge Tracing parameters per student gave significantly better fit than a generic model (p < 0.0001) and would substantially alter practice-opportunity decisions for over 20% of students. [→ Kenneth R. Koedinger 2012](#kenneth-r-koedinger-2012)

## Evidence

### Kenneth R. Koedinger 2012

Kenneth R. Koedinger, Emma Brunskill, Ryan S.J.d. Baker, Elizabeth A. McLaughlin, and John Stamper. (2012). New Potentials for Data-Driven Intelligent Tutoring System Development and Optimization. http://learnlab.org/datashop

`q2 · i?` · `associational · r2`

Retrospective policy evaluation on ASSISTments data from over 200 students compared generic versus individually fit KT parameters. The article reports "over 20% of students would be expected to be given at least twice as many expected practice opportunities" under the generic model, and a likelihood ratio test of p< 0.0001 favoring individual fit.

> "over 20% of students would be expected to be given at least twice as many expected practice opportunities if the generic model was used compared to if their individual parameters were used, and 17% of students would be at <= 60% probability of mastery (compared to the threshold of 95%) when the generic model would declare the students as having mastered the material."

## Studies bearing on this claim

<!-- synthesis:start -->
*Should a learner model be fitted to each learner rather than to the average learner?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **6 distinct studies** (3 design, 2 associational, 1 review), `q2`, 1 of 6 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| Kenneth R. Koedinger 2012 | q2 · associational · r2 | i? | this claim |
| [Eglington 2022](https://doi.org/10.1007/s40593-022-00296-0) | q2 · design · r2 | i? | [Learner models with population-level parameters systematically misestimate the trial of ma](population-parameters-systematic-mastery-error.md) (supports) |
| [Pardos 2010](https://doi.org/10.1007/978-3-642-13470-8_24) | q2 · design · r2 | i? | [A multi-skill prior strategy yielded lower prediction error in 33 of 42 problem sets](multi-skill-prior-strategy-best-prediction-error.md) (supports) |
| Corbett 1995 | q2 · associational · r2 | i3; i2 | [Incorporating individualized learning and performance parameter weights makes knowledge tr](kt-individualized-parameter-weights.md) (supports) |
| [Shuanghong Shen 2021](https://doi.org/10.48550/arxiv.2105.15106) | q2 · review · r2 | i? | [The survey reports, citing Lee and Brunskill, that individualized BKT in an intelligent tu](individualized-bkt-reduces-questions-needed-for-mastery.md) (supports) |
| [Philip I. Pavlik 2021](https://doi.org/10.1109/tlt.2021.3128569) | q2 · design · r2 | i? | [The propdec adaptive student feature is highly colinear with a student intercept, capturin](propdec-colinear-with-student-intercept.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [With simulated learners in a fraction tutor, Bayesian Knowledge Tracing assigns the fewest problems but sometimes stops too early, while three correct in a row assigns somewhat more than needed](simulated-students-evaluate-online-knowledge-tracing.md) — the general claim this finding bears on, with the studies behind it
- [The exponential functional form of the BKT Markov chain calls into question the popular practice of fitting that model form to student data](bkt-hmm-exponential-form-questions-fitting-practice.md) — related
- [The HMM form of BKT, solved analytically, is a three-parameter exponential in opportunity number](bkt-hmm-form-is-three-parameter-exponential.md) — related
- [The identifiability problem of the BKT HMM arises because combinations of P(G) and P(L0) with the same product A give identical functional forms](bkt-identifiability-explained-by-parameter-a.md) — related
- [Standard knowledge tracing models in use do not allow individual learning rates or individualized initial knowledge](standard-knowledge-tracing-lacks-individualization.md) — related
- [Incorporating individualized learning and performance parameter weights makes knowledge tracing sensitive to residual individual differences after nominal mastery](kt-individualized-parameter-weights.md) — related
- [Allowing knowledge-tracing learning and performance parameters to vary across rules substantially improves fit to tutor performance data](kt-per-rule-parameter-fit.md) — related
- [Fitting knowledge-tracing parameters per KC indicated 58% of practices and 31% of exercise questions occurred after students had reached mastery](post-mastery-practice-58-percent-of-practices.md) — related
