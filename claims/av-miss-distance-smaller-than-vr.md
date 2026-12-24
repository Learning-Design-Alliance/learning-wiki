---
type: claim
title: Mean absolute miss distance is smaller in AV than in VR putting (VR/AV ratio = 1.29)
description: Mean absolute miss distance is smaller in AV than in VR putting (VR/AV ratio = 1.29)
id: av-miss-distance-smaller-than-vr
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: felix-steiner-2022
    resource: "https://doi.org/10.1109/tvcg.2026.3679107"
    title: "Steiner, F., Li, K., Räthel, F., & Steinicke, F. (2026). Mixed Reality Golf Putting: A Comparative Analysis of Golf Putting Performance in Real, Virtual, and Augmented Virtuality Environments. *IEEE Transactions on Visualization and Computer Graphics*, 32(5), 3455-3464. https://doi.org/10.1109/tvcg.2026.3679107"
    author: "Steiner, F., Li, K., Räthel, F., & Steinicke, F."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Mean absolute miss distance is smaller in AV than in VR putting (VR/AV ratio = 1.29)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` A Tweedie GLMM on 709 virtual-simulation putts from 36 participants found significantly higher miss distances in VR than AV (ratio 1.29, Holm-adjusted p = 0.0024). [→ Felix Steiner 2022](#felix-steiner-2022)

## Evidence

### Felix Steiner 2022

Steiner, F., Li, K., Räthel, F., & Steinicke, F. (2026). Mixed Reality Golf Putting: A Comparative Analysis of Golf Putting Performance in Real, Virtual, and Augmented Virtuality Environments. *IEEE Transactions on Visualization and Computer Graphics*, 32(5), 3455-3464. https://doi.org/10.1109/tvcg.2026.3679107

`q3 · i?` · `causal · r2`

Tweedie log-link GLMM fitted on unaggregated virtual miss-distance data (N = 36 participants, 709 putts after removing 11 outliers), with condition, putting skill, and golf training frequency fixed effects. Marginal miss distances were VR = 0.39 m and AV = 0.30 m; the ratio of 1.29 "indicat[ed] higher miss distances in VR".

> "Post hoc EMMs on the response scale (geometric means under the log link) yielded a VR vs. AV miss distance ratio of 1.29 (95% CI [1.09, 1.52], Holm-adjusted p = 0.0024), indicating higher miss distances in VR"

## Discussion


## Related Claims
- [Putt holed percentage is lower in VR than in both real-world and AV putting, while RW and AV do not differ significantly](av-holed-percentage-exceeds-vr-golf-putting.md) — related
- [Participants perceive AV putting as more realistic than VR and rank RW first, AV second, and VR last in preference](av-higher-perceived-realism-and-preference.md) — related
- [VR putting is rated more mentally demanding than real-world and AV putting, but total perceived task load does not differ significantly](vr-higher-task-load-nasa-tlx-putting.md) — related
