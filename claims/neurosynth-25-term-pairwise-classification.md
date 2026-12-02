---
type: claim
title: "Cross-validated classification of 25 psychological terms achieves 72% mean pairwise accuracy and scales to ten simultaneous terms"
description: "Cross-validated classification of 25 psychological terms achieves 72% mean pairwise accuracy and scales to ten simultaneous terms"
id: neurosynth-25-term-pairwise-classification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2011
recheck_by: 2014
sources:
  - id: yarkoni-t-2011
    resource: "https://doi.org/10.1038/nmeth.1635"
    title: "Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD. (2011). Large-scale automated synthesis of human functional neuroimaging data. Nat Methods. https://doi.org/10.1038/nmeth.1635"
    author: Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Cross-validated classification of 25 psychological terms achieves 72% mean pairwise accuracy and scales to ten simultaneous terms

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2011 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2014**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Two-alternative classification of 25 high-frequency terms performed substantially above chance with a mean pairwise accuracy of 72%, and multi-class classification scaled to ten simultaneous terms. [→ Yarkoni T 2011](#yarkoni-t-2011)

## Evidence

### Yarkoni T 2011

Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD. (2011). Large-scale automated synthesis of human functional neuroimaging data. Nat Methods. https://doi.org/10.1038/nmeth.1635

`q2 · i?` · `design · r2`

Ten-fold cross-validated two-alternative and multi-class analyses over 25 broad psychological terms selected at high frequency in the database; the classifier performed "substantially above chance in both two-alternative classification (mean pairwise accuracy of 72%)" and multi-class classification on up to ten terms.

> "The classifier performed substantially above chance in both two-alternative classification (mean pairwise accuracy of 72%; Fig. 4) and relatively open-ended multi-class classification on up to ten simultaneous terms"

## Discussion


## Related Claims
- [Pain is highly discriminable from other psychological concepts, while conceptually related terms like executive and working memory are indistinguishable from chance](neurosynth-neural-similarity-structure.md) — related
- [A literature-trained naïve Bayes classifier decodes working memory, emotion, and pain in individual human subjects substantially above chance without new training data](neurosynth-single-subject-decoding-above-chance.md) — a narrower finding that bears on this claim
