---
type: claim
title: Conventional classifiers and MentalBERT depend heavily on explicit mental health terms in Expressive Narrative Stories, while BERT(128) maintains robust accuracy without keyword cues
description: Conventional classifiers and MentalBERT depend heavily on explicit mental health terms in Expressive Narrative Stories, while BERT(128) maintains robust accuracy without keyword cues
id: ens-classifiers-depend-on-explicit-terms
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: jinwen-tang-2026
    resource: "https://doi.org/10.48550/arxiv.2605.10804"
    title: "Jinwen Tang. (2026). NEW AI-DRIVEN TOOLS FOR ENHANCING CAMPUS WELL-BEING: A PREVENTION AND INTERVENTION APPROACH. Doctoral dissertation, University of Missouri-Columbia. https://arxiv.org/abs/2605.10804 [doi:10.48550/arxiv.2605.10804](https://doi.org/10.48550/arxiv.2605.10804)"
    author: Jinwen Tang
    q: 2
    i: "?"
    kind: causal
    rigour: "?"
---

# Conventional classifiers and MentalBERT depend heavily on explicit mental health terms in Expressive Narrative Stories, while BERT(128) maintains robust accuracy without keyword cues

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r?` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Conventional classifiers (SVM, Naive Bayes, Logistic Regression) and MentalBERT depend heavily on explicit mental health terms (P-value < 0.05), whereas BERT(128) maintains robust accuracy even without keyword cues. [→ Jinwen Tang 2026](#jinwen-tang-2026)

## Evidence

### Jinwen Tang 2026

Jinwen Tang. (2026). NEW AI-DRIVEN TOOLS FOR ENHANCING CAMPUS WELL-BEING: A PREVENTION AND INTERVENTION APPROACH. Doctoral dissertation, University of Missouri-Columbia. https://arxiv.org/abs/2605.10804 [doi:10.48550/arxiv.2605.10804](https://doi.org/10.48550/arxiv.2605.10804)

`q2 · i?` · `causal · r?`

Word-manipulation experiments on Reddit Expressive Narrative Stories compared BERT, MentalBERT, and traditional classifiers by removing or replacing topic words. Results showed keyword dependence for conventional models and MentalBERT (P-value < 0.05) but robust accuracy for BERT(128); no effect size is printed.

> "Results reveal that conventional classifiers and MentalBERT depend heavily on explicit mental health terms (P-value < 0.05), which can be problematic when such terms are absent. In contrast, BERT(128) maintains robust accuracy even without keyword cues, demonstrating its effectiveness at capturing nuanced linguistic features."

## Discussion


## Related Claims
- [BERT and MentalBERT remain resilient under sentence shuffling in ENS-based mental health classification](bert-mentalbert-resilient-sentence-shuffling.md) — related
- [A fine-tuned BERT model classified self-affirmation essays about equally well for stereotype-threatened and non-threatened students, by gender, and by free or reduced-price lunch eligibility](bert-consistent-performance-across-student-subgroups.md) — related
