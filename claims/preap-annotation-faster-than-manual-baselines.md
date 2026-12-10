---
type: claim
title: Completing annotation with PREAP takes significantly less time than with the manual baseline methods MMP and MMT
description: Completing annotation with PREAP takes significantly less time than with the manual baseline methods MMP and MMT
id: preap-annotation-faster-than-manual-baselines
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: alzetta-et-al-2024
    resource: "https://doi.org/10.1007/s10758-023-09682-6"
    title: "Chiara Alzetta, Ilaria Torre, Frosina Koceva. (2024). Annotation Protocol for Textbook Enrichment with Prerequisite Knowledge Graph. Technology, Knowledge and Learning. https://doi.org/10.1007/s10758-023-09682-6"
    author: Chiara Alzetta, Ilaria Torre, Frosina Koceva
    q: 3
    i: "?"
    kind: design
    rigour: 3
  - id: alzetta-et-al-2024-2
    resource: "https://doi.org/10.1007/s10758-023-09682-6"
    title: "Chiara Alzetta, Ilaria Torre, Frosina Koceva. (2024). Annotation Protocol for Textbook Enrichment with Prerequisite Knowledge Graph. Technology, Knowledge and Learning. https://doi.org/10.1007/s10758-023-09682-6"
    author: Chiara Alzetta, Ilaria Torre, Frosina Koceva
    q: 3
    i: 3
    kind: design
    rigour: 3
  - id: alzetta-et-al-2024-3
    resource: "https://doi.org/10.1007/s10758-023-09682-6"
    title: "Chiara Alzetta, Ilaria Torre, Frosina Koceva. (2024). Annotation Protocol for Textbook Enrichment with Prerequisite Knowledge Graph. Technology, Knowledge and Learning. https://doi.org/10.1007/s10758-023-09682-6"
    author: Chiara Alzetta, Ilaria Torre, Frosina Koceva
    q: 3
    i: "?"
    kind: design
    rigour: 3
---

# Completing annotation with PREAP takes significantly less time than with the manual baseline methods MMP and MMT

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r3` · `q3` · `i3` large
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q3 i?` PREAP annotation took 43% less time than MMP and 29% less time than MMT on average. [→ Alzetta et al. 2024](#alzetta-et-al-2024)
`q3 i3` Differences among the three methods in average annotation time were statistically significant (F(2,27)=12.57, p < .001), with a large printed effect size of 0.48. [→ Alzetta et al. 2024 (2)](#alzetta-et-al-2024-2)
`q3 i?` Tukey post-hoc comparisons were significant for PREAP-MMP (p < .001) and PREAP-MMT (p = 0.027), but not for MMP-MMT (p = 0.08003). [→ Alzetta et al. 2024 (3)](#alzetta-et-al-2024-3)

## Evidence

### Alzetta et al. 2024

Chiara Alzetta, Ilaria Torre, Frosina Koceva. (2024). Annotation Protocol for Textbook Enrichment with Prerequisite Knowledge Graph. Technology, Knowledge and Learning. https://doi.org/10.1007/s10758-023-09682-6

`q3 · i?` · `design · r3`

Average annotation times were computed for the datasets produced with the three manual methods. "The average time is lower for PREAP than for the other methods", indicating 43% less time than MMP and 29% less than MMT.

> "Results show that the average time is lower for PREAP than for the other methods, indicating 43% and 29% less time for PREAP than for MMP and MMT, respectively (Table 2, right side)."

### Alzetta et al. 2024 (2)

Chiara Alzetta, Ilaria Torre, Frosina Koceva. (2024). Annotation Protocol for Textbook Enrichment with Prerequisite Knowledge Graph. Technology, Knowledge and Learning. https://doi.org/10.1007/s10758-023-09682-6

`q3 · i3` · `design · r3`

A one-way ANOVA on the three methods' average annotation times found "statistically significant differences among the three groups" (F(2,27)=12.57, p < .001), with a printed effect size of 0.48 (η², printed as "n 2=0.48").

> "Results revealed statistically significant differences among the three groups, each of equal size (annotators*domains) for each method (F(2,27)=12.57, n 2=0.48, p < .001 )."

### Alzetta et al. 2024 (3)

Chiara Alzetta, Ilaria Torre, Frosina Koceva. (2024). Annotation Protocol for Textbook Enrichment with Prerequisite Knowledge Graph. Technology, Knowledge and Learning. https://doi.org/10.1007/s10758-023-09682-6

`q3 · i?` · `design · r3`

Tukey post-hoc tests after the ANOVA were "significant ( p < 0.05 ) for the pairs PREAP-MMP ( p < .001 ) and PREAP-MMT ( p = 0.027 )" but not for MMP-MMT (p = 0.08003).

> "The difference resulted to be significant ( p < 0.05 ) for the pairs PREAP-MMP ( p < .001 ) and PREAP-MMT ( p = 0.027 ), while it was not found to be significant for the MMP-MMT pair ( p = 0.08003)."

## Discussion


## Related Claims
- [Education experts rate PREAP-annotated PR datasets as more accurate than datasets produced with the manual baseline methods MMP and MMT](preap-datasets-more-accurate-than-baselines.md) — related
- [Annotating prerequisites with PREAP yields higher inter-annotator agreement than the manual baseline methods MMP and MMT](preap-higher-inter-annotator-agreement.md) — related
- [PREAP-annotated PR datasets match the prerequisites expressed in the source text better than MMP and MMT datasets](preap-datasets-better-match-with-text.md) — related
- [Once trained, the ML models annotate student responses far faster than manual application of the measurement scheme (under 1 minute versus about 5 hours per ~100 responses for one problem)](ml-annotation-faster-than-manual-coding.md) — related
