---
type: claim
title: "An automated scoring model using 114 language features put 73% of TOEFL essays in the same low, medium or high level as human raters, against 33% by chance"
description: "An automated scoring model using 114 language features put 73% of TOEFL essays in the same low, medium or high level as human raters, against 33% by chance"
id: broad-linguistic-features-73-percent-toefl11-classification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: moderate
newest_evidence: 2016
recheck_by: 2019
sources:
  - id: sowmya-vajjala-2016
    resource: "https://arxiv.org/abs/1612.00729"
    title: "Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729"
    author: Vajjala, S.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# An automated scoring model using 114 language features put 73% of TOEFL essays in the same low, medium or high level as human raters, against 33% by chance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In 10-fold cross-validation on 3,207 TOEFL essays, a model using 114 language features plus prompt and native language matched the human level for 73.2% (chance 33%); as a numeric prediction it correlated .80 with the human level. [→ Sowmya Vajjala 2016](#sowmya-vajjala-2016)

## Evidence

### Sowmya Vajjala 2016

Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729

`q2 · i?` · `associational · r2`

The study used 1,069 essays at each of three levels, sampled to be equal in number from a public collection of TOEFL essays by non-native writers. Almost all errors were between neighboring levels: 12 of 3,207 essays were confused between low and high. Medium essays were the hardest to place (666 of 1,069 correct). Document length alone reached 66.3% (64.3% without prompt and native language), so the other features added about 7 points. Dropping prompt and native language from the full model cost less than half a point. Treated as a numeric scale of 1 to 3, the model's predictions correlated .80 with the human level, with a mean absolute error of 0.4. Accuracy on the uneven mix of levels in a real test group was not measured.

> "The ﬁrst classiﬁcation model with this corpus consisted of all the features described in the Features section. This model achieved a classiﬁcation accuracy of 73.2%."

## Discussion


## Related Claims
- [Removing native language (L1) sharply degrades discourse-feature scoring on TOEFL11 but not on FCE](l1-feature-influences-discourse-features-toefl11.md) — related
- [The text features that best predicted human essay scores differed between two exams for learners of English, so one exam's scoring features may not suit another](aes-predictive-features-not-generalizable-across-corpora.md) — related
- [GPT-3 achieved reliable accuracy in automated essay scoring on TOEFL11 essays](gpt3-automated-essay-scoring-toefl.md) — related
- [An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features](fce-regression-comparable-to-prior-aes-work.md) — related
