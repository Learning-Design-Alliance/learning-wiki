---
type: claim
title: Instrumental-variable estimates found no evidence that tutoring affected term grades, though the experiment was underpowered for grade effects
description: Instrumental-variable estimates found no evidence that tutoring affected term grades, though the experiment was underpowered for grade effects
id: tutoring-no-grade-effect-underpowered
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2017
sources:
  - id: nicholas-wilson-and-todd-pugatch-2017
    resource: "https://docs.iza.org/dp10784.pdf"
    title: "Nicholas Wilson and Todd Pugatch. (2017). Nudging Study Habits: A Field Experiment on Peer Tutoring in Higher Education. IZA Discussion Paper No. 10784. https://docs.iza.org/dp10784.pdf"
    author: Nicholas Wilson and Todd Pugatch
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: nicholas-wilson-and-todd-pugatch-2017-2
    resource: "https://docs.iza.org/dp10784.pdf"
    title: "Nicholas Wilson and Todd Pugatch. (2017). Nudging Study Habits: A Field Experiment on Peer Tutoring in Higher Education. IZA Discussion Paper No. 10784. https://docs.iza.org/dp10784.pdf"
    author: Nicholas Wilson and Todd Pugatch
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Instrumental-variable estimates found no evidence that tutoring affected term grades, though the experiment was underpowered for grade effects

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`–`q3`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` The 2SLS estimate of tutoring's effect on term GPA was negative (-0.586) but not statistically different from zero, and reduced-form postcard effects on grades were also imprecise. [→ Nicholas Wilson and Todd Pugatch 2017](#nicholas-wilson-and-todd-pugatch-2017)
`q2 i?` The study lacked statistical power to detect reasonably-sized grade effects: the largest first-stage F-statistic was 7.36, below the conventional threshold of 10. [→ Nicholas Wilson and Todd Pugatch 2017 (2)](#nicholas-wilson-and-todd-pugatch-2017-2)

## Evidence

### Nicholas Wilson and Todd Pugatch 2017

Nicholas Wilson and Todd Pugatch. (2017). Nudging Study Habits: A Field Experiment on Peer Tutoring in Higher Education. IZA Discussion Paper No. 10784. https://docs.iza.org/dp10784.pdf

`q3 · i?` · `causal · r2`

Two-stage least squares using random postcard assignment as an instrument for tutoring attendance, regressing term GPA on tutoring; the estimate "is not statistically diﬀerent from zero", and redefining treatment as multiple-session attendance left coefficients statistically insignificant.

> "The point estimate on the tutoring indi- cator is -0.586, suggesting that tutoring reduced grade point average by this amount among students induced to attend tutoring due to postcards. The coeﬃcient is not statistically diﬀerent from zero, however."

### Nicholas Wilson and Todd Pugatch 2017 (2)

Nicholas Wilson and Todd Pugatch. (2017). Nudging Study Habits: A Field Experiment on Peer Tutoring in Higher Education. IZA Discussion Paper No. 10784. https://docs.iza.org/dp10784.pdf

`q2 · i?` · `causal · r2`

Power analysis of the same experiment: only about 90 of 1,259 students were induced into tutoring, giving roughly 50% power to detect even a one-GPA-point effect; the article reports the largest first stage F-statistic is 7.36, motivating reduced-form estimates.

> "Across all speciﬁcations in columns (5)-(8), the largest ﬁrst stage F-statistic is 7.36, below the threshold of 10 commonly used to determine instrument relevance (Stock and Yogo 2002)."

## Discussion

## Related Claims

- [Drop-in one-to-one tutorial attendees improved P1X-to-P1Y marks while the class average declined](drop-in-tutorials-improve-p1y-marks.md) — the general claim this finding bears on, with the studies behind it
- [One hour of PASS attendance raises standardized grades by an imprecise instrumental-variable estimate of 0.065 standard deviations, which is not statistically significant](iv-pass-hour-grade-effect-not-significant.md) — related
- [Instrumental variables estimates indicate an additional work hour lowers first-semester grade point average by .162](iv-negative-hour-gpa-berea.md) — related
- [OLS estimates show that Berea College students who work more hours receive higher grade point averages](ols-positive-hours-grades-berea.md) — related
- [No postcard message type (information, framing, $5 or $10 incentive) outperformed the others in increasing tutoring take-up](no-difference-across-postcard-messages.md) — related
