---
type: claim
title: "Growth mindset predicts slightly lower mathematics anxiety once other factors are held constant (partial r = −0.06), despite a near-zero bivariate correlation"
description: "Growth mindset predicts slightly lower mathematics anxiety once other factors are held constant (partial r = −0.06), despite a near-zero bivariate correlation"
id: growth-mindset-conditional-association-math-anxiety
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: allohibi-o-2026
    title: Allohibi O 2026
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# Growth mindset predicts slightly lower mathematics anxiety once other factors are held constant (partial r = −0.06), despite a near-zero bivariate correlation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Growth mindset was essentially uncorrelated with anxiety bivariately (r = −0.011) yet ranked fifth in conditional importance with a consistently negative direction; the partial correlation was small (r = −0.06). [→ Allohibi O 2026](#allohibi-o-2026)

## Evidence

### Allohibi O 2026

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

SHAP global importance and direction analysis of the XGBoost model on the test set: the article reports the bivariate "r = −0.011" versus fifth-ranked conditional importance, plus a partial correlation of r = −0.06 (n = 44,565) controlling for the leading predictors, confirming a modest suppression component.

> "Growth mindset was essentially uncorrelated with anxiety bivariately (r = −0.011) yet ranked fifth in conditional importance with a consistently negative (anxiety-reducing) direction."

## Discussion
Problems in the article itself, found on checking this page against it: The text says the top three predictors carry more weight than the next twelve combined, but Table 4's mean |SHAP| values sum to 0.436 for the three and 0.557 for the twelve.

## Related Claims
- [Bivariate correlations between math scores and growth mindsets were modest across countries and weaker than those with socioeconomic status](modest-mindset-math-correlations.md) — related
- [Mathematics self-efficacy, effort and persistence, and reasoning self-efficacy are the leading conditional predictors of mathematics anxiety, outweighing structural and demographic variables](self-efficacy-dominant-predictor-math-anxiety-mena.md) — related
