---
type: claim
title: Voluntary Labster simulation participation predicted higher final grades among first-year Psychology students after controlling for baseline performance
description: Voluntary Labster simulation participation predicted higher final grades among first-year Psychology students after controlling for baseline performance
id: labster-predicts-higher-final-grades-psychology
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: carrasco-cm-2025
    title: Carrasco CM 2025
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Voluntary Labster simulation participation predicted higher final grades among first-year Psychology students after controlling for baseline performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Carrasco CM 2025: the intervention came bundled with another change (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` In a quasi-experimental design with self-selected participation, participation in the Labster intervention was a significant predictor of final exam performance (β = 0.3891, p = 0.0053) after adjusting for baseline grades. [→ Carrasco CM 2025](#carrasco-cm-2025)

## Evidence

### Carrasco CM 2025

Carrasco CM, Cabezas F, Contreras FA, Aracena C, Laroze L and Figueroa P (2025) Enhancing learning: impact of virtual reality simulations on academic performance and perception in biological sciences in psychology students. Front. Educ. 10:1587639. https://doi.org/10.3389/feduc.2025.1587639

`q2 · i?` · `causal · r1`

Multiple linear regression on final exam scores (sample of 315; the degrees of freedom imply about 306 analysed) with baseline grades (cat_1, ej_1, ta_1) and group membership as predictors; the model was significant [F(4, 301) = 21.95, p < 0.0001] with "an adjusted R2 of 0.216". The article describes its β values as standardized but prints no standardized mean difference; the groups were self-selected and differed on all three baseline measures.

> "Within the model, group membership (experimental group) acted as a signiﬁcant predictor of ﬁnal performance (β = 0.3891, p = 0.0053), indicating that participation in the educational intervention was associated with improved academic performance, even after adjusting for initial differences."

## Discussion
Problems in the article itself, found on checking this page against it: The Kruskal-Wallis result cannot be right as printed: H = 12.347 with two groups gives p of about 0.0004, not 0.00004. The results also describe the baseline covariate ta_1 as the average of two Labster activities, which contradicts the methods.

## Related Claims
- [No significant difference in academic performance between students who used Labster A and those who used Labster B](labster-a-b-equivalent-performance.md) — related
- [Psychology students who chose to use Labster rose more from the first to the final exam than classmates who did not](labster-greater-learning-gain-control.md) — related
- Labster users rated the platform positively on usability, academic relevance, and motivation/satisfaction in an 11-item survey — related
- [Students who returned the optional multiple-choice homework gained 0.13 points between level test and final grade, while non-participants lost 0.02](sst-homework-participants-gain-013-nonparticipants-002.md) — related
