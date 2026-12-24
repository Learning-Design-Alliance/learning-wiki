---
type: claim
title: "In simulated yearly Likert surveys where students grew, sum scores understated the growth, in some cases by almost half, while scores from a multidimensional model covering all timepoints came close to it"
description: "In simulated yearly Likert surveys where students grew, sum scores understated the growth, in some cases by almost half, while scores from a multidimensional model covering all timepoints came close to it"
id: mirt-recovers-growth-slope-better-than-sum-scores
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: kuhfeld-2020
    resource: "https://www.nwea.org/research/publication/estimating-student-growth-on-psychological-and-social-emotional-constructs-a-comparison-of-multiple-scoring-approaches/"
    title: "Kuhfeld, M., & Soland, J. (2020). Estimating Student Growth on Psychological and Social-emotional Constructs: A Comparison of Multiple Scoring Approaches (EdWorkingPaper No. 20-193). Annenberg Institute at Brown University. https://www.nwea.org/research/publication/estimating-student-growth-on-psychological-and-social-emotional-constructs-a-comparison-of-multiple-scoring-approaches/"
    author: "Kuhfeld, M., & Soland, J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In simulated yearly Likert surveys where students grew, sum scores understated the growth, in some cases by almost half, while scores from a multidimensional model covering all timepoints came close to it

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In simulated surveys of four or eight Likert items given three times, sum scores and one-dimensional item response theory (IRT) scores understated true growth, while multidimensional IRT (MIRT) scores, which model all timepoints together, overstated it slightly. With true growth of .50 a year and four easy items, the estimates were .28 from sum scores, .32 to .33 from one-dimensional IRT and .53 from MIRT. Differences between students were also understated: true variance in growth was .080, against .042 from sum scores and .077 from MIRT. [→ Kuhfeld 2020](#kuhfeld-2020)

## Evidence

### Kuhfeld 2020

Kuhfeld, M., & Soland, J. (2020). Estimating Student Growth on Psychological and Social-emotional Constructs: A Comparison of Multiple Scoring Approaches (EdWorkingPaper No. 20-193). Annenberg Institute at Brown University. https://www.nwea.org/research/publication/estimating-student-growth-on-psychological-and-social-emotional-constructs-a-comparison-of-multiple-scoring-approaches/

`q2 · i?` · `design · r2`

Simulation Study 1 (100 replications per condition, 36 conditions varying items, N, growth, and difficulty) compared growth model parameter estimates across scoring approaches in flexMIRT and lavaan. Items were assumed to work the same way every year. When there was no true growth, no approach showed any. The article reports that non-MIRT estimates "tend to understate the slope significantly, in some cases by almost half the magnitude of the slope." In a second simulation with four timepoints and slower, curved growth, MIRT was only marginally better than sum scores and the cross-sectional one-dimensional model on average growth, and no better than the longitudinal one-dimensional model (true .077; sum scores .059, one-dimensional IRT .066 and .072, MIRT .085) but much better on how much students differed. In growth mindset surveys from one California district (2,319 to 3,266 students, grades 5 to 8), where true growth is unknown, estimated growth also differed by scoring: .09 from sum scores, .06 from one-dimensional IRT and .12 from MIRT.

> "Whereas the MIRT model estimates tend to overstate the slope slightly, the non-MIRT estimates tend to understate the slope significantly, in some cases by almost half the magnitude of the slope (e.g., true slope = .5 based on observed scores)."

## Discussion


## Related Claims
- [Multidimensional IRT scores that account for latent variable covariances over time produce better recovery of growth parameters in longitudinal growth models than sum scores and other IRT approaches](multidimensional-irt-covariance-scores-better-growth-recovery.md) — a broader claim this one bears on
- [In simulated surveys given three times, scores tracked students' true standing less well by the third survey when the items were easy to endorse and students grew fast](score-true-correlations-diminish-easy-items-ceiling.md) — related
