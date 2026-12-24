---
type: claim
title: "NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST"
description: "NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST"
id: neuralcd-outperforms-baselines-prediction
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: moderate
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

# NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On Math, NeuralCDM+ predicts student performance better than DINA, IRT, MIRT and PMF on accuracy, RMSE and AUC, while NeuralCDM is level with MIRT on accuracy and RMSE; on ASSIST, NeuralCDM is better than all four baselines on all three metrics. [→ Fei Wang 2019](#fei-wang-2019)

## Evidence

### Fei Wang 2019

Wang, F., Liu, Q., Chen, E., Huang, Z., Chen, Y., Yin, Y., Huang, Z., & Wang, S. (2020). Neural Cognitive Diagnosis for Intelligent Education Systems. *Proceedings of the AAAI Conference on Artificial Intelligence*, 34(04), 6153-6161. https://doi.org/10.1609/aaai.v34i04.6080 (Read in an earlier version: https://arxiv.org/abs/1908.08733)

`q2 · i?` · `design · r2`

Experiments on two real-world datasets (Math with 10,268 students, ASSIST with 4,163 students) with 5-fold cross validation, evaluated by accuracy, RMSE and AUC. On Math, NeuralCDM+ reached accuracy 0.804 and AUC 0.835, and NeuralCDM reached 0.792 and 0.820 against 0.793 and 0.813 for MIRT, the closest baseline. On ASSIST, NeuralCDM reached accuracy 0.719 and AUC 0.749 against at most 0.701 (MIRT) and 0.732 (PMF); NeuralCDM+ was not run there because exercise text was not available. The article states NeuralCD models "outperform almost all the other baselines on both datasets".

> "From the table, we can observe that NeuralCD models outperform almost all the other baselines on both datasets, indicating the effectiveness of our framework."

## Discussion


## Related Claims
- [Refining the Q-matrix with exercise text improves prediction performance of NeuralCDM+ over NeuralCDM](qmatrix-text-refining-improves-prediction.md) — related
- [Static NeuralCD models are applicable to both examination logs and self-learning logs because student knowledge states are comparably stable in both datasets](static-models-applicable-stable-knowledge-states.md) — related
- [Removing the Q-matrix or the monotonicity assumption from NeuralCDM makes its diagnosis results much less interpretable, as measured by Degree of Agreement](qmatrix-and-monotonicity-needed-for-interpretability.md) — related
