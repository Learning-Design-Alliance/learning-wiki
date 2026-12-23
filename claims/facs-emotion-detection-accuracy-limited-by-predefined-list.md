---
type: claim
title: "Rule-based FACS emotion detection matched expected emotions for only some testers, because the predefined emotion list diverged from testers' actual reactions"
description: "Rule-based FACS emotion detection matched expected emotions for only some testers, because the predefined emotion list diverged from testers' actual reactions"
id: facs-emotion-detection-accuracy-limited-by-predefined-list
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: musaab-h-hamed-ahmed-2025
    resource: "https://doi.org/10.3390/technologies13060253"
    title: "Musaab H. Hamed-Ahmed, Diego Ramil-López, Paula Fraga-Lamas, Tiago M. Fernández-Caramés. (2025). Towards an Emotion-Aware Metaverse: A Human-Centric Shipboard Fire Drill Simulator. Technologies 13(6), 253. https://doi.org/10.3390/technologies13060253"
    author: Musaab H. Hamed-Ahmed, Diego Ramil-López, Paula Fraga-Lamas, Tiago M. Fernández-Caramés
    q: 2
    i: "?"
    kind: design
    rigour: 3
---

# Rule-based FACS emotion detection matched expected emotions for only some testers, because the predefined emotion list diverged from testers' actual reactions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Emotion detection accuracy was high only for some testers (e.g., Tester 1 when excluding 'no emotion' events); most testers' accuracy was low because expected emotions diverged from actual reactions, e.g., fear was expected when extinguishing a fire but some testers showed anger or happiness. [→ Musaab H. Hamed-Ahmed 2025](#musaab-h-hamed-ahmed-2025)

## Evidence

### Musaab H. Hamed-Ahmed 2025

Musaab H. Hamed-Ahmed, Diego Ramil-López, Paula Fraga-Lamas, Tiago M. Fernández-Caramés. (2025). Towards an Emotion-Aware Metaverse: A Human-Centric Shipboard Fire Drill Simulator. Technologies 13(6), 253. https://doi.org/10.3390/technologies13060253

`q2 · i?` · `design · r3`

Emotion detection evaluation in the second experiment (7 naval engineers), where accuracy was computed as correctly detected expressions over total detected expressions, with and without 'no emotion' events. The article attributes low accuracy to the predefined emotion list diverging from actual reactions; no effect sizes are printed.

> "For instance, when putting out a fire, it was expected to detect fear, but some testers actually showed anger and even happiness, as a sign of relief for performing the task correctly."

## Discussion


## Related Claims
- [MathBuddy's multimodal emotion aggregation matched participant-reviewed emotions at 60% overall accuracy, with sharply reduced recall for the Neutral class](multimodal-emotion-aggregation-60-percent-accuracy.md) — related
- [EATS detected disgust with lower agreement (90%) than other basic emotions, highlighting a limitation of facial-expression-only measurement](eats-disgust-lower-agreement-limitation.md) — related
- [Facial expression recognition of six basic emotions via FACS can detect learner emotional states in real time](facs-six-basic-emotions-detection.md) — related
