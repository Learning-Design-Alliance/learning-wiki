---
type: claim
title: "Value-added estimates that do not control for time-varying student-year shocks overstate the effect of absences by roughly 50–60%"
description: "Value-added estimates that do not control for time-varying student-year shocks overstate the effect of absences by roughly 50–60%"
id: naive-absence-estimates-biased-upward-student-year-shocks
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2021
recheck_by: 2024
sources:
  - id: liu-et-al-2021
    resource: "https://doi.org/10.1016/j.jpubeco.2021.104441"
    title: "Jing Liu, Monica Lee, Seth Gershenson. (2021). The short- and long-run impacts of secondary school absences. Journal of Public Economics 199. https://doi.org/10.1016/j.jpubeco.2021.104441"
    author: Jing Liu, Monica Lee, Seth Gershenson
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Value-added estimates that do not control for time-varying student-year shocks overstate the effect of absences by roughly 50–60%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adding the total-absence proxy cuts the math absence coefficient roughly in half (from −0.08 to about −0.04 per ten absences), and reduces the ELA estimate by about 33%. [→ Liu et al. 2021](#liu-et-al-2021)

## Evidence

### Liu et al. 2021

Jing Liu, Monica Lee, Seth Gershenson. (2021). The short- and long-run impacts of secondary school absences. Journal of Public Economics 199. https://doi.org/10.1016/j.jpubeco.2021.104441

`q2 · i?` · `causal · r2`

Regression comparison in Table 3 between a standard value-added model and the preferred proxy model on the same district data. The article reports proxying for unobserved student-year shocks "cuts the point estimate on math in half", and that conditioning on the proxy reduces the ELA estimate by about 33%.

> "Doing so cuts the point estimate on math in half, suggesting that the causal effect of ten math absences is about 4% of a test-score SD."

## Discussion


## Related Claims
- [Subject-specific absences reduce math and ELA course grades by roughly 17–18% of a standard deviation per ten absences](absences-reduce-course-grades-almost-20-percent-sd.md) — related
- [Ten class absences in middle and high school reduce math and ELA state test scores by about 3–4% of a test-score standard deviation](ten-absences-reduce-secondary-test-scores-3-4-percent-sd.md) — related
- [Controlling for unobserved family heterogeneity via family fixed effects makes the negative absences-achievement relationship stronger, indicating baseline models underestimate the detriment of missing school](family-fixed-effects-strengthen-absence-achievement-relationship.md) — reports the opposite
