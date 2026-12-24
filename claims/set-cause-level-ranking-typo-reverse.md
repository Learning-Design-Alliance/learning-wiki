---
type: claim
title: "A model tracing each learner's past multiplication errors ranked possible causes of the next error better than a majority-vote baseline beyond the first guess, with clear gains only for typing and digit-reversal errors"
description: "A model tracing each learner's past multiplication errors ranked possible causes of the next error better than a majority-vote baseline beyond the first guess, with clear gains only for typing and digit-reversal errors"
id: set-cause-level-ranking-typo-reverse
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: weak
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

# A model tracing each learner's past multiplication errors ranked possible causes of the next error better than a majority-vote baseline beyond the first guess, with clear gains only for typing and digit-reversal errors

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 68 held-out students, the Systematic Error Tracing (SET) model and a majority-vote baseline did equally well on the single top-ranked cause (mean average precision over .9 for both); SET did better when two or more causes were recommended. By cause, SET ranked typos and digit reversals substantially better (lower average rank) than the baseline. [→ Savi 2021](#savi-2021)
`q2 i?` No reliable difference from the baseline was detected for operator-relevant (the answer to another table problem), different-unit and miss-by-10 errors, whose 95% confidence intervals overlap the baseline, and miss-by-10 was poorly ranked by both. Four other causes had too few observations to compare. [→ Savi 2021](#savi-2021)

## Evidence

### Savi 2021

Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382

`q2 · i?` · `design · r2`

Comparison on data from 68 held-out students of the Dutch practice site Math Garden (on average 31.6 predictions per student) of SET, which uses each student's last 30 errors, with a baseline that always ranks causes by how many errors they can explain (Figures 11 and 12). The article reports SET performs "substantially better than the baseline" for typo and reverse, while operator relevant, different unit, and miss 10 confidence intervals overlap the baseline. Predictions were scored against the causes that could explain the next error, since its true cause is not known, and whether acting on the recommendations improves learning was not tested.

> "The two remaining causes, the typo and reverse, do seem to perform substantially better than the baseline. The SET model thus seems to succeed in adapting its predicted ranking to students’ error responses for the typo and reverse causes but fails to do so for others."

## Discussion


## Related Claims

- [In single-digit multiplication, nearly every item can be missed for almost any of 14 known causes, so diagnosis has to work from the specific wrong answer rather than from which item was missed](item-cause-density-precludes-cdms.md) — related
- [Tracing the likely causes of a learner's multiplication errors worked best from the last 30 errors, the longest history tested, rather than from 1 to 15](larger-error-windows-improve-set-ranking.md) — related
