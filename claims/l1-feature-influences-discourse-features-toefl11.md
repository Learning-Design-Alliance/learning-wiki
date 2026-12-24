---
type: claim
title: "Removing native language (L1) as a feature lowers scoring accuracy for separate discourse-feature groups on TOEFL11, but barely changes the full model and has no significant effect on FCE"
description: "Removing native language (L1) as a feature lowers scoring accuracy for separate discourse-feature groups on TOEFL11, but barely changes the full model and has no significant effect on FCE"
id: l1-feature-influences-discourse-features-toefl11
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: mixed
newest_evidence: 2016
recheck_by: 2019
sources:
  - id: sowmya-vajjala-2016
    resource: "https://arxiv.org/abs/1612.00729"
    title: "Sowmya Vajjala. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729"
    author: Sowmya Vajjala
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Removing native language (L1) as a feature lowers scoring accuracy for separate discourse-feature groups on TOEFL11, but barely changes the full model and has no significant effect on FCE

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On TOEFL11, models built on one discourse-feature group lost about 4 to 13 percentage points of accuracy when native language was removed, against about 2 to 3 points for all discourse features combined and almost none for the full feature set; on FCE, removing prompt and native language had no significant effect. [→ Sowmya Vajjala 2016](#sowmya-vajjala-2016)

## Evidence

### Sowmya Vajjala 2016

Sowmya Vajjala. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729

`q2 · i?` · `associational · r2`

The study trained scoring models on two sets of essays by non-native English writers and removed prompt and native language as features. On a balanced TOEFL11 subset (1,069 essays at each of three levels), accuracy without native language fell from 48.7% to 36.0% for discourse connectives and from 56.8% to 52.4% for word overlap, but only from 61.8% to 59.2% for all discourse features combined and from 73.1% to 73.0% for the full feature set. On FCE (1,141 training and 97 test essays), removing prompt and native language had no significant effect; the author notes that FCE has too many native languages with too few essays each to be well suited to testing this.

> "However, in all the cases, removing prompt and native language did not have a signiﬁcant effect on the results."

## Discussion


## Related Claims
- [An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features](fce-regression-comparable-to-prior-aes-work.md) — related
