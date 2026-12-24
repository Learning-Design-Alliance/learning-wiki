---
type: claim
title: Refining the Q-matrix with exercise text improves prediction performance of NeuralCDM+ over NeuralCDM
description: Refining the Q-matrix with exercise text improves prediction performance of NeuralCDM+ over NeuralCDM
id: qmatrix-text-refining-improves-prediction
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

# Refining the Q-matrix with exercise text improves prediction performance of NeuralCDM+ over NeuralCDM

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Incorporating exercise text via a CNN-based Q-matrix refining method yields better student performance prediction than using the Q-matrix alone. [→ Fei Wang 2019](#fei-wang-2019)

## Evidence

### Fei Wang 2019

Wang, F., Liu, Q., Chen, E., Huang, Z., Chen, Y., Yin, Y., Huang, Z., & Wang, S. (2020). Neural Cognitive Diagnosis for Intelligent Education Systems. *Proceedings of the AAAI Conference on Artificial Intelligence*, 34(04), 6153-6161. https://doi.org/10.1609/aaai.v34i04.6080 (Read in an earlier version: https://arxiv.org/abs/1908.08733)

`q2 · i?` · `design · r2`

Comparison on the Math dataset, where NeuralCDM+ (accuracy 0.804, AUC 0.835) outperformed NeuralCDM (accuracy 0.792, AUC 0.820); the article attributes this to the "Q-matrix reﬁning method is effec- tive". NeuralCDM+ was not evaluated on ASSIST.

> "In addition, the better performance of NeuralCDM+ over Neu- ralCDM proves that the Q-matrix reﬁning method is effec- tive, and also demonstrates the importance of ﬁne estimated knowledge relevancy vectors for cognitive diagnosis."

## Discussion


## Related Claims
- [NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST](neuralcd-outperforms-baselines-prediction.md) — related
- [Removing the Q-matrix or the monotonicity assumption from NeuralCDM makes its diagnosis results much less interpretable, as measured by Degree of Agreement](qmatrix-and-monotonicity-needed-for-interpretability.md) — related
- [A GPT-5 (V3) high-confidence Q-matrix achieved the best NeuralCDM fit, exceeding the expert baseline (AUC 0.780 vs 0.717)](gpt5-v3-high-confidence-qmatrix-exceeds-expert-baseline-fit.md) — related
- [Iterative prompt refinement from V1 to V3 improved NeuralCDM model fit across both cloud and local model classes](prompt-refinement-v1-v3-improves-neuralcdm-fit.md) — related
- [Locally deployed Qwen3-8B (V3, High-Only) surpassed the expert baseline AUC (0.752 vs 0.717) despite far fewer parameters](qwen3-8b-v3-high-only-surpasses-expert-baseline-auc.md) — related
- [Maths tutor skill maps that started from an expert's map and were refined with student data predicted answers better than maps learned from data alone in nearly all comparisons](expert-refined-qmatrix-beats-ground-up-learning.md) — a broader claim this one bears on
