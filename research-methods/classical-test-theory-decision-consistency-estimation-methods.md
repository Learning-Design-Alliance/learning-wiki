---
type: research-method
id: classical-test-theory-decision-consistency-estimation-methods
moved_from: [theory/ctt-decision-consistency-methods-taxonomy]
title: Classical test theory decision consistency estimation methods
description: "The article organizes single-administration decision consistency estimation around three CTT methods: Livingston and Lewis (LL-DC), which assumes a beta-binomial distribution and uses effective test length; Peng-Subkoviak (PS-DC), a normal approximation extending Huynh's procedure; and Wolkowitz (W-"
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: wolkowitz-2024
    resource: "https://pareonline.net/getvn.asp?v=29&n=6"
    title: "Wolkowitz, A. A., & Smith, R. (2024). A Practical Comparison of Decision Consistency Estimates. Practical Assessment, Research & Evaluation, 29(6). https://pareonline.net/getvn.asp?v=29&n=6"
    author: "Wolkowitz, A. A., & Smith, R"
---

# Classical test theory decision consistency estimation methods

> **Research Method** · [All research methods](index.md)
> **Evidence** · 9 claims (7 for, 1 mixed, 1 against) · 2 studies (2 design), `q2` · 0 of 2 report an effect size · 9 claims rest on one study

## Description
The article organizes single-administration decision consistency estimation around three CTT methods: Livingston and Lewis (LL-DC), which assumes a beta-binomial distribution and uses effective test length; Peng-Subkoviak (PS-DC), a normal approximation extending Huynh's procedure; and Wolkowitz (W-DC), which uses 95% confidence intervals about observed scores. The article states "All three methods require total scores, reliability, and the cut score as input," with LL-DC additionally requiring minimum and maximum possible scores. Complexity of understanding ranges from high (LL-DC) to low (W-DC).

## Accounts
<!-- How each source describes or uses the method -->
- **Three classical test theory decision consistency estimation methods differing in assumptions and complexity**: The article organizes single-administration decision consistency estimation around three CTT methods: Livingston and Lewis (LL-DC), which assumes a beta-binomial distribution and uses effective test length; Peng-Subkoviak (PS-DC), a normal approximation extending Huynh's procedure; and Wolkowitz (W-DC), which uses 95% confidence intervals about observed scores. The article states "All three methods require total scores, reliability, and the cut score as input," with LL-DC additionally requiring minimum and maximum possible scores. Complexity of understanding ranges from high (LL-DC) to low (W-DC). (Wolkowitz et al. (2024))
- **Terminological framework distinguishing decision accuracy, decision consistency, and effective test length for score-based classifications**: A terminological framework for describing agreement statistics for classifications based on test scores. Accuracy 'refers to the extent to which the actual classifications of test-takers (on the basis oftheir single-form scores) agree with those that would be made on the basis of their true scores', while consistency 'refers to the agreement between the classifications based on two non-overlapping, equally difficult forms of the test'. Effective length is the precision-equivalent count of discrete dichotomous items. (Livingston et al. (1993))
- **A single-form estimation method for decision accuracy and decision consistency based on effective test length, a four-parameter beta true-score distribution, and conditional independence**: A psychometric estimation method that uses data from a single test form to estimate the accuracy and consistency of classifications based on test scores. The score's reliability is used to estimate its effective test length; 'The true-score distribution is estimated by fitting a four-parameter beta model,' and the agreement between classifications on two alternate forms 'is estimated by assuming conditional independence, given the true score.' (Livingston et al. (1993))
- **Livingston-Lewis single-form classification-accuracy estimation procedure and computer program**: A computer-implemented estimation procedure developed at Educational Testing Service, the fourth in a series of solutions to estimating classification accuracy and consistency from one test form. 'Ruth Mroczka and Marilyn Wingersky wrote the computer program.' It requires as input 'only the distribution of scores on one form, the minimum and maximum possible scores, the cut-points used for classification, and the reliability coefficient.' (Livingston et al. (1993))

### Claims
- [The LL-DC, PS-DC, and W-DC methods produce similar decision consistency estimates (within 0.044) for normally or close to normally distributed datasets](../claims/dc-methods-similar-normal-distributions.md) [+M]
- [For skewed datasets, W-DC and LL-DC produce similar and preferred estimates, while PS-DC diverges at high-frequency scores](../claims/dc-methods-skewed-data-w-dc-ll-dc-preferred.md) [+M]
- [Cohen's kappa can be low even when observed agreement is high, one reason it is not commonly used for pass/fail decision consistency](../claims/cohens-kappa-paradox-decision-consistency.md) [-W]
- [The greatest differences among the three DC estimates occur when the cut score is set at or near the mode of a skewed score distribution](../claims/dc-estimate-differences-largest-at-mode.md) [+M]
- [DC estimates tend to be lowest when the cut score is set at the peak of the score distribution, where inconsistent decisions are most likely](../claims/dc-lowest-at-score-distribution-peak.md) [+W]
- [In split-halves evaluations on four tests, the method's estimates of the percent consistently classified were within about one percentage point of actual values for most cut-points, with exceptions exceeding .02 on one test](../claims/classification-consistency-estimates-within-one-point.md) [+M]
- [The estimated effective test length decreases greatly as the specified possible score range narrows, while the estimated accuracy and consistency percentages are almost completely unaffected](../claims/effective-length-range-sensitive-accuracy-not.md) [+M]
- [Estimates of the conditional standard error of measurement are sensitive to the specified possible score range, decreasing at the extremes as the range narrows](../claims/csem-sensitive-to-possible-score-range.md) [~M]
- [Effective test length can be derived analytically from a score's mean, variance, and reliability coefficient, and it increases with the possible score range](../claims/effective-length-estimated-from-reliability.md) [+W]

## Related Research Methods
-

## Key Sources
- Wolkowitz, A. A., & Smith, R. (2024). A Practical Comparison of Decision Consistency Estimates. Practical Assessment, Research & Evaluation, 29(6). https://pareonline.net/getvn.asp?v=29&n=6
<!-- merged 2026-10-10 from theories/ctt-decision-consistency-methods-taxonomy ("Three classical test theory decision consistency estimation methods differing in assumptions and complexity"), misfiled as a theorie and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- Livingston, Samuel A.; Lewis, Charles. (1993). Estimating the Consistency and Accuracy of Classifications Based on Test Scores. Educational Testing Service. https://eric.ed.gov/?id=ED386492

# Three classical test theory decision consistency estimation methods differing in assumptions and complexity

> **Theory** · [All theories](index.md)
> **Evidence** · 5 claims (4 for, 1 against) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
The article organizes single-administration decision consistency estimation around three CTT methods: Livingston and Lewis (LL-DC), which assumes a beta-binomial distribution and uses effective test length; Peng-Subkoviak (PS-DC), a normal approximation extending Huynh's procedure; and Wolkowitz (W-DC), which uses 95% confidence intervals about observed scores. The article states "All three methods require total scores, reliability, and the cut score as input," with LL-DC additionally requiring minimum and maximum possible scores. Complexity of understanding ranges from high (LL-DC) to low (W-DC).

## Design Implications

### Context
#### Requirements
- Total scores, reliability, and the cut score for all three methods; LL-DC additionally requires the minimum and maximum possible scores on the exam
#### Constraints
- LL-DC assumes a beta-binomial distribution; PS-DC assumes bivariate normality and may be less accurate with non-normal data; W-DC makes a practical but non-theoretical assumption that a 95% confidence interval is best

### Target Learners
- measurement professionals
- classroom educators and other non-measurement professionals
- credentialing program staff

### Target Learning Objectives
- estimating and interpreting decision consistency indices for pass/fail exams
- selecting an appropriate DC estimation method for a given dataset

### Claims

- [Dc Methods Similar Normal Distributions](../claims/dc-methods-similar-normal-distributions.md) [+M]
- [Dc Methods Skewed Data W Dc Ll Dc Preferred](../claims/dc-methods-skewed-data-w-dc-ll-dc-preferred.md) [+M]
- [Cohen's kappa can be low even when observed agreement is high, one reason it is not commonly used for pass/fail decision consistency](../claims/cohens-kappa-paradox-decision-consistency.md) [-W]
- [The greatest differences among the three DC estimates occur when the cut score is set at or near the mode of a skewed score distribution](../claims/dc-estimate-differences-largest-at-mode.md) [+M]
- [DC estimates tend to be lowest when the cut score is set at the peak of the score distribution, where inconsistent decisions are most likely](../claims/dc-lowest-at-score-distribution-peak.md) [+W]

## Related Theories

- [Classical Test Theory (CTT) and its stated limitations](../research-methods/classical-test-theory.md)

## Examples

- [Target a decision consistency estimate of at least 0.85 for high stakes exams while interpreting lower values in light of cut score location, reliability, and population heterogeneity](../principles/validity-reliability-and-bias-in-classroom-assessment.md)
- [Select a DC estimation method based on score distribution shape, the user's measurement background, and the intended audience](../strategies/dc-method-selection-guidance.md)

## Key Sources
- Wolkowitz, A. A., & Smith, R. (2024). A Practical Comparison of Decision Consistency Estimates. Practical Assessment, Research & Evaluation, 29(6). https://pareonline.net/getvn.asp?v=29&n=6
-->
