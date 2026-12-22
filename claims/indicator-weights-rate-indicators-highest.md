---
type: claim
title: "Fixation rate, saccade rate, and Chinese entrance exam score contributed most (>0.1) to the prediction model, while the blink family contributed least (<0.03)"
description: "Fixation rate, saccade rate, and Chinese entrance exam score contributed most (>0.1) to the prediction model, while the blink family contributed least (<0.03)"
id: indicator-weights-rate-indicators-highest
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
evidence_strength: moderate
newest_evidence: 2016
recheck_by: 2019
sources:
  - id: zhan-2016
    resource: "https://doi.org/10.3390/s16091457"
    title: "Zhan, Z.; Zhang, L.; Mei, H.; Fong, P.S.W. (2016). Online Learners' Reading Ability Detection Based on Eye-Tracking Sensors. Sensors 16(9), 1457. https://doi.org/10.3390/s16091457"
    author: Zhan, Z.; Zhang, L.; Mei, H.; Fong, P.S.W.
    q: 2
    i: "?"
    kind: associational
    rigour: 1
  - id: zhan-2016-2
    resource: "https://doi.org/10.3390/s16091457"
    title: "Zhan, Z.; Zhang, L.; Mei, H.; Fong, P.S.W. (2016). Online Learners' Reading Ability Detection Based on Eye-Tracking Sensors. Sensors 16(9), 1457. https://doi.org/10.3390/s16091457"
    author: Zhan, Z.; Zhang, L.; Mei, H.; Fong, P.S.W.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Fixation rate, saccade rate, and Chinese entrance exam score contributed most (>0.1) to the prediction model, while the blink family contributed least (<0.03)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r1`–`r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Fixation rate and saccade rate made the highest contribution (>0.1) to the MTJL model. [→ Zhan 2016](#zhan-2016)
`q2 i?` The blink family made very little contribution (<0.03), contradicting the empirical ANOVA findings, possibly because blink indicators had empty values in real-time data. [→ Zhan 2016 (2)](#zhan-2016-2)

## Evidence

### Zhan 2016

Zhan, Z.; Zhang, L.; Mei, H.; Fong, P.S.W. (2016). Online Learners' Reading Ability Detection Based on Eye-Tracking Sensors. Sensors 16(9), 1457. https://doi.org/10.3390/s16091457

`q2 · i?` · `associational · r1`

Indicator-weight analysis in Section 6.2 (Figure 5) from the model trained on 37 participants; the authors state this is consistent with proficient readers making fewer fixations. No effect size is printed.

> "fixation rate and saccade rate make the highest contribution (>0.1) to the model."

### Zhan 2016 (2)

Zhan, Z.; Zhang, L.; Mei, H.; Fong, P.S.W. (2016). Online Learners' Reading Ability Detection Based on Eye-Tracking Sensors. Sensors 16(9), 1457. https://doi.org/10.3390/s16091457

`q2 · i?` · `associational · r2`

Section 6.2 reports the blink family's low model contribution despite its ANOVA sensitivity; the authors attribute this to blinking's lower frequency and empty values in real-time data. No effect size is printed.

> "the blink family makes very little contribution to the computation model (<0.03). This is contradictory to previous research as well as our empirical findings"

## Discussion


## Related Claims
- [Rate indicators contributed more to the model than either count or duration indicators](rate-indicators-outweigh-count-duration.md) — a broader claim this one bears on
- [The MTJL eye-tracking model predicts online learners' reading ability with an average error of 4.91 out of 100 when randomly run 100 times](mtjl-predicts-reading-ability-error-4-91.md) — related
- [Thirteen eye-tracking indicators were sensitive to reading ability, while fixation position Y and regression length were not](thirteen-sensitive-eye-tracking-indicators.md) — related
