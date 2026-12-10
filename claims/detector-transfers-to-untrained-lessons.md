---
type: claim
title: The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation
description: The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation
id: detector-transfers-to-untrained-lessons
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
evidence_strength: weak
newest_evidence: 2006
recheck_by: 2009
sources:
  - id: baker-2006
    resource: "https://www.cs.cmu.edu/~rsbaker/B2007B.pdf"
    title: "Baker, R.S.J.d. (2006). Is Gaming the System State-or-Trait? Educational Data Mining Through the Multi-Contextual Application of a Validated Behavioral Model. Learning Sciences Research Institute, University of Nottingham. https://www.cs.cmu.edu/~rsbaker/B2007B.pdf"
    author: Baker, R.S.J.d
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2009**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In prior validation, the detector trained on three lessons and tested on a fourth, in four combinations, transferred with only mild and non-statistically significant degradation in performance. [→ Baker 2006](#baker-2006)

## Evidence

### Baker 2006

Baker, R.S.J.d. (2006). Is Gaming the System State-or-Trait? Educational Data Mining Through the Multi-Contextual Application of a Validated Behavioral Model. Learning Sciences Research Institute, University of Nottingham. https://www.cs.cmu.edu/~rsbaker/B2007B.pdf

`q2 · i?` · `associational · r2`

Prior validation study (reference [6]) in which the gaming detector was trained on three lessons and tested on a fourth, in four different combinations, all drawn from the same middle school tutor curriculum. No effect size is printed for the degradation.

> "The detector transferred to lessons it was not trained on with only mild and non-statistically significant degradation in performance."

## Discussion


## Related Claims
- [The gaming detector does not transfer across tutor lessons without re-training](gaming-detector-fails-across-lessons.md) — reports the opposite
- [Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation](gaming-detector-transfers-across-lessons.md) — possibly the same claim (merge candidate)
