---
type: claim
title: Users feel more control over a skeleton avatar than a human avatar in full-body-tracked VR
description: Users feel more control over a skeleton avatar than a human avatar in full-body-tracked VR
id: skeleton-avatar-higher-control-subscale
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
    i: 3
    kind: causal
    rigour: 2
---

# Users feel more control over a skeleton avatar than a human avatar in full-body-tracked VR

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i3` large
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` The Control subscale of the VEQ was significantly higher for the skeleton avatar than the human avatar. [→ Kleinbeck 2023](#kleinbeck-2023)

## Evidence

### Kleinbeck 2023

Kleinbeck, C., Schieber, H., Kreimeier, J., Martin-Gomez, A., Unberath, M., and Roth, D. (2023). Injured Avatars: The Impact of Embodied Anatomies and Virtual Injuries on Well-being and Performance. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2023.3320224

`q3 · i3` · `causal · r2`

Repeated-measures ANOVA (Table 1): Control M = 5.65 (human) vs 5.93 (skeleton), F = 7.92, p = .007, η2p = .162. The authors attribute this to participants being more sensitive to IK inaccuracies on a familiar human avatar.

> "Interestingly, we found a significant effect of Avatar Type on the Control subscale of the VEQ, which measures how much control the user feels over their virtual body. The skeleton avatar scored higher on this subscale than the human avatar."

## Discussion
Problems in the article itself, found on checking this page against it: Some printed statistics do not agree with each other: the arousal and valence rows are swapped between Tables 1 and 2; F(1, 41) = .450 for body ownership is printed with p = .833 (it gives about .51); and F(1, 41) = 6.08 is printed with p < .001 (it gives about .02). None changes which results are significant.

## Related Claims
- [Embodying a skeleton avatar or an injured avatar does not reduce virtual body ownership compared to a healthy human avatar](anatomical-injured-avatars-no-ownership-loss.md) — related
- [Eeriness from anatomical or injured avatars is not correlated with virtual body ownership](eeriness-ownership-no-correlation.md) — related
- [Anatomical skeleton avatars and visible virtual injuries each significantly increase users' feelings of eeriness in VR](anatomical-injured-avatars-increase-eeriness.md) — related
- [The eeriness increase from anatomical and injured avatars was significant only for participants self-identifying as European](ethnicity-moderates-avatar-eeriness.md) — related
