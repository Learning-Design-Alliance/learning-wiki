---
type: claim
title: "In log analysis of 3466 interactions, 56.1% of interactions and 46.3% of attempts were recognised as correct model solutions"
description: "In log analysis of 3466 interactions, 56.1% of interactions and 46.3% of attempts were recognised as correct model solutions"
id: ask-elle-log-analysis-recognition-rates
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: weak
newest_evidence: 2016
recheck_by: 2019
sources:
  - id: gerdes-2016
    resource: "https://doi.org/10.1007/s40593-015-0080-x"
    title: "Gerdes, A., Heeren, B., Jeuring, J., & van Binsbergen, L. T. (2016). Ask-Elle: an Adaptable Programming Tutor for Haskell Giving Automated Feedback. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0080-x"
    author: "Gerdes, A., Heeren, B., Jeuring, J., & van Binsbergen, L. T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In log analysis of 3466 interactions, 56.1% of interactions and 46.3% of attempts were recognised as correct model solutions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Analysis of 5950 log entries (3466 diagnosis interactions from 116 of 285 students) showed 56.1% of interactions and 46.3% of attempts were recognised as matching a model solution, with 82.9% of interactions classified. [→ Gerdes 2016](#gerdes-2016)

## Evidence

### Gerdes 2016

Gerdes, A., Heeren, B., Jeuring, J., & van Binsbergen, L. T. (2016). Ask-Elle: an Adaptable Programming Tutor for Haskell Giving Automated Feedback. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0080-x

`q2 · i?` · `design · r2`

Log-file analysis of Ask-Elle usage in a second-year university class at Utrecht University (September 2013), with 3466 diagnosis interactions from 116 of 285 registered students across 26 exercises. "Currently, 56.1% of the interactions (and 46.3% of the attempts) are recognised to be correct." The authors note this ratio is a lower bound due to possible undetected incorrect solutions in the Tests passed and Discarded classes.

> "Currently, 56.1% of the interactions (and 46.3% of the attempts) are recognised to be correct."

## Discussion


## Related Claims

- [Compiler errors accounted for over half of diagnosis interactions in the log analysis](ask-elle-compiler-errors-majority-of-interactions.md) — related
- [Strategy-based assessment statically determines which solution strategy a student used and guarantees correctness of recognised programs](strategy-based-assessment-static-benefits.md) — related
- [Students using a Haskell programming tutor rated seeing the complete solution as its most useful feature and the size of its steps lowest](ask-elle-student-satisfaction-3-4-of-5.md)
