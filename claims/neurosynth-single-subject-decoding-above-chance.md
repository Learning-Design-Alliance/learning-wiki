---
type: claim
title: A literature-trained naïve Bayes classifier decodes working memory, emotion, and pain in individual human subjects substantially above chance without new training data
description: A literature-trained naïve Bayes classifier decodes working memory, emotion, and pain in individual human subjects substantially above chance without new training data
id: neurosynth-single-subject-decoding-above-chance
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
    kind: quant-synthesis
    rigour: 2
  - id: yarkoni-t-2011-2
    resource: "https://doi.org/10.1038/nmeth.1635"
    title: "Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD. (2011). Large-scale automated synthesis of human functional neuroimaging data. Nat Methods. https://doi.org/10.1038/nmeth.1635"
    author: Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A literature-trained naïve Bayes classifier decodes working memory, emotion, and pain in individual human subjects substantially above chance without new training data

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2011 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2014**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The classifier was applied to 281 single-subject activation maps from working memory, emotion, and pain contrasts with no training on the new subjects. [→ Yarkoni T 2011](#yarkoni-t-2011)
`q2 i?` Single-subject classification performed substantially above chance (chance = 33%), with sensitivities of 94%, 70%, and 65% and specificities of 80%, 86%, and 98%. [→ Yarkoni T 2011 (2)](#yarkoni-t-2011-2)

## Evidence

### Yarkoni T 2011

Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD. (2011). Large-scale automated synthesis of human functional neuroimaging data. Nat Methods. https://doi.org/10.1038/nmeth.1635

`q2 · i?` · `quant-synthesis · r2`

Decoding analysis applying the literature-trained naïve Bayes classifier to "281 single-subject activation maps" from N-back working memory, emotional photograph, and thermal pain contrasts, without training on the new subjects' datasets.

> "we applied the classifier to 281 single-subject activation maps derived from contrasts between: N-back working memory performance vs. rest (n = 94), negative vs. neutral emotional photographs (n = 108); and intense vs. mild thermal pain (n = 79)."

### Yarkoni T 2011 (2)

Yarkoni T, Poldrack RA, Nichols TE, Van Essen DC, Wager TD. (2011). Large-scale automated synthesis of human functional neuroimaging data. Nat Methods. https://doi.org/10.1038/nmeth.1635

`q2 · i?` · `design · r2`

Classification of the single-subject maps "performed substantially above chance" (chance = 33%), with sensitivities of 94%, 70%, and 65% and specificities of 80%, 86%, and 98% for working memory, emotion, and pain respectively.

> "The classifier performed substantially above chance, identifying the originating study type with sensitivities of 94%, 70%, and 65%, respectively (chance = 33%), and specificities of 80%, 86%, and 98%"

## Discussion


## Related Claims
- [Offloading is decodable from metacognitive monitoring and control brain processes](neural-metacognitive-decoding-offloading.md) — related
- [Pain is highly discriminable from other psychological concepts, while conceptually related terms like executive and working memory are indistinguishable from chance](neurosynth-neural-similarity-structure.md) — related
- [Cross-validated classification of 25 psychological terms achieves 72% mean pairwise accuracy and scales to ten simultaneous terms](neurosynth-25-term-pairwise-classification.md) — a broader claim this one bears on
