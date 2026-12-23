---
type: claim
title: Adding an Isolation Forest anomaly-detection module did not significantly improve classification accuracy but improved sensitivity to the Others (out-of-distribution) class, so RF+IF was selected for deployment
description: Adding an Isolation Forest anomaly-detection module did not significantly improve classification accuracy but improved sensitivity to the Others (out-of-distribution) class, so RF+IF was selected for deployment
id: isolation-forest-improves-others-recall
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: innocente-2026
    resource: "https://doi.org/10.3390/fi18040177"
    title: "Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L. (2026). Learning Italian Hand Gesture Culture Through an Automatic Gesture Recognition Approach. Future Internet 18(4), 177. https://doi.org/10.3390/fi18040177"
    author: Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Adding an Isolation Forest anomaly-detection module did not significantly improve classification accuracy but improved sensitivity to the Others (out-of-distribution) class, so RF+IF was selected for deployment

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The RF + IF configuration showed higher recall but slightly lower precision for the Others class and a marginal decrease in overall accuracy compared to RF alone. [→ Innocente 2026](#innocente-2026)

## Evidence

### Innocente 2026

Innocente, C., Di Pisa, G., Lionetti, I., Mamoli, A., Vitulano, M., Marullo, G., Maffei, S., Vezzetti, E., Ulrich, L. (2026). Learning Italian Hand Gesture Culture Through an Automatic Gesture Recognition Approach. Future Internet 18(4), 177. https://doi.org/10.3390/fi18040177

`q2 · i?` · `design · r2`

Ablation analysis comparing RF with and without the Isolation Forest module under 5-fold cross-validation, aggregated over test folds. The quote reports the Others-class trade-off; the article states IF "does not significantly improve classification accuracy". No effect size printed.

> "Regarding the Others class, the RF + IF configuration shows a tendency toward higher recall but slightly lower precision compared to RF alone."

## Discussion


## Related Claims
- [Anomaly detection models (Isolation Forest, One-Class SVM) detect stroke anomalies adequately but underperform compared to traditional binary classifiers for canoe stroke quality classification.](anomaly-detection-underperforms-binary-classifiers.md) — related
- [Downsampling improved minority-outcome sensitivity but was not adopted by the optimized classifier, and upsampling was ineffective](resampling-effects-physics-grade-classifier.md) — related
