---
type: claim
title: The haptic-feedback group showed a steeper learning slope in completion time across VR training sessions, despite remaining slower overall
description: The haptic-feedback group showed a steeper learning slope in completion time across VR training sessions, despite remaining slower overall
id: haptic-group-steeper-learning-slope-completion-time
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: cherif-2026
    resource: "https://doi.org/10.1007/s11042-026-21703-x"
    title: "Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x"
    author: "Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S."
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
  - id: cherif-2026-2
    resource: "https://doi.org/10.1007/s11042-026-21703-x"
    title: "Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x"
    author: "Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# The haptic-feedback group showed a steeper learning slope in completion time across VR training sessions, despite remaining slower overall

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` In the primary linear mixed-effects model of log-transformed completion time, the Group × Session interaction was significant, indicating a steeper learning slope for the HC group. [→ Cherif 2026](#cherif-2026)
`q3 i?` Model-based predictions showed the HC group reducing completion time from about 111.5 s at Session 1 to 51.4 s at Session 9 (54% reduction) versus 52.6 s to 30.4 s (42% reduction) for the NC group. [→ Cherif 2026 (2)](#cherif-2026-2)

## Evidence

### Cherif 2026

Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x

`q3 · i?` · `causal · r?`

Primary analysis: linear mixed-effects model of log-transformed completion time with Group, log(Session), and their interaction as fixed effects and random intercepts and slopes, fitted with REML; "The model included 16 participants and 144 observations".

> "Critically, the Group × Session interaction was significant (p<.01), indicating that the HC group exhib- ited a steeper learning slope."

### Cherif 2026 (2)

Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x

`q3 · i?` · `causal · r2`

Descriptive model-based predictions from the LMM learning curves, which the article says display a power-law pattern. These are descriptive percentages, not tested effect sizes.

> "Model-based predictions showed that HC participants reduced their completion time from approximately 111.5 s at Session 1 to 51.4 s at Session 9 (a 54% reduction). NC participants improved from approximately 52.6 s to 30.4 s, corresponding to a 42% reduction."

## Discussion


## Related Claims
- [The haptic-feedback group showed a larger reduction in errors across VR training sessions than the no-haptic group](haptic-group-steeper-error-reduction.md) — related
- [Novices training in VR without haptic feedback outperform the haptic-feedback group on completion time across all nine training sessions on the bimanual Ring Transfer task](vr-training-nc-outperforms-hc-all-sessions.md) — related
- [The visual-haptic feedback group completed the VR task more slowly than the control and visual groups during training, a gap the authors trace mainly to a difference already present before training](visual-haptic-feedback-slows-completion.md) — related
- [Participants trained under AR guidance acquired correct welding skills more rapidly, with a significantly steeper learning curve](ar-steeper-learning-curve.md) — related
- [Haptic feedback produced no measurable advantage over no-haptic training in transfer to the physical task, and physical-setup error rates showed no significant effects](no-hc-nc-transfer-difference.md) — related
