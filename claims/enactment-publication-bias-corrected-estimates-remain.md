---
type: claim
title: The enactment literature shows funnel-plot asymmetry consistent with publication bias, but bias-corrected estimates remain robust and positive
description: The enactment literature shows funnel-plot asymmetry consistent with publication bias, but bias-corrected estimates remain robust and positive
id: enactment-publication-bias-corrected-estimates-remain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-02
evidence_strength: moderate
sources:
  - id: egger-sandwich
    title: egger-sandwich
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: 2
  - id: bias-corrected
    title: bias-corrected
    q: 3
    i: 2
    kind: quant-synthesis
    rigour: 3
---

# The enactment literature shows funnel-plot asymmetry consistent with publication bias, but bias-corrected estimates remain robust and positive

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 quant-synthesis `r2`–`r3` · `q3` · `i2` medium
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Egger Sandwich regression indicates funnel plot asymmetry (B = 1.11, p < .001). [→ egger-sandwich](#egger-sandwich)
`q3 i2` Under an average-publication-bias correction, the pooled effect attenuates to g = 0.60 (VT-only g = 0.84) but remains significant. [→ bias-corrected](#bias-corrected)

## Evidence

### egger-sandwich

Roberts, B.R.T., MacLeod, C.M., & Fernandes, M.A. (in press, 2022). The enactment effect: An integrative review of behavioural, neuroimaging, and patient studies. Psychological Bulletin. https://doi.org/10.1037/bul0000360

`q3 · i?` · `quant-synthesis · r2`

Cluster-robust Egger Sandwich regression (Rodgers & Pustejovsky, 2021) on the behavioral meta-analytic dataset, accompanied by significance funnel plots showing more affirmative than non-affirmative effect sizes. No effect size is printed for the asymmetry itself.

> "The result was significant, B = 1.11, SE = 0.30, p < .001, suggesting funnel plot asymmetry that could indicate publication bias."

### bias-corrected

Roberts, B.R.T., MacLeod, C.M., & Fernandes, M.A. (in press, 2022). The enactment effect: An integrative review of behavioural, neuroimaging, and patient studies. Psychological Bulletin. https://doi.org/10.1037/bul0000360

`q3 · i2` · `quant-synthesis · r3`

Publication-bias-corrected meta-regression assuming average bias severity (η = 4.7, per Mathur & VanderWeele). Estimates were "sharply attenuated" yet remained significant, and sensitivity plots showed point estimates "do not reach zero" even under extreme bias (η = 200).

> "The resulting overall pooled effect size estimate was sharply attenuated, g = 0.60, p < .001, 95% CI [0.50, 0.70], as was the VT-only pooled effect size estimate, g = 0.84, p < .001, 95% CI [0.70, 0.97]."

## Discussion

## Related Claims

- [Publication-bias adjustment via limit meta-analysis lowers the overall STEM benchmarks to 0.14, 0.32, and 0.59](stem-benchmarks-publication-bias-adjusted.md) — the general claim this finding bears on, with the studies behind it
- [Publication bias could not be ruled out in the pooled teacher-student SEC estimate, though the association persisted across sensitivity analyses](sec-pooled-estimate-publication-bias-caution.md) — related
- [Publication bias is present in the embodied vocabulary learning literature, suggesting pooled effects may overestimate the true benefit](publication-bias-embodied-vocabulary-meta-analysis.md) — related
- [Funnel-plot asymmetry ran contrary to small-study effects because larger-sample studies reported larger effect sizes, likely reflecting longer training programs](funnel-asymmetry-contrary-to-small-study-effects.md) — related
- [Publication bias is present in the blended-learning effect-size literature this meta-analysis pools](publication-bias-present-blended-learning-meta-analysis.md) — related
- [Publication bias is present in the blended-versus-traditional outcomes literature, with positive results over-published](publication-bias-blended-outcomes.md) — related
- [The VLR effect size dataset is robust to publication bias and insensitive to changes in data quantity](vlr-effect-size-robust-publication-bias.md) — related
