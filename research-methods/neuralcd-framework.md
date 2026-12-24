---
type: research-method
id: neuralcd-framework
title: NeuralCD framework
description: NeuralCD is a general framework that projects students and exercises into factor vectors and uses multi-layer neural networks to learn the interaction function, replacing handcrafted functions such as logistic or inner-product forms.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-24
---

# NeuralCD framework

> **Research Method** · [All research methods](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
NeuralCD is a general framework that projects students and exercises into factor vectors and uses multi-layer neural networks to learn the interaction function, replacing handcrafted functions such as logistic or inner-product forms. A student is represented by a continuous proficiency vector Fs whose entries in [0,1] indicate mastery of each knowledge concept, and exercises carry a knowledge relevancy vector Fkn. Interpretability is preserved by applying the monotonicity assumption, defined as: "The probability of correct response to the exercise is monotonically increasing at any dimension of the student's knowledge proficiency." The framework subsumes MF, IRT and MIRT as special cases.

## Accounts
<!-- How each source describes or uses the method -->
- **NeuralCD framework: neural-network cognitive diagnosis with monotonicity-constrained interpretability**: NeuralCD is a general framework that projects students and exercises into factor vectors and uses multi-layer neural networks to learn the interaction function, replacing handcrafted functions such as logistic or inner-product forms. A student is represented by a continuous proficiency vector Fs whose entries in [0,1] indicate mastery of each knowledge concept, and exercises carry a knowledge relevancy vector Fkn. Interpretability is preserved by applying the monotonicity assumption, defined as: "The probability of correct response to the exercise is monotonically increasing at any dimension of the student's knowledge proficiency." The framework subsumes MF, IRT and MIRT as special cases. (Fei Wang et al. (2019))

### Claims
- [Removing the Q-matrix or the monotonicity assumption from NeuralCDM makes its diagnosis results much less interpretable, as measured by Degree of Agreement](../claims/qmatrix-and-monotonicity-needed-for-interpretability.md) [+M]
- [NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST](../claims/neuralcd-outperforms-baselines-prediction.md) [+M]

## Related Research Methods
-

## Key Sources
- Fei Wang, Qi Liu, Enhong Chen, Zhenya Huang, Yuying Chen, Yu Yin, Zai Huang, Shijin Wang. (2019). Neural Cognitive Diagnosis for Intelligent Education Systems. https://arxiv.org/abs/1908.08733
