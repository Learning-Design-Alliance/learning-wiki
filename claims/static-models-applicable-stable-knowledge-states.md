---
type: claim
title: Static NeuralCD models are applicable to both examination logs and self-learning logs because student knowledge states are comparably stable in both datasets
description: Static NeuralCD models are applicable to both examination logs and self-learning logs because student knowledge states are comparably stable in both datasets
id: static-models-applicable-stable-knowledge-states
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: fei-wang-2019
    resource: "https://doi.org/10.1609/aaai.v34i04.6080"
    title: "Wang, F., Liu, Q., Chen, E., Huang, Z., Chen, Y., Yin, Y., Huang, Z., & Wang, S. (2020). Neural Cognitive Diagnosis for Intelligent Education Systems. *Proceedings of the AAAI Conference on Artificial Intelligence*, 34(04), 6153-6161. https://doi.org/10.1609/aaai.v34i04.6080 (Read in an earlier version: https://arxiv.org/abs/1908.08733)"
    author: "Wang, F., Liu, Q., Chen, E., Huang, Z., Chen, Y., Yin, Y., Huang, Z., & Wang, S."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Static NeuralCD models are applicable to both examination logs and self-learning logs because student knowledge states are comparably stable in both datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Despite ASSIST having a much larger average number of logs per knowledge concept than Math, the mean standard deviation of scores is close, supporting the applicability of static diagnosis models. [→ Fei Wang 2019](#fei-wang-2019)

## Evidence

### Fei Wang 2019

Wang, F., Liu, Q., Chen, E., Huang, Z., Chen, Y., Yin, Y., Huang, Z., & Wang, S. (2020). Neural Cognitive Diagnosis for Intelligent Education Systems. *Proceedings of the AAAI Conference on Artificial Intelligence*, 34(04), 6153-6161. https://doi.org/10.1609/aaai.v34i04.6080 (Read in an earlier version: https://arxiv.org/abs/1908.08733)

`q2 · i?` · `design · r2`

Descriptive comparison of two metrics (AVG#log and STD#log>1) between the Math examination dataset and the ASSIST self-learning dataset, reported in Table 1 (AVG#log 2.28 vs 8.05; STD#log>1 0.305 vs 0.316). The stability conclusion is the authors' inference from these descriptive statistics.

> "As the results showed in Table 1, although ASSIST has a much larger AVG#log than Math, their STD#log>1 are close. Therefore, it is reasonable to assume that the knowledge states of stu- dents in ASSIST are also stable, and our static NeuralCD models and baselines are applicable for both dataset."

## Discussion


## Related Claims
- [NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST](neuralcd-outperforms-baselines-prediction.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
