---
type: strategy
id: dynamic-cognitive-diagnosis-extension-strategy
title: Extend neural cognitive diagnosis toward dynamic diagnosis of changing knowledge states
description: The authors recommend extending the static NeuralCD framework to handle changing student knowledge.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
sources:
  - id: fei-wang-2019
    resource: "https://arxiv.org/abs/1908.08733"
    title: "Fei Wang, Qi Liu, Enhong Chen, Zhenya Huang, Yuying Chen, Yu Yin, Zai Huang, Shijin Wang. (2019). Neural Cognitive Diagnosis for Intelligent Education Systems. https://arxiv.org/abs/1908.08733"
    author: Fei Wang, Qi Liu, Enhong Chen, Zhenya Huang, Yuying Chen, Yu Yin, Zai Huang, Shijin Wang
---

# Extend neural cognitive diagnosis toward dynamic diagnosis of changing knowledge states

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The authors recommend extending the static NeuralCD framework to handle changing student knowledge. They note that recurrent neural network interaction layers "may be used to capture the time characteristics of the student's learning process", and state: "since students' knowledge statuses change in many online self- learning circumstances, we would like to extend NeuralCD for dynamic cognitive diagnosis." This strategy applies NeuralCD to self-learning settings where proficiency evolves during practice.

## Design Implications

### Context
#### Requirements
- Response logs that reflect the temporal order of student practice
#### Constraints
- The current NeuralCD models are static and assume stable knowledge states during the diagnosis window

### Target Learners
- students in online self-learning environments

### Target Learning Goals
- tracking evolving student proficiency on knowledge concepts

### Affordances
- [Neuralcd Framework](../research-methods/neuralcd-framework.md)

## Claims

- [NeuralCD models match or outperform traditional cognitive diagnosis baselines on student performance prediction, with the text-refined NeuralCDM+ best on Math and NeuralCDM best on ASSIST](../claims/neuralcd-outperforms-baselines-prediction.md) [+W]
- [Removing the Q-matrix or the monotonicity assumption from NeuralCDM makes its diagnosis results much less interpretable, as measured by Degree of Agreement](../claims/qmatrix-and-monotonicity-needed-for-interpretability.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Fei Wang, Qi Liu, Enhong Chen, Zhenya Huang, Yuying Chen, Yu Yin, Zai Huang, Shijin Wang. (2019). Neural Cognitive Diagnosis for Intelligent Education Systems. https://arxiv.org/abs/1908.08733
