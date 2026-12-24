---
type: claim
title: "Within a set of highly related word pairs, the benefit of testing over restudy did not shrink as item relatedness rose, and no pervasive item-level ceiling effect appeared"
description: "Within a set of highly related word pairs, the benefit of testing over restudy did not shrink as item relatedness rose, and no pervasive item-level ceiling effect appeared"
id: item-level-glimmix-no-relatedness-compression
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: gupta-2026
    resource: "https://doi.org/10.1038/s41539-026-00416-8"
    title: "Gupta, M.W., Pan, S.C., & Rickard, T.C. (2026). Semantic relatedness and the efficacy of retrieval practice. npj Science of Learning. https://doi.org/10.1038/s41539-026-00416-8"
    author: "Gupta, M.W., Pan, S.C., & Rickard, T.C."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Within a set of highly related word pairs, the benefit of testing over restudy did not shrink as item relatedness rose, and no pervasive item-level ceiling effect appeared

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Within the high-relatedness group, the item-level interaction between training condition and item semantic relatedness was not statistically significant, showing no compression of the testing effect for higher-relatedness items. [→ Gupta 2026](#gupta-2026)

## Evidence

### Gupta 2026

Gupta, M.W., Pan, S.C., & Rickard, T.C. (2026). Semantic relatedness and the efficacy of retrieval practice. npj Science of Learning. https://doi.org/10.1038/s41539-026-00416-8

`q3 · i?` · `causal · r2`

Generalized linear mixed model (SAS Proc GLIMMIX) over all high-relatedness-group items with random intercepts for subjects and items; significant effects of relatedness (F(1, 8733) = 24.54) and training condition (F(1, 8733) = 82.77), but "The interaction, however, was not statistically significant." The authors use this to rule out an item-level ceiling as the reason for their main, model-based result: testing helped less for the highly related pairs than for the weakly related ones (a benefit 26% smaller).

> "The interaction, however, was not statistically significant, F(1, 8733) = 0.05, p = .82. Hence there is no evidence for compression of the TE for higher relatedness items."

## Discussion

## Related Claims

- [The argument that retrieval practice effects do not occur with materials high in element interactivity is contested, and the chapter judges its research base not convincing](whether-element-interactivity-limits-retrieval-practice-effects-is-contested.md) — the general claim this finding bears on, with the studies behind it
- [Retrieval practice with feedback improves 24-hour cued recall more than restudy, and high semantic relatedness raises overall accuracy, but the Training Task × Relatedness ANOVA interaction is non-significant](testing-effect-robust-relatedness-anova-interaction-null.md) — related
- [Cumulative distribution analysis shows the dual-memory model systematically overpredicts test performance at all restudy levels for high-relatedness pairs, ruling out a participant-level ceiling effect](cumulative-distribution-overprediction-high-relatedness.md) — reports the opposite
- [Model-based analysis shows the relative efficacy of testing is reduced for highly related word pairs, with the dual-memory model overpredicting test performance only in the high-relatedness group](retrieval-efficacy-reduced-high-relatedness-model-fit.md) — reports the opposite
- [Ceiling effects from over-training may explain the original protective effect: requiring each pair correct twice produced very high retest performance that may have created a spurious interaction](ceiling-effect-explanation-original-interference-finding.md) — related
