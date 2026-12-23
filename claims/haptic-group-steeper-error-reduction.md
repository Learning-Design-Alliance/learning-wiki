---
type: claim
title: The haptic-feedback group showed a larger reduction in errors across VR training sessions than the no-haptic group
description: The haptic-feedback group showed a larger reduction in errors across VR training sessions than the no-haptic group
id: haptic-group-steeper-error-reduction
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
    i: 3
    kind: causal
    rigour: 2
  - id: cherif-2026-2
    resource: "https://doi.org/10.1007/s11042-026-21703-x"
    title: "Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x"
    author: "Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# The haptic-feedback group showed a larger reduction in errors across VR training sessions than the no-haptic group

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` The training-session × group interaction on error number in the VR training ANOVA was significant (partial η2 = 0.22), with HC improving 72% versus 31% for NC from first to last session. [→ Cherif 2026](#cherif-2026)
`q3 i?` In the generalized linear mixed-effects model of errors, the log(Session) × Group interaction was significant, with HC participants showing a steeper reduction in errors across training. [→ Cherif 2026 (2)](#cherif-2026-2)

## Evidence

### Cherif 2026

Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x

`q3 · i3` · `causal · r2`

Two-way mixed-design ANOVA of errors across the nine VR training sessions (HC vs NC), with Greenhouse–Geisser correction. The article reports "partial η2 = 0.22" for the interaction and improvement of 72% (HC) versus 31% (NC).

> "there was a significant interaction between the training session and the group (F(1.70,23.80) = 4.11, p=.035, partial η2 = 0.22) indicating that the change in the errors number over time differed between the two groups"

### Cherif 2026 (2)

Cherif, I., Chellali, A., Babahenini, M. C., & Otmane, S. (2026). The role of haptic feedback in acquiring, retaining, and transferring basic technical skills in VR simulators. Multimedia Tools and Applications. https://doi.org/10.1007/s11042-026-21703-x

`q3 · i?` · `causal · r2`

Complementary generalized linear mixed-effects model (GLMM) of log-transformed error number with Group, log(Session), and their interaction as fixed effects; the article also notes the NC group's overall error advantage only approached conventional significance (p = .065).

> "Notably, the log(Session) × Group interaction was significant (p<.05), indicating that HC participants tended to exhibit a steeper reduction in errors across training."

## Discussion


## Related Claims
- [On the physical task, the change in error number over the three test sessions did not differ between groups, and no main effects were significant](physical-errors-null-result.md) — related
- [Novices training in VR without haptic feedback outperform the haptic-feedback group on completion time across all nine training sessions on the bimanual Ring Transfer task](vr-training-nc-outperforms-hc-all-sessions.md) — related
- [The haptic-feedback group showed a steeper learning slope in completion time across VR training sessions, despite remaining slower overall](haptic-group-steeper-learning-slope-completion-time.md) — related
- [Haptic feedback produced no measurable advantage over no-haptic training in transfer to the physical task, and physical-setup error rates showed no significant effects](no-hc-nc-transfer-difference.md) — related
