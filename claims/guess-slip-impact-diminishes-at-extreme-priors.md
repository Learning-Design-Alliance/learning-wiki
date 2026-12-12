---
type: claim
title: The impact of slip and guess parameters on knowledge estimates diminishes as the prior probability of knowing a skill approaches 1 or 0, so guess-and-slip accuracy matters most at moderate priors
description: The impact of slip and guess parameters on knowledge estimates diminishes as the prior probability of knowing a skill approaches 1 or 0, so guess-and-slip accuracy matters most at moderate priors
id: guess-slip-impact-diminishes-at-extreme-priors
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: weak
newest_evidence: 2008
recheck_by: 2011
sources:
  - id: baker-et-al-2008
    resource: "https://learnlab.web.cmu.edu/datashop/"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: baker-et-al-2008-2
    resource: "https://learnlab.web.cmu.edu/datashop/"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# The impact of slip and guess parameters on knowledge estimates diminishes as the prior probability of knowing a skill approaches 1 or 0, so guess-and-slip accuracy matters most at moderate priors

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2008 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2011**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` As the prior probability of knowing a skill approaches 1, the slip parameter has less and less impact on the updated knowledge estimate; the article shows this in Figure 1. [→ Baker et al. 2008](#baker-et-al-2008)
`q1 i?` Under a very high prior, the model's equations assign an incorrect action a 97.6% probability of being a slip, illustrating how extreme priors dominate the label rather than the action evidence. [→ Baker et al. 2008 (2)](#baker-et-al-2008-2)

## Evidence

### Baker et al. 2008

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q1 · i?` · `design · r2`

Analytical observation illustrated in Figure 1 of the article's rationale section: as the prior knowledge probability approaches 1, "P(**S**) has less and less impact on P(**Ln**)"; the article states the symmetric case for P(G) as the prior approaches 0.

> "As P(**Ln-1**) approaches 1, P(**S**) has less and less impact on P(**Ln**) – the base probability is too extreme."

### Baker et al. 2008 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/

`q1 · i?` · `design · r2`

Worked example in the article's rationale section: for an incorrect action followed by two incorrect actions under a very high prior, the equations give a slip probability that "will be very high, 97.6%".

> "However, the probability that the current action was a slip will be very high, 97.6%, according to the equations above, because of the very high value of P(**Ln-1**)."

## Discussion


## Related Claims
- [BKT applied to multi-degree knowledge data yields high guess and slip parameters and premature mastery declarations at the 0.95 threshold](bkt-premature-mastery-binary-assumption.md) — related
- [The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models](contextual-guess-slip-less-degenerate.md) — related
- [Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry](truncation-beats-non-truncated-contextual-ms-algebra.md) — related
