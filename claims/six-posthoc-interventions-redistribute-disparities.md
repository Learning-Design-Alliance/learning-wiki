---
type: claim
title: Post-hoc fairness interventions on a vendor-controlled EWS redistributed disparities across demographic groups without consistently reducing them
description: Post-hoc fairness interventions on a vendor-controlled EWS redistributed disparities across demographic groups without consistently reducing them
id: six-posthoc-interventions-redistribute-disparities
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
sources:
  - id: mcconvey-2026
    resource: "https://doi.org/10.48550/arxiv.2609.38552"
    title: "McConvey, K., Zhai, A., Li, R., & Guha, S. (2026). Fairness Theatre: Evaluating Post-Hoc Fairness Interventions in Vendor-Controlled Early Warning Systems. arXiv. https://arxiv.org/abs/2609.38552 [doi:10.48550/arxiv.2609.38552](https://doi.org/10.48550/arxiv.2609.38552)"
    author: "McConvey, K., Zhai, A., Li, R., & Guha, S."
    q: 2
    i: "?"
    kind: causal
    rigour: "?"
---

# Post-hoc fairness interventions on a vendor-controlled EWS redistributed disparities across demographic groups without consistently reducing them

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r?` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across six post-hoc methods applied to calibrated EWS outputs under simulated procurement constraints, fairness interventions redistributed group disparities rather than consistently reducing them. [→ McConvey 2026](#mcconvey-2026)

## Evidence

### McConvey 2026

McConvey, K., Zhai, A., Li, R., & Guha, S. (2026). Fairness Theatre: Evaluating Post-Hoc Fairness Interventions in Vendor-Controlled Early Warning Systems. arXiv. https://arxiv.org/abs/2609.38552 [doi:10.48550/arxiv.2609.38552](https://doi.org/10.48550/arxiv.2609.38552)

`q2 · i?` · `causal · r?`

The article's abstract reports the headline outcome of its comparative evaluation of six post-hoc fairness methods on a research EWS replica built from 168,550 student records: "Interventions redistributed disparities without consistently reducing them." The full results section was not available in the supplied text, so this rests on the article's own summary statement rather than its printed tables.

> "Interventions redistributed disparities without consistently reducing them. Two implementations favored already-advantaged groups because they used group size to define disadvantage; small, marginalized groups remained poorly served."

## Discussion

## Related Claims

- [Both prior performance flags and the machine learning algorithm are less accurate when predicting outcomes for students who are Black](ews-and-algorithm-less-accurate-black-students.md) — the general claim this finding bears on, with the studies behind it
- [Two of six evaluated interventions directed corrections toward already-advantaged groups because disadvantage was operationalized using group size](group-size-disadvantage-favors-advantaged-groups.md) — related
- [When demographic groups have different base rates, no method can satisfy calibration, equalized odds, and statistical parity simultaneously](impossibility-fairness-metrics-base-rates.md) — a broader claim this one bears on
- [Preprocessing bias mitigation (DIR, RW, SUP) reduced subgroup disparities in TPR on OULAD, with effectiveness varying by demographic attribute](preprocessing-mitigation-reduces-disparities-oulad.md) — related
- [Calibrated Equalized Odds Post-processing showed lower balanced accuracy and higher EOD than the preprocessing techniques DIR and RW in student performance prediction](cpp-postprocessing-accuracy-fairness-tradeoff.md) — a narrower finding that bears on this claim
- [Post-processing mitigation with ThresholdOptimizer reduced bias on most fairness metrics while maintaining accuracy reasonably well, with a slight performance drop](thresholdoptimizer-reduces-bias-accuracy-tradeoff.md) — a narrower finding that bears on this claim
- [The xOrder fairness method proved inapplicable at institutional scale, with runtime scaling of approximately n^2.36](xorder-intractable-institutional-scale.md) — related
- [A baseline logistic-regression model predicting student pass/fail from virtual learning environment data had unequal true-positive rates across demographic subgroups](baseline-ml-models-biased-tpr-oulad.md) — related
- [Balancing the dataset significantly improved model predictive performance but increased bias under demographic parity](data-balancing-improves-accuracy-increases-bias.md) — related
- [Fairness of AI outputs remains under-evaluated in edtech research](ai-output-fairness-under-evaluated-edtech.md) — related
- [Bias in predicting learning productivity, measured as accuracy differences across gender and parental educational background, was highly dependent on the ML method used](bias-dependent-on-ml-method.md) — related
- [A post-processing re-ranking approach balancing personalization and equality of recommended opportunities leads to higher equality with negligible loss in personalization, as reported by the authors](postprocessing-reranking-higher-equality-negligible-personalization-loss.md) — related
- [Educational AI systems risk perpetuating demographic bias, which a group-level disparity measure can quantify to promote fairness](demographic-disparity-measure-for-educational-ai-fairness.md) — related
- [Sequential training over two institutions selected by demographic similarity improves model fairness without compromising performance, and the larger the initial unfairness the stronger the mitigation](sequential-training-improves-fairness-without-performance-loss.md) — related
