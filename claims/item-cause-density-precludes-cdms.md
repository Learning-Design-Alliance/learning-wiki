---
type: claim
title: "In single-digit multiplication, nearly every item can be missed for almost any of 14 known causes, so diagnosis has to work from the specific wrong answer rather than from which item was missed"
description: "In single-digit multiplication, nearly every item can be missed for almost any of 14 known causes, so diagnosis has to work from the specific wrong answer rather than from which item was missed"
id: item-cause-density-precludes-cdms
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2021
sources:
  - id: savi-2021
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382"
    title: "Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382"
    author: "Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: savi-2021-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382"
    title: "Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382"
    author: "Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In single-digit multiplication, nearly every item can be missed for almost any of 14 known causes, so diagnosis has to work from the specific wrong answer rather than from which item was missed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`–`q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Of the single-digit multiplication items, 50 can be missed for all 14 error causes considered, 21 for 13 causes and 10 for 12 causes, so knowing which item was missed says little about why. [→ Savi 2021](#savi-2021)
`q1 i?` The authors argue that cognitive diagnostic models (CDMs) that tie causes to items cannot be estimated reliably when some causes apply to every item, and that linking causes to specific wrong answers avoids this. [→ Savi 2021 (2)](#savi-2021-2)

## Evidence

### Savi 2021

Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382

`q2 · i?` · `design · r2`

Count of how many of 14 error categories, adapted from an existing classification of Math Garden errors, can apply to each single-digit multiplication item (Figure 3). This is a property of the items and the classification, not a measurement of learners. The article reports that "50 items are susceptible to all 14 considered causes," 21 to 13, and 10 to 12, illustrating the dense item-cause association.

> "It shows that all considered error categories can apply to the largest fraction of items: 50 items are susceptible to all 14 considered causes, 21 items are susceptible to 13 of the considered causes, and 10 items are susceptible to 12 of the considered causes."

### Savi 2021 (2)

Savi, A. O., Deonovic, B. E., Bolsinova, M., van der Maas, H. L. J., & Maris, G. K. J. (2021). Tracing Systematic Errors to Personalize Recommendations in Single Digit Multiplication and Beyond. Journal of Educational Data Mining, 13(4). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/382

`q1 · i?` · `design · r2`

Analytical argument in the related-work section, citing Gu and Xu (2018) on CDM identifiability. The article concludes that CDM parameter estimation "would be suspect and lead to spurious results" in this setting, motivating errors rather than items as the unit of analysis. This is an argument from another paper's proof; no diagnostic model was fitted to these data for comparison.

> "The necessary and suﬃcient conditions for identiﬁability of parameters in CDMs have recently been derived (Gu and Xu, 2018), and when there exist causes that are tagged to all items these identiﬁability conditions are not met."

## Discussion


## Related Claims

- [A model tracing each learner's past multiplication errors ranked possible causes of the next error better than a majority-vote baseline beyond the first guess, with clear gains only for typing and digit-reversal errors](set-cause-level-ranking-typo-reverse.md) — related
- [Tracing the likely causes of a learner's multiplication errors worked best from the last 30 errors, the longest history tested, rather than from 1 to 15](larger-error-windows-improve-set-ranking.md)
