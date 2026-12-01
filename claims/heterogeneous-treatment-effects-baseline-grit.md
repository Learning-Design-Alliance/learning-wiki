---
type: claim
title: "Treatment effects were heterogeneous: rewarding effort was more effective for participants with higher baseline effort preference, and possibly lower grit"
description: "Treatment effects were heterogeneous: rewarding effort was more effective for participants with higher baseline effort preference, and possibly lower grit"
id: heterogeneous-treatment-effects-baseline-grit
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
newest_evidence: 2024
sources:
  - id: lin-et-al-2024
    resource: "https://www.nature.com/nathumbehav/"
    title: "Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht. (2024). An experimental manipulation of the value of effort. Nature Human Behaviour. https://www.nature.com/nathumbehav/"
    author: Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht
    q: 2
    i: 3
    kind: causal
    rigour: 2
  - id: lin-et-al-2024-2
    resource: "https://www.nature.com/nathumbehav/"
    title: "Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht. (2024). An experimental manipulation of the value of effort. Nature Human Behaviour. https://www.nature.com/nathumbehav/"
    author: Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Treatment effects were heterogeneous: rewarding effort was more effective for participants with higher baseline effort preference, and possibly lower grit

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2` · `i3` large
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i3` The effort-versus-performance condition effect on post-training inhibition trials was stronger for participants with higher pre-training baseline effort preference (d = 1.23, BF = 42.65). [→ Lin et al. 2024](#lin-et-al-2024)
`q2 i?` Causal-forest omnibus tests found significant heterogeneity for H2, H3, H5, and H7 but not H1, H4, H6, or H8, with some evidence the treatment was more effective for those with lower grit. [→ Lin et al. 2024 (2)](#lin-et-al-2024-2)

## Evidence

### Lin et al. 2024

Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht. (2024). An experimental manipulation of the value of effort. Nature Human Behaviour. https://www.nature.com/nathumbehav/

`q2 · i3` · `causal · r2`

Exploratory linear interaction model testing condition × pre-training baseline effort preference. The article reports a strong interaction, while noting treatment effects were still positive for those less predisposed.

> "The effect of condition (effort versus performance) was stronger for participants with higher effort preferences at baseline on the post-training inhibition trials, b = 0.29 [0.13, 0.44], d = 1.23, BF = 42.65 (p < .001)."

### Lin et al. 2024 (2)

Hause Lin, Andrew Westbrook, Frank Fan, Michael Inzlicht. (2024). An experimental manipulation of the value of effort. Nature Human Behaviour. https://www.nature.com/nathumbehav/

`q2 · i?` · `causal · r2`

Exploratory non-parametric causal forests trained on seven covariates (age, baseline preference, Need for Cognition, Distress Tolerance, Conscientiousness, Grit, Implicit Theories of Intelligence) with conservative omnibus heterogeneity tests per hypothesis.

> "Overall, there is some evidence suggesting the treatment might be more effective for those who with lower levels of grit (e.g., H3, H7; see Supplementary Fig. 6 for details)."

## Discussion


## Related Claims
- [Daily automated feedback did not affect intrinsic motivation, effort, or procrastination in daily process data](daily-feedback-no-effect-motivation-effort-procrastination.md) — related
- [Participants rewarded for choosing hard tasks learn the reward contingencies and choose the hard task more than performance- and neutral-rewarded participants on rewarded trials](effort-reward-increases-hard-task-choice-rewarded-trials.md) — related
- [Rewarding effort increased post-training hard-task choice relative to performance rewards (near-transfer) but not relative to neutral rewards](post-training-near-transfer-effort-vs-performance-only.md) — related
- [Rewarding effort did not reliably carry over to unrewarded probe trials interleaved within the training block (no within-block near-transfer)](no-within-block-near-transfer-probe-trials.md) — related
