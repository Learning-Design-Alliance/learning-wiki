---
type: claim
title: During VR training, feedback modality has a large main effect on trajectory quality and crossed obstacles, with feedback groups outperforming the control group throughout
description: During VR training, feedback modality has a large main effect on trajectory quality and crossed obstacles, with feedback groups outperforming the control group throughout
id: feedback-modality-main-effect-training-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: flavien-lebrun-2025
    resource: "https://doi.org/10.1109/TVCG.2025.3549547"
    title: "Flavien Lebrun, Cassandre Simon, Assia Boukezzi, Samir Otmane, Amine Chellali. (2025). Mentor-Guided Learning in Immersive Virtual Environments: The Impact of Visual and Haptic Feedback on Skill Acquisition. IEEE Transactions on Visualization and Computer Graphics, 31 (5), pp.3547–3557. https://doi.org/10.1109/TVCG.2025.3549547"
    author: Flavien Lebrun, Cassandre Simon, Assia Boukezzi, Samir Otmane, Amine Chellali
    q: 3
    i: 3
    kind: causal
    rigour: 2
  - id: flavien-lebrun-2025-2
    resource: "https://doi.org/10.1109/TVCG.2025.3549547"
    title: "Flavien Lebrun, Cassandre Simon, Assia Boukezzi, Samir Otmane, Amine Chellali. (2025). Mentor-Guided Learning in Immersive Virtual Environments: The Impact of Visual and Haptic Feedback on Skill Acquisition. IEEE Transactions on Visualization and Computer Graphics, 31 (5), pp.3547–3557. https://doi.org/10.1109/TVCG.2025.3549547"
    author: Flavien Lebrun, Cassandre Simon, Assia Boukezzi, Samir Otmane, Amine Chellali
    q: 3
    i: 3
    kind: causal
    rigour: 1
---

# During VR training, feedback modality has a large main effect on trajectory quality and crossed obstacles, with feedback groups outperforming the control group throughout

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q3` · `i3` large
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` Feedback modality had a main effect on DTW trajectory quality during training (F(2,24)=9.06, p=.001, partial η²=.43), with both feedback groups closer to the reference trajectory than the control group. [→ Flavien Lebrun 2025](#flavien-lebrun-2025)
`q3 i3` Feedback modality had a main effect on the number of crossed obstacles during training (F(2,24)=5.73, p=.009, partial η²=.32), with the control group crossing obstacles significantly more often than either feedback group. [→ Flavien Lebrun 2025 (2)](#flavien-lebrun-2025-2)

## Evidence

### Flavien Lebrun 2025

Flavien Lebrun, Cassandre Simon, Assia Boukezzi, Samir Otmane, Amine Chellali. (2025). Mentor-Guided Learning in Immersive Virtual Environments: The Impact of Visual and Haptic Feedback on Skill Acquisition. IEEE Transactions on Visualization and Computer Graphics, 31 (5), pp.3547–3557. https://doi.org/10.1109/TVCG.2025.3549547

`q3 · i3` · `causal · r2`

10x3 mixed-design ANOVA on training-phase DTW scores of 27 participants; main effect of Feedback modality (partial η²=.43) and of Trial (partial η²=.12), with no significant Trial × Modality interaction.

> "The pairwise comparisons with Bonferroni correction show that the participants’ trajectories were significantly closer to the reference tra- jectories in the V-F (adjusted-p=.005) and the VH-F (adjusted-p=.003) groups than in the control group. No significant difference was observed between the V-F and the VH-F groups."

### Flavien Lebrun 2025 (2)

Flavien Lebrun, Cassandre Simon, Assia Boukezzi, Samir Otmane, Amine Chellali. (2025). Mentor-Guided Learning in Immersive Virtual Environments: The Impact of Visual and Haptic Feedback on Skill Acquisition. IEEE Transactions on Visualization and Computer Graphics, 31 (5), pp.3547–3557. https://doi.org/10.1109/TVCG.2025.3549547

`q3 · i3` · `causal · r1`

10x3 mixed-design ANOVA on training-phase crossed obstacles; main effect of Feedback modality (F(2,24)=5.73, p=.009, partial η²=.32) but no main effect of Trial and no interaction on this measure.

> "The pairwise comparisons with the Bonferroni correction show that the participants in the control group crossed the obstacles significantly more frequently than the participants in the V-F group (adjusted-p=.04) and the VH-F group (adjusted-p=.01)."

## Discussion


## Related Claims
- [Expert-provided augmented feedback (visual or visual-haptic) during VR training improves tool trajectory quality from pre-test to post-test significantly more than no feedback](expert-augmented-feedback-improves-vr-trajectory-learning.md) — related
- [Expert corrections decreased over ten VR training trials in both augmented-feedback groups](expert-corrections-decrease-over-training.md) — related
- [Adding haptic feedback to visual feedback does not significantly improve VR skill learning compared to visual feedback alone](haptic-adds-no-learning-benefit-over-visual.md) — related
- [The visual-haptic feedback group completed the VR task more slowly than the control and visual groups during training, a gap the authors trace mainly to a difference already present before training](visual-haptic-feedback-slows-completion.md) — related
