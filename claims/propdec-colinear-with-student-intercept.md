---
type: claim
title: The propdec adaptive student feature is highly colinear with a student intercept, capturing student individual differences without student parameters
description: The propdec adaptive student feature is highly colinear with a student intercept, capturing student individual differences without student parameters
id: propdec-colinear-with-student-intercept
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2021
recheck_by: 2024
sources:
  - id: philip-i-pavlik-2021
    resource: "https://doi.org/10.1109/TLT.2021.3128569"
    title: "Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569"
    author: Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The propdec adaptive student feature is highly colinear with a student intercept, capturing student individual differences without student parameters

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Combining the intercept and propdec features provided little additional benefit, suggesting propdec is highly colinear with the intercept as a representation of student differences. [→ Philip I. Pavlik 2021](#philip-i-pavlik-2021)

## Evidence

### Philip I. Pavlik 2021

Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569

`q2 · i?` · `design · r2`

Initial comparison of nine student-variance-only models (Table IV, McFadden's R2) evaluating adaptive methods against fixed and random intercepts across the datasets. The article reports the fits of intercept-based and adaptive measures were similar and "the propdec feature is highly colinear with the intercept".

> "The sixth model shows how little additional beneﬁt is provided by combining the intercept and the propdec features, suggesting that the propdec feature is highly colinear with the intercept."

## Discussion

## Related Claims

- [Individualized Knowledge Tracing parameters fit student data significantly better and change mastery-learning practice decisions for many students](individualized-kt-parameters-change-practice-decisions.md) — the general claim this finding bears on, with the studies behind it
- [Ablation study: removing any component lowers evaluation AUC, and removing all additional features yields the lowest public and private AUCs](ablation-all-features-maximize-auc.md) — related
- [Self-management and self-efficacy show highly collinear growth during middle school, with slopes correlated .95 and intercepts .74](sel-growth-construct-collinearity.md) — related
