---
type: strategy
id: mixture-modeling-stopping-criterion
title: Use mixture modeling of improving and wheel-spinning learners as a conceptual stopping criterion with probability thresholds
description: For the more general stopping problem beyond mastery — including detection of wheel-spinning learners who are unable to master a topic — the article proposes mixture modeling with one component for learners who are im...
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: radek-pelánek-2017
    resource: "https://doi.org/10.1007/978-3-319-93843-1_33"
    title: "Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33"
    author: Radek Pelánek
---

# Use mixture modeling of improving and wheel-spinning learners as a conceptual stopping criterion with probability thresholds

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (1 associational, 1 theoretical), `q1`–`q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
For the more general stopping problem beyond mastery — including detection of wheel-spinning learners who are unable to master a topic — the article proposes mixture modeling with one component for learners who are improving and eventually reach mastery and a second component for wheel-spinning learners. Estimating the probability that a learner belongs to each class 'leads to a stopping criterion where thresholds are probabilities with clear interpretation'.

## Design Implications

### Context
#### Requirements
- A mixture model with two components (improving learners who reach mastery versus wheel-spinning learners) fitted to learner data, from which class-membership probabilities can be estimated.
#### Constraints
- The article offers this as a conceptual direction building on prior mixture modeling of individual learning curves, without evaluating it in this paper.

### Target Learners
- learners in adaptive practice systems, including wheel-spinning learners

### Target Learning Goals
- deciding when to stop practice, including detecting learners who are unable to master a topic

## Claims

- [BKT applied to multi-degree knowledge data yields high guess and slip parameters and premature mastery declarations at the 0.95 threshold](../claims/bkt-premature-mastery-binary-assumption.md) [+W]
- [Commonly used mastery thresholds conflate the degree of achieved knowledge with the uncertainty of the knowledge estimate](../claims/mastery-threshold-conflates-knowledge-and-uncertainty.md) [+W]
- [Students who do not master a skill quickly in ASSISTments or the Cognitive Tutor are likely to struggle and will probably never master the skill](../claims/slow-mastery-predicts-never-mastering.md) [+W]

## Related Strategies

- [Alter intelligent tutoring system design to address wheel-spinning](its-design-alterations-wheel-spinning.md)

## Examples
-

## Key Sources
- Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33
