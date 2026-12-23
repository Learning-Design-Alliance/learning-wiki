---
type: claim
title: "The association between provinces' medical staff deployment and students' professional identity persisted after controlling for provincial GDP and pandemic severity"
description: "The association between provinces' medical staff deployment and students' professional identity persisted after controlling for provincial GDP and pandemic severity"
id: prosocial-modelling-effect-robust-to-gdp-and-pandemic-severity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: dan-wang-2025
    resource: "https://doi.org/10.1186/s12909-025-07035-8"
    title: "Dan Wang, Di Wang, Zehua Shi, Hongbin Wu. (2025). The effect of prosocial modelling on medical students' professional identity in China: a PSM-DID analysis. BMC Medical Education. https://doi.org/10.1186/s12909-025-07035-8"
    author: Dan Wang, Di Wang, Zehua Shi, Hongbin Wu
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# The association between provinces' medical staff deployment and students' professional identity persisted after controlling for provincial GDP and pandemic severity

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Dan Wang 2025: the intervention came bundled with another change; groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q3 i?` After adding provincial GDP and cumulative confirmed cases interacted with period, log medical personnel numbers remained positively associated with professional identity (β = 0.067, p < 0.001). [→ Dan Wang 2025](#dan-wang-2025)

## Evidence

### Dan Wang 2025

Dan Wang, Di Wang, Zehua Shi, Hongbin Wu. (2025). The effect of prosocial modelling on medical students' professional identity in China: a PSM-DID analysis. BMC Medical Education. https://doi.org/10.1186/s12909-025-07035-8

`q3 · i?` · `causal · r2`

Columns (3)-(4) of Table 2 add provincial GDP and cumulative cases as of 20 March 2020 interacted with period fixed effects to isolate prosocial modelling effects. The coefficient on log personnel falls from 0.087 to 0.067 (p < 0.001), which the article reads as "6.7%" per 1% more personnel; no standardised effect size is printed.

> "after we added the cumulative number of confirmed cases into the model, a 1% increase in the number of medical personnel increased the professional identity of medical students by an average of 6.7% (p < 0.001)."

## Discussion
Problems in the article itself, found on checking this page against it: The article reads coefficients on log personnel (0.087, 0.067) as an 8.7% and 6.7% rise per 1% more personnel; on its own equation the change is about a hundredth of that.

## Related Claims
- [Provincial professional-identity scores correlated with deployment counts only after the pandemic](professional-identity-deployment-correlation-post-pandemic-only.md) — related
- [Medical students' endorsement of doctor as their ideal career rose more after the COVID-19 outbreak in provinces that sent more medical staff to Hubei](prosocial-modelling-increased-medical-student-professional-identity.md) — related
- A randomised-deployment counterfactual test found no association, supporting the plausibility of the prosocial modelling interpretation — related
- [Among medical students under economic pressure, staff deployment was significantly associated with professional identity only for those in the bottom half academically; subgroup differences were not tested](prosocial-modelling-larger-effect-economically-pressured-students.md) — related
- [Among medical students under economic pressure, staff deployment was significantly associated with professional identity for those unsure in high school about becoming doctors, not for those who were certain](prosocial-modelling-larger-effect-initially-undecided-students.md) — a narrower finding that bears on this claim
