---
type: research-method
id: dina-and-dino-cognitive-diagnostic-models
moved_from: [element/dina-dino-tdcm-element]
title: DINA and DINO cognitive diagnostic models
description: "The article identifies the DINA model and the DINO model as \"two typical theoretical diagnostic classification models\"."
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: kang-xue-2021
    resource: "https://www.frontiersin.org/journals/psychology"
    title: "Kang Xue, Laine Bradshaw. (2021). A semi-supervised learning-based diagnostic classification method using artificial neural networks. Frontiers in Psychology, 11, 3992. https://www.frontiersin.org/journals/psychology"
    author: Kang Xue, Laine Bradshaw
---

# DINA and DINO cognitive diagnostic models

> **Research Method** · [All research methods](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article identifies the DINA model and the DINO model as "two typical theoretical diagnostic classification models". Each TDCM makes different assumptions about the relationship between a student's response pattern and attribute profile. In this article they serve as the theoretical models combined with ANNs in the semi-supervised framework.

## Accounts
<!-- How each source describes or uses the method -->
- **DINA and DINO models as typical theoretical diagnostic classification models**: The article identifies the DINA model and the DINO model as "two typical theoretical diagnostic classification models". Each TDCM makes different assumptions about the relationship between a student's response pattern and attribute profile. In this article they serve as the theoretical models combined with ANNs in the semi-supervised framework. (Kang Xue (2021))
- **The DINA model is a cognitive diagnosis model that assesses the presence or absence of multiple fine-grained skills using a conjunctive, stochastic decision rule.**: The DINA model represents examinee skills as a vector of binary latent variables and uses a Q-matrix to identify the skills required for each item. A correct response requires the presence of all prescribed skills for the item, with noise introduced by slip and guessing parameters. The model is parsimonious, requiring only two parameters per item regardless of the number of attributes, and has been shown to provide good model fit. (Jimmy de la Torre (2009))

### Claims
- [A semi-supervised ANN method combining DINA and DINO achieves appreciated classification performance across test conditions, especially when diagnostic quality is not high or the Q-matrix contains misspecified elements](../claims/semi-supervised-ann-cdm-robust-classification.md) [+W]
- [Misspecification of theoretical diagnostic classification models and inaccurate Q-matrices impact classification accuracy](../claims/tdcm-qmatrix-misspecification-hurts-classification.md) [~W]

## Related Research Methods
-

## Key Sources
- Kang Xue, Laine Bradshaw. (2021). A semi-supervised learning-based diagnostic classification method using artificial neural networks. Frontiers in Psychology, 11, 3992. https://www.frontiersin.org/journals/psychology
<!-- merged 2026-10-10 from elements/dina-dino-tdcm-element ("DINA and DINO models as typical theoretical diagnostic classification models"), misfiled as a element and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474

# DINA and DINO models as typical theoretical diagnostic classification models

> **Element** · [All elements](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article identifies the DINA model and the DINO model as "two typical theoretical diagnostic classification models". Each TDCM makes different assumptions about the relationship between a student's response pattern and attribute profile. In this article they serve as the theoretical models combined with ANNs in the semi-supervised framework.

## Design Implications

### Context
#### Requirements
- A Q-matrix and diagnostic assessment response data are needed to apply these models for classifying latent attribute profiles
#### Constraints
- 

### Target Learners
- students assessed with diagnostic classification assessments

### Target Learning Goals
- classification of students' latent attribute profiles from diagnostic assessment responses

### Affordances
- [Semi Supervised Ann Cdm Framework](semi-supervised-ann-framework-combining-anns-with-dina-and-dino-diagnostic-classification.md)

## Claims

- [A semi-supervised ANN method combining DINA and DINO achieves appreciated classification performance across test conditions, especially when diagnostic quality is not high or the Q-matrix contains misspecified elements](../claims/semi-supervised-ann-cdm-robust-classification.md) [+W]
- [Misspecification of theoretical diagnostic classification models and inaccurate Q-matrices impact classification accuracy](../claims/tdcm-qmatrix-misspecification-hurts-classification.md) [~W]

## Related Elements
- 

## Examples
-

## Key Sources
- Kang Xue, Laine Bradshaw. (2021). A semi-supervised learning-based diagnostic classification method using artificial neural networks. Frontiers in Psychology, 11, 3992. https://www.frontiersin.org/journals/psychology
-->
