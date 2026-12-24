---
type: claim
title: "Tracing the likely causes of a learner's multiplication errors worked best from the last 30 errors, the longest history tested, rather than from 1 to 15"
description: "Tracing the likely causes of a learner's multiplication errors worked best from the last 30 errors, the longest history tested, rather than from 1 to 15"
id: larger-error-windows-improve-set-ranking
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2021
recheck_by: 2024
sources:
  - id: savi-2021
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382"
    title: "Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382"
    author: "Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Tracing the likely causes of a learner's multiplication errors worked best from the last 30 errors, the longest history tested, rather than from 1 to 15

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The Systematic Error Tracing (SET) model ranked the possible causes of a learner's next multiplication error more precisely the more preceding errors it was given: among windows of 1, 3, 7, 15 and 30 errors, 30 gave the highest mean average precision (MAP) and the best-calibrated probabilities. [→ Savi 2021](#savi-2021)

## Evidence

### Savi 2021

Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382

`q2 · i?` · `design · r2`

Comparison of SET model configurations on the training data: 278 regular users of the Dutch practice site Math Garden (grades 3 to 8 in the Dutch system, about ages 6 to 12), with on average 51.6 to 80.6 predictions per student, window sizes of 1, 3, 7, 15 and 30 errors and four edge-weight schemes (MAP@k in Figure 9). The article reports the pattern that "the MAP is higher for larger window sizes" with window 30 best. A window of 30 also gave the lowest Brier score (calibration error), and the chosen configuration scored .071 on both the training data and 68 held-out students. The authors say the effect of a smaller window seems limited overall, and that shorter windows may suit learners who practise irregularly, whose errors change as they learn. Predictions were scored against the causes that could explain the next error, not its true cause, and only learners with at least 40 errors were included.

> "From the figure, a clear pattern emerges where the MAP is higher for larger window sizes. A window size of 30 errors provides the highest MAP, regardless of the edge weight transformation and across all k."

## Discussion


## Related Claims

- [A model tracing each learner's past multiplication errors ranked possible causes of the next error better than a majority-vote baseline beyond the first guess, with clear gains only for typing and digit-reversal errors](set-cause-level-ranking-typo-reverse.md) — related
- [In single-digit multiplication, nearly every item can be missed for almost any of 14 known causes, so diagnosis has to work from the specific wrong answer rather than from which item was missed](item-cause-density-precludes-cdms.md)
- [MBP-KT performance is optimal with sliding-window size N between 2 and 4 and is not sensitive to pattern-set length K (variation within 2%)](mbp-kt-hyperparameter-sensitivity-n-k.md)
