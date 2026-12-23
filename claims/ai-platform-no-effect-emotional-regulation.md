---
type: claim
title: AI-powered remote learning showed no statistically significant effect on emotional regulation
description: AI-powered remote learning showed no statistically significant effect on emotional regulation
id: ai-platform-no-effect-emotional-regulation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: mao-m-2026
    title: Mao M 2026
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: mao-m-2026-2
    title: Mao M 2026 (2)
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# AI-powered remote learning showed no statistically significant effect on emotional regulation

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Mao M 2026: the intervention came bundled with another change · Mao M 2026 (2): the intervention came bundled with another change (read from the study by two models, 2026-12-23)

## Subclaims
`q3 i?` Between-group difference in emotional regulation was not statistically significant. [→ Mao M 2026](#mao-m-2026)
`q3 i?` Regression coefficient for emotional regulation did not reach significance. [→ Mao M 2026 (2)](#mao-m-2026-2)

## Evidence

### Mao M 2026

Mao M, Zhu S, Leng X and Qin Q (2026) AI-enabled remote learning: promoting educational equity and mental health sustainability in resource-scarce contexts. Front. Psychol. 17:1705646. https://doi.org/10.3389/fpsyg.2026.1705646

`q3 · i?` · `causal · r2`

Independent-samples t-test in the RCT. Emotional regulation means were "M = 4.57 vs. M = 4.48" with "p = 0.263"; no effect size was printed, so the null is not evidence of equivalence.

> "In contrast, no statistically significant difference was observed between the two groups in emotional regulation (M = 4.57 vs. M = 4.48, p = 0.263)."

### Mao M 2026 (2)

Mao M, Zhu S, Leng X and Qin Q (2026) AI-enabled remote learning: promoting educational equity and mental health sustainability in resource-scarce contexts. Front. Psychol. 17:1705646. https://doi.org/10.3389/fpsyg.2026.1705646

`q3 · i?` · `causal · r2`

Regression model controlling for gender. The emotional-regulation coefficient was "β = 0.221, p = 0.308", not significant; the SEM path (0.05099, p = 0.2838) was likewise not significant.

> "although the estimated coefficient for emotional regulation was positive, the effect did not reach statistical significance (β = 0.221, p = 0.308)"

## Discussion
Problems in the article itself, found on checking this page against it: Printed statistics cannot all be right. Table 7's urban and rural means are impossible given Table 8's subgroup means and sizes (urban academic score works out at about 77.9, not 87.92; rural 72.4, not 63.01). The mediation text and Table 10 give different coefficients (a = 0.528 vs 6.850; total effect -1.584 vs -3.370; ab = 0.047 vs 0.100), the anxiety effect is -3.378 in the regression and -1.557 in the SEM, and the follow-up academic means (25.5, 30.8) are not on the post-test scale (minimum 45).

## Related Claims
- [The AI intervention's effects on learning motivation and emotional regulation varied by urban–rural context, while academic, anxiety and depression effects held in both](ai-intervention-contextual-variability-stratified.md) — related
- After the intervention, urban students outperformed rural students academically and reported lower anxiety and depression, but emotional regulation did not differ — related
- [A subset of students in an AI remote learning trial scored higher on academic performance, emotional regulation and learning motivation four weeks after the programme than at its end](four-week-follow-up-sustainability.md) — related
- [AI-powered remote learning significantly reduced anxiety among students in resource-scarce contexts](ai-platform-reduced-anxiety.md) — related
- [AI-powered remote learning significantly reduced depression among students in resource-scarce contexts](ai-platform-reduced-depression.md) — related
