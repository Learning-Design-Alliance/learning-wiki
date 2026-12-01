---
type: product
id: learning-knowledge-tracing
moved_from: [element/lkt-r-package-learnsphere-component]
title: Learning Knowledge Tracing
description: LKT is a logistic-regression learner-modeling framework released by Philip I.
product_kind: software
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: philip-i-pavlik-2021
    resource: "https://doi.org/10.1109/TLT.2021.3128569"
    title: "Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569"
    author: Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams
---

# Learning Knowledge Tracing

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 2 studies (1 associational, 1 design), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
LKT is a logistic-regression learner-modeling framework released by Philip I. Pavlik and colleagues as an R package and as a component for the LearnSphere learning-analytics platform.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **LKT R package and LearnSphere component for creating and comparing logistic regression learner models**: The LearnSphere LKT component implements the LKT framework as a unified system permitting easier creation and comparison of logistic regression models of correctness, and the authors released LKT as an easy-to-use R package. Table I summarizes 25 features currently supported in the LearnSphere and the R package, indicating whether each is adaptive and/or dynamic and how many nonlinear parameters it requires. (Philip I. Pavlik et al. (2021))
- **LKT R package with new automatic feature-search functions (buildLKTModel stepwise search and LKT-LASSO)**: The Logistic Knowledge Tracing (LKT) R package is a flexible model-building framework that 'subsumes many prior logistic models' and offers more than 30 research-based features crossed with student, knowledge component, and item components. This paper adds automatic feature selection: a buildLKTModel function performing forward, backward, or bidirectional stepwise search under objectives including BIC, AIC, AUC, R2, or RMSE, plus LKT-LASSO regularization via glmnet, with student-stratified crossvalidation support and a vignette of examples. (Philip I. Pavlik Jr. et al. (2023))

### Claims
- [Using performance on each individual question as features yields only a small improvement over a single-ability logistic regression model](../claims/small-gain-from-question-level-features.md) [~W]
- [Cross-validated LKT-LASSO logistic models retaining approximately 100 features outperformed DKT, SAKT, and IKT on all three tested datasets](../claims/lkt-search-outperforms-dkt-sakt-ikt.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569
<!-- merged 2026-10-10 from elements/lkt-r-package-learnsphere-component ("LKT R package and LearnSphere component for creating and comparing logistic regression learner models"), misfiled as a element and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- Philip I. Pavlik Jr. and Luke G. Eglington. (2023). Automated Search Improves Logistic Knowledge Tracing, Surpassing Deep Learning in Accuracy and Explainability. Journal of Educational Data Mining, Volume 15, No 3. https://cran.r-project.org/web/packages/LKT/vignettes/Examples.html

# LKT R package and LearnSphere component for creating and comparing logistic regression learner models

> **Element** · [All elements](index.md)
> **Evidence** · no claims cited

## Description
The LearnSphere LKT component implements the LKT framework as a unified system permitting easier creation and comparison of logistic regression models of correctness, and the authors released LKT as an easy-to-use R package. Table I summarizes 25 features currently supported in the LearnSphere and the R package, indicating whether each is adaptive and/or dynamic and how many nonlinear parameters it requires.

## Design Implications

### Context
#### Requirements
- Learner event data in DataShop format with outcome and optionally item id, times, and KC groupings
#### Constraints
- Some LKT framework features are not tested in the article due to the limits of space

### Target Learners
- researchers and modelers building adaptive learning systems

### Target Learning Goals
- creating, replicating, and comparing learner models of correctness

### Affordances
- [Lkt Logistic Knowledge Tracing Framework](../theories/lkt-logistic-knowledge-tracing-framework.md)

### Claims
<!- - Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] - ->
- 

## Related Elements
- 

## Examples
-

## Key Sources
- Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569
-->
