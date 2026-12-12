---
type: strategy
id: test-student-modeling-across-multiple-tutor-datasets
title: Test new student modeling methods on data sets from multiple learning systems
description: The authors recommend evaluating new student modeling methods on data from more than one learning system, because a method that performs adequately in one tutor can fail in another.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
sources:
  - id: ryan-sjd-baker-2008
    resource: "https://learnlab.web.cmu.edu/datashop/"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven
---

# Test new student modeling methods on data sets from multiple learning systems

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (2 design), `q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The authors recommend evaluating new student modeling methods on data from more than one learning system, because a method that performs adequately in one tutor can fail in another. They argue "it is valuable to test new student modeling methods on data sets from different learning software (increasingly available in publicly accessible databases such as the PSLC DataShop)", citing their own Algebra result as the motivating case.

## Design Implications

### Context
#### Requirements
- Access to log data sets from more than one learning system, increasingly available through public repositories such as the PSLC DataShop.
#### Constraints
- 

### Target Learners
- Students using intelligent tutoring systems across different subject domains

### Target Learning Goals
- Generalizable student knowledge modeling across learning systems

## Claims

- [A student model that is easily ported to another ITS may still fail there, because student behaviour depends on domain, interface, and the system that generated training data, so ported models must be re-tested.](../claims/ported-models-context-sensitive-must-be-retested.md) [+M]
- [Truncating the contextual guess-and-slip training set yields significantly better prediction of future performance than the Dirichlet Priors approach in all three Cognitive Tutor data sets](../claims/contextual-trunc-beats-dirichlet-priors-three-tutors.md) [+M]
- [Truncation significantly improves prediction over the non-truncated contextual model in the Middle School and Algebra data sets but not in Geometry](../claims/truncation-beats-non-truncated-contextual-ms-algebra.md) [+W]

## Related Strategies

- Pslc Datashop Public Learner Log Repository
- [Use simulated students to test and compare adaptive-system strategies before engaging human students](simulated-students-pre-deployment-testing.md)

## Examples
-

## Key Sources
- Ryan S.J.d. Baker, Albert T. Corbett, Vincent Aleven. (2008). Improving Contextual Models of Guessing and Slipping with a Truncated Training Set. https://learnlab.web.cmu.edu/datashop/
