---
type: claim
title: "An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features"
description: "An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features"
id: fce-regression-comparable-to-prior-aes-work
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
    title: "Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729"
    author: Vajjala, S.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: sowmya-vajjala-2016-2
    resource: "https://arxiv.org/abs/1612.00729"
    title: "Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729"
    author: Vajjala, S.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Trained on 1,141 First Certificate in English (FCE) essays and tested on 97 from another year, the model correlated .64 with human scores and was off by 3.6 points on average on a 1-40 scale. [→ Sowmya Vajjala 2016](#sowmya-vajjala-2016)

## Evidence

### Sowmya Vajjala 2016

Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729

`q2 · i?` · `associational · r2`

A regression model with the study's full set of language features, prompt and native language, using the same public training and test essays as earlier research. The test correlation with human scores was .64 with a mean absolute error of 3.6; cross-validation on the training essays gave .63 and 3.4. Discourse features were the strongest single group (.55), and document length alone reached .31.

> "On testing with FCE-T EST (containing 97 texts), the model had a correlation of 0.64 and a MAE of 3.6."

### Sowmya Vajjala 2016 (2)

Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729

`q2 · i?` · `associational · r2`

On the same 97 test essays, earlier models had reported correlations of .74 (Yannakoudakis et al., 2011) and .75 (Yannakoudakis and Briscoe, 2012, with coherence features). The difference from .74 was not statistically significant and the difference from .75 was (p < 0.05). With so few test essays, the non-significant comparison does not show the models are equally accurate. The author suggests coherence features may explain the better result, but did not test this.

> "However, the result from the second study (Yannakoudakis and Briscoe, 2012) is signiﬁcantly better (p < 0.05) than the current model, which can perhaps be attributed to the presence of additional coherence features in their model"

## Discussion


## Related Claims
- [The text features that best predicted human essay scores differed between two exams for learners of English, so one exam's scoring features may not suit another](aes-predictive-features-not-generalizable-across-corpora.md) — related
- [Removing native language (L1) as a feature lowers scoring accuracy for separate discourse-feature groups on TOEFL11, but barely changes the full model and has no significant effect on FCE](l1-feature-influences-discourse-features-toefl11.md) — related
- [An automated scoring model using 114 language features put 73% of TOEFL essays in the same low, medium or high level as human raters, against 33% by chance](broad-linguistic-features-73-percent-toefl11-classification.md) — related
- [Automated essay scoring reaches 89 to 97 percent exact or adjacent agreement with expert human scores in preliminary research](automated-essay-scoring-agreement-preliminary.md) — a broader claim this one bears on
