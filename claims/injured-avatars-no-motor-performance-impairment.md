---
type: claim
title: Embodied anatomical and injured avatars do not impair motor performance on a line-following task
description: Embodied anatomical and injured avatars do not impair motor performance on a line-following task
id: injured-avatars-no-motor-performance-impairment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2023
sources:
  - id: kleinbeck-2023
    resource: "https://doi.org/10.1109/TVCG.2023.3320224"
    title: "Kleinbeck, C., Schieber, H., Kreimeier, J., Martin-Gomez, A., Unberath, M., and Roth, D. (2023). Injured Avatars: The Impact of Embodied Anatomies and Virtual Injuries on Well-being and Performance. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2023.3320224"
    author: Kleinbeck, C., Schieber, H., Kreimeier, J., Martin-Gomez, A., Unberath, M., and Roth, D.
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Embodied anatomical and injured avatars do not impair motor performance on a line-following task

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Neither Avatar Type nor Injury had a significant multivariate effect on task duration, mean error, or deviation standard deviation, contradicting H4. [→ Kleinbeck 2023](#kleinbeck-2023)

## Evidence

### Kleinbeck 2023

Kleinbeck, C., Schieber, H., Kreimeier, J., Martin-Gomez, A., Unberath, M., and Roth, D. (2023). Injured Avatars: The Impact of Embodied Anatomies and Virtual Injuries on Well-being and Performance. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2023.3320224

`q3 · i?` · `causal · r2`

Two-way repeated-measures MANOVA on objective line-following measures (duration, mean error, SD of deviation) from the VR study; two outlier trials were removed. The printed effect sizes were η2p = .007 for avatar type, .069 for injury and .058 for the interaction; equivalence was not tested.

> "There was no statistically significant interaction effect between Avatar Type and Injury, F(3, 37) = .759, p = .524,Wilks′Λ = .942, η2p = .058. There also was no statistically significant main effect of Avatar Type, F(3, 37) = .087, p = .967,Wilks′Λ = .993, η2p = .007, or Injury, F(3, 37) = .912, p = .445,Wilks′Λ = .931, η2p = .069, on the dependent variables."

## Discussion
Problems in the article itself, found on checking this page against it: Some printed statistics do not agree with each other: the arousal and valence rows are swapped between Tables 1 and 2; F(1, 41) = .450 for body ownership is printed with p = .833 (it gives about .51); and F(1, 41) = 6.08 is printed with p < .001 (it gives about .02). None changes which results are significant.

## Related Claims
- [Virtual injuries on an embodied avatar do not negatively affect users' subjective vitality or affective valence](virtual-injuries-no-vitality-decrease.md) — related
- [Embodying a skeleton avatar or an injured avatar does not reduce virtual body ownership compared to a healthy human avatar](anatomical-injured-avatars-no-ownership-loss.md) — related
