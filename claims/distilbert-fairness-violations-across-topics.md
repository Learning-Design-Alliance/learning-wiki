---
type: claim
title: "A DistilBERT essay-scoring model agreed with human raters less well on some essay topics than others and over-scored some topics"
description: "A DistilBERT essay-scoring model agreed with human raters less well on some essay topics than others and over-scored some topics"
id: distilbert-fairness-violations-across-topics
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-04
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: debelak-rudolf-2026
    resource: "https://doi.org/10.1371/journal.pone.0354680"
    title: "Debelak Rudolf, Ziegler Matthias. (2026). Testing standards for AI-based scores in automated essay scoring. PLOS One. https://doi.org/10.1371/journal.pone.0354680"
    author: Debelak Rudolf, Ziegler Matthias
    q: 2
    i: "?"
    kind: theoretical
    rigour: 2
---

# A DistilBERT essay-scoring model agreed with human raters less well on some essay topics than others and over-scored some topics

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Agreement between the model's high/low ratings and human ratings ranged from 73.0% to 92.4% across eight essay topics in the test set, and on some topics the model gave more positive ratings than the human raters. [→ Debelak Rudolf 2026](#debelak-rudolf-2026)

## Evidence

### Debelak Rudolf 2026

Debelak Rudolf, Ziegler Matthias. (2026). Testing standards for AI-based scores in automated essay scoring. PLOS One. https://doi.org/10.1371/journal.pone.0354680

`q2 · i?` · `theoretical · r2`

Test-set comparison by essay topic in the Hewlett Foundation dataset. When scores were split into high and low, accuracy was lowest for Topics 8 (73.0%) and 2 (73.3%), and the model over-predicted high ratings most on Topic 8 (by 12.2 percentage points). When scores were treated as continuous, the authors found no systematic bias. Essay topic stood in for learner groups because the data hold no demographic information, and the authors say the analysis is not a substantive evaluation of test fairness.

> "We further found empirical evidence for the validity of the evaluation model, but also indications for violations of fairness when comparing the human and AI scores across different topics."

## Discussion


## Related Claims
- [The DistilBERT classification model achieves validation accuracy of .85 and F1 score of .84 on the essay scoring task](distilbert-classification-accuracy-85-f1-84.md) — related
- [A DistilBERT essay-scoring model shows sufficiently high internal consistency with Spearman-Brown coefficients from .77 to .92](distilbert-internal-consistency-spearman-brown-77-92.md) — related
- [In one reviewed study, GPT-4 automated essay scoring showed score inflation, with AI–human rating discrepancies exceeding 1.5 standard deviations in 38% of graduate-level bibliographies](gpt4-essay-score-inflation.md) — related
