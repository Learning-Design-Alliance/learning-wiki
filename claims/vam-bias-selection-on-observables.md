---
type: claim
title: Under selection on observables, VAMs with full test score history controls are nearly unbiased while simpler models are substantially biased
description: Under selection on observables, VAMs with full test score history controls are nearly unbiased while simpler models are substantially biased
id: vam-bias-selection-on-observables
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2009
recheck_by: 2012
sources:
  - id: rothstein-2008
    resource: "https://doi.org/10.1162/edfp.2009.4.4.537"
    title: "Rothstein, J. (2009). Student Sorting and Bias in Value-Added Estimation: Selection on Observables and Unobservables. *Education Finance and Policy*, 4(4), 537-571. https://doi.org/10.1162/edfp.2009.4.4.537 (Read in an earlier version: https://www.princeton.edu/ceps/workingpapers/170rothstein.pdf)"
    author: Rothstein, J.
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# Under selection on observables, VAMs with full test score history controls are nearly unbiased while simpler models are substantially biased

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r3` · `q2`
> **Currency** · newest study 2009 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2012**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` VAM1 bias variance is more than three times true effect variance; VAM2 bias variance is half that of true effects; VAM3 bias variance is 13% of the quality signal; VAM4 eliminates nearly all bias. [→ Rothstein 2008](#rothstein-2008)

## Evidence

### Rothstein 2008

Rothstein, J. (2009). Student Sorting and Bias in Value-Added Estimation: Selection on Observables and Unobservables. *Education Finance and Policy*, 4(4), 537-571. https://doi.org/10.1162/edfp.2009.4.4.537 (Read in an earlier version: https://www.princeton.edu/ceps/workingpapers/170rothstein.pdf)

`q2 · i?` · `associational · r3`

Comparison of four VAM specifications against a baseline selection-on-observables model with full controls, using North Carolina 5th grade reading data. VAM2 (gain scores without controls) has bias variance half that of true effects; VAM3 (single lagged score) reduces this to 13%; VAM4 (full score history) is nearly unbiased.

> "VAM1 indicates much more variability of teacher effects, though this is primarily bias–the bias in this speciﬁcation is more than three times as large (in variance terms) as the true variability that we are attempting to measure."

## Discussion
Problems in the article itself, found on checking this page against it: The article's text and tables disagree in places: grade-4 gains explain 10.3% of variance in grade-5 gains in the text but 18.2% within schools (22.1% overall) in Table 3; the SD of teacher effects is 0.145/0.106 in the text and 0.152/0.107 in Table 4.

## Related Claims
- [Under selection on unobservables, even well-controlled VAMs may be substantially biased, with bias increasing in the principal's information](unobservable-selection-bias-increases-with-information.md) — related
- [Studies using the strongest research designs find that standard teacher value-added estimates are not meaningfully biased by student-teacher sorting](vam-strong-designs-little-bias.md) — reports the opposite
- [VAM specifications indicate large spurious \"effects\" of 5th grade teachers on 4th grade test score gains](spurious-fifth-grade-teacher-effects-on-fourth-grade-gains.md) — related
- [Detecting that students are tracked to teachers does not necessarily imply bias in teacher effectiveness estimates](tracking-detection-does-not-imply-vam-bias.md) — related
- [The Rothstein falsification test generates large and implausible future teacher effects even when students are randomly assigned to classrooms](rothstein-falsification-test-implausible-effects-random-assignment.md) — related
- [The Rothstein falsification test can reject value-added models even when estimated teacher effects are unbiased](rothstein-test-rejects-vams-without-bias.md) — related
- [Simulations calibrated to Boston data indicate policy decisions based on conventional lagged-achievement VAMs are likely to generate substantial achievement gains](conventional-vam-policy-decisions-yield-achievement-gains-simulation.md) — related
