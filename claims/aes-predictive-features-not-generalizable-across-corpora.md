---
type: claim
title: "The text features that best predicted human essay scores differed between two exams for learners of English, so one exam's scoring features may not suit another"
description: "The text features that best predicted human essay scores differed between two exams for learners of English, so one exam's scoring features may not suit another"
id: aes-predictive-features-not-generalizable-across-corpora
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
  - id: sowmya-vajjala-2016-2
    resource: "https://arxiv.org/abs/1612.00729"
    title: "Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729"
    author: Vajjala, S.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# The text features that best predicted human essay scores differed between two exams for learners of English, so one exam's scoring features may not suit another

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2019**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The ten most predictive features in TOEFL essays and in Cambridge First Certificate (FCE) essays shared only two vocabulary-diversity measures and document length. [→ Sowmya Vajjala 2016](#sowmya-vajjala-2016)

## Evidence

### Sowmya Vajjala 2016

Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729

`q2 · i?` · `associational · r2`

The same 114 automatically computed features were ranked (ReliefF method) on 3,207 TOEFL essays and on the training essays of the FCE exam. The two top-ten lists share corrected and root type-token ratio; the article names these as the only overlap, though its tables also list document length in both. Shallow features such as word overlap ranked high for TOEFL, while measures based on chains of references to the same person or thing ranked high for FCE. Document length alone correlated .67 with TOEFL level but .31 with FCE test scores. The exams differ in essay type, score scale and grading rules, so the study cannot say which difference matters, and no model was trained on one exam and tested on the other.

> "It is interesting to note that compared to the best features on TOEFL11SUBSET, there is an overlap only with respect to the lexical diversity features (TTR and CTTR)."

### Sowmya Vajjala 2016 (2)

Vajjala, S. (2016). Automated assessment of non-native learner essays: Investigating the role of linguistic features. International Journal of Artificial Intelligence in Education. https://arxiv.org/abs/1612.00729

`q2 · i?` · `associational · r2`

Among the error features, the percentage of errors that were spelling errors ranked highest for TOEFL, while the numbers of non-spelling errors and of all errors ranked highest for FCE.

> "With respect to the error features, while percentage of spelling errors was the most predictive feature or TOEFL11SUBSET, non-spelling errors and all errors were the most predictive for FCE."

## Discussion


## Related Claims
- [Type-token ratio showed a non-monotonic relationship with predicted difficulty, with both very low and very high lexical diversity increasing predicted text difficulty](ttr-nonmonotonic-difficulty-pattern.md) — related
- [SHAP analysis identifies Hapax Ratio as the most influential stylometric feature in Random Forest predictions, followed by NSR, Noun Ratio, Adverb Ratio, and TTR](shap-hapax-ratio-most-influential-feature.md) — related
- [An automated scoring model using 114 language features put 73% of TOEFL essays in the same low, medium or high level as human raters, against 33% by chance](broad-linguistic-features-73-percent-toefl11-classification.md) — related
- [Removing native language (L1) sharply degrades discourse-feature scoring on TOEFL11 but not on FCE](l1-feature-influences-discourse-features-toefl11.md) — related
- [Systematic linguistic differences exist between demographic groups in PISA text responses, including response length, lexical diversity, and out-of-vocabulary tokens](linguistic-group-differences-pisa-responses.md) — related
- [Addition tests show trait-specific feature groups that most consistently enhance embedding-based models: morphological complexity for content, length for organization, and lexical sophistication, error, and occurrence features for language](addition-tests-trait-specific-feature-groups.md) — related
- [Harpin's type-token ratio of the first 100 words indicates vocabulary diversity, but the rate of TTR drop after the first 100 words does not differentiate attainment levels](ttr-first-100-words-indicates-vocabulary-diversity.md) — related
- [LLM interfaces elicit learning inputs with significantly higher word count and lexical diversity (CTTR) than search interfaces](llm-richer-input-word-count-cttr.md) — related
- [An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features](fce-regression-comparable-to-prior-aes-work.md) — related
- [Essay length is only moderately positively correlated with latent English language proficiency in upper-secondary students](essay-length-moderately-correlated-proficiency.md) — related
