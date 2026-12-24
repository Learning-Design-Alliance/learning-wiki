---
type: claim
title: "VAM specifications indicate large spurious \"effects\" of 5th grade teachers on 4th grade test score gains"
description: "VAM specifications indicate large spurious \"effects\" of 5th grade teachers on 4th grade test score gains"
id: spurious-fifth-grade-teacher-effects-on-fourth-grade-gains
aliases: [counterfactual-teacher-effects-prior-grade-gains, vam1-future-teacher-assignment-predicts-past-gains]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2009
recheck_by: 2012
sources:
  - id: rothstein-2008
    title: Rothstein 2008
    q: 2
    i: "?"
    kind: associational
    rigour: "?"
  - id: rothstein-2008-2
    resource: "https://doi.org/10.1162/edfp.2009.4.4.537"
    title: "Rothstein, J. (2009). Student Sorting and Bias in Value-Added Estimation: Selection on Observables and Unobservables. *Education Finance and Policy*, 4(4), 537-571. https://doi.org/10.1162/edfp.2009.4.4.537 (Read in an earlier version: https://www.princeton.edu/ceps/workingpapers/170rothstein.pdf)"
    author: Rothstein, J.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# VAM specifications indicate large spurious "effects" of 5th grade teachers on 4th grade test score gains

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 associational `r2` · `q2`
> **Currency** · newest study 2009 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2012**: tool and model accuracy changes quickly

## Subclaims

`q2 i?` The tested VAMs indicate large "effects" of 5th grade teachers on 4th grade test score gains, which the falsification logic treats as evidence of violation rather than genuine teacher effects. [→ Rothstein 2008](#rothstein-2008)

`q2 i?` Substituting 4th grade gains for 5th grade gains in the VAM1 specification yields significant apparent effects of 5th grade teachers (standard deviation 0.08 in each subject), showing students are sorted into classrooms on the basis of past gains. [→ Rothstein 2008](#rothstein-2008)

`q2 i?` The sampling-adjusted standard deviation of 5th grade teachers' apparent effects on 4th grade gains is 0.080, nearly as large as the 0.106 for actual 5th grade gains, decisively rejecting the hypothesis of no counterfactual effects. [→ Rothstein 2008](#rothstein-2008-2)

## Evidence

### Rothstein 2008

Jesse Rothstein, "Teacher Quality in Educational Production: Tracking, Decay, and Student Achievement," NBER Working Paper 14442 (2008), https://doi.org/10.3386/w14442.

`q2 · i?` · `associational · r?`

In the North Carolina data, the value-added models indicate "large \"effects\" of 5th grade teachers on 4th grade test score gains" — an implausible result the article places in quotation marks, signaling it reflects model misspecification rather than real influence. No effect size is printed.

> "In particular, these models indicate large "effects" of 5th grade teachers on 4th grade test score gains."

<!-- merged 2026-12-24 from vam1-future-teacher-assignment-predicts-past-gains: that page's entry for this study, which differed from the one above, kept verbatim.
### Rothstein 2008

Rothstein, Jesse. (2008). Teacher Quality in Educational Production: Tracking, Decay, and Student Achievement. NBER Working Paper No. 14442. http://www.nber.org/papers/w14442 [doi:10.3386/w14442](https://doi.org/10.3386/w14442)

`q2 · i?` · `associational · r3`

Falsification analysis of North Carolina administrative data (Table 3): with 4th grade gains substituted as the dependent variable, the standard deviation of 5th grade teachers' coefficients is "0.08 in each subject", and zero association is rejected in both math and reading.

> "The standard deviation of 5th grade teachers' "effects" on 4th grade gains is 0.08 in each subject, and the hypothesis of zero association is rejected in each specification."
-->

### Rothstein 2008 (2)

Rothstein, J. (2009). Student Sorting and Bias in Value-Added Estimation: Selection on Observables and Unobservables. *Education Finance and Policy*, 4(4), 537-571. https://doi.org/10.1162/edfp.2009.4.4.537 (Read in an earlier version: https://www.princeton.edu/ceps/workingpapers/170rothstein.pdf)

`q2 · i?` · `associational · r2`

Analysis of North Carolina elementary reading data using teacher fixed effects models for gains in grades 5, 4, and 3. The counterfactual 4th grade result shows "nearly as much variation" in apparent 5th grade teacher effects on prior-year gains as on current-year gains, violating the VAM identifying assumption.

> "The hypothesis that ˜β4 = 0 is decisively rejected, and indeed there is nearly as much variation in the elements of ˆ˜β 4 as in those of ˆβ5: The sampling-adjusted standard deviation of 5th grade teachers' normalized "effects" on 4th grade gains is 0.080, nearly as large as that for 5th grade gains."

## Discussion

*Merged from “In North Carolina elementary data, 5th grade classroom assignments significantly predict students' 4th grade test score gains, violating the VAM1 exclusion restriction” (vam1-future-teacher-assignment-predicts-past-gains):* *Merged from “Fifth grade teachers show large counterfactual apparent effects on fourth grade gains, indicating non-random student sorting” (counterfactual-teacher-effects-prior-grade-gains):* Problems in the article itself, found on checking this page against it: The article's text and tables disagree in places: grade-4 gains explain 10.3% of variance in grade-5 gains in the text but 18.2% within schools (22.1% overall) in Table 3; the SD of teacher effects is 0.145/0.106 in the text and 0.152/0.107 in Table 4.

## Related Claims

- [VAM2's exclusion restriction is violated in North Carolina data: residuals are correlated across grades and 5th grade teachers predict 4th grade gains controlling for 4th grade scores](vam2-exclusion-restriction-violated-north-carolina.md) — a narrower finding that bears on this claim
- [VAM3's conditional strict exogeneity assumption is rejected: 5th grade teacher coefficients for 3rd and 4th grade gains are near-zero correlated, and the restricted model fails the overidentification test](vam3-strict-exogeneity-rejected-north-carolina.md) — a narrower finding that bears on this claim
- [VAM1 residuals are strongly negatively serially correlated across grades, so the model gives unearned credit to teachers assigned students with low prior-year gains](vam1-residual-negative-serial-correlation.md) — related
- [Bias from non-random classroom assignments is large relative to estimated teacher effects in VAM1 and somewhat smaller in VAM2](vam-bias-nonrandom-assignment-magnitude.md) — related
- [Detecting that students are tracked to teachers does not necessarily imply bias in teacher effectiveness estimates](tracking-detection-does-not-imply-vam-bias.md) — related
- [The Rothstein falsification test is not definitive in showing bias in VAM teacher effect estimates](rothstein-test-not-definitive-evidence-of-bias.md) — related
- [Theoretically and in simulations, the Rothstein test often falsifies unbiased VAMs and fails to falsify biased VAMs](falsification-test-falsifies-unbiased-vams.md) — related
- [In North Carolina data, the exclusion restrictions of each tested VAM specification are dramatically violated](vam-exclusion-restrictions-violated-north-carolina.md) — a broader claim this one bears on
- [Under selection on observables, VAMs with full test score history controls are nearly unbiased while simpler models are substantially biased](vam-bias-selection-on-observables.md) — related
