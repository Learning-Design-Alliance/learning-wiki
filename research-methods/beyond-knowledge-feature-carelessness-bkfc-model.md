---
type: research-method
id: beyond-knowledge-feature-carelessness-bkfc-model
title: Beyond-Knowledge Feature Carelessness (BKFC) model
description: "The BKFC model operationalizes carelessness as errors where \"the mistake appears to be unrelated to their level of knowledge,\" rather than as mistakes made despite having knowledge."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
---

# Beyond-Knowledge Feature Carelessness (BKFC) model

> **Research Method** · [All research methods](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (2 associational), `q2`–`q3` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The BKFC model operationalizes carelessness as errors where "the mistake appears to be unrelated to their level of knowledge," rather than as mistakes made despite having knowledge. It estimates knowledge with Performance Factor Analysis, which handles multi-skill items, then fits a logistic regression combining the PFA estimate with seventeen behavioral features distilled from log data; the behavioral contribution ω is inverted to yield a probability of carelessness for incorrect answers. In this study it was applied to a decimal learning game dataset for comparison with contextual slip approaches.

## Accounts
<!-- How each source describes or uses the method -->
- **Beyond-Knowledge Feature Carelessness (BKFC) model**: The BKFC model operationalizes carelessness as errors where "the mistake appears to be unrelated to their level of knowledge," rather than as mistakes made despite having knowledge. It estimates knowledge with Performance Factor Analysis, which handles multi-skill items, then fits a logistic regression combining the PFA estimate with seventeen behavioral features distilled from log data; the behavioral contribution ω is inverted to yield a probability of carelessness for incorrect answers. In this study it was applied to a decimal learning game dataset for comparison with contextual slip approaches. (Jiayi Zhang et al. (2025))
- **Machine-learned REPTree carelessness detector for science inquiry, validated at the student level**: An automated detector that predicts whether a student's incorrect answer was due to lack of knowledge or not, built from BKT-derived training labels and clip features (73 features per clip) using the REPTree decision-tree algorithm. Cross-validated at the student level, "REPTree outperformed linear regression, achieving better cross-validated correlation (r=0.62 for REPTree, r=0.56 for linear regression)". The resulting tree used three variables: P(Ln-1), the cumulated count of consecutive single-variable-differing trials, and the sum of timing for variable changes while constructing hypotheses. It serves as the validated model applied in the discovery-with-models analysis. (Arnon Hershkovitz et al. (2011))

### Claims
- [Carelessness detected by the BKFC model is negatively and significantly associated with post-test scores, controlling for final knowledge level](../claims/bkfc-carelessness-negative-posttest-association.md) [+M]
- [BKFC-detected carelessness is negatively correlated with carelessness detected by the contextual slip approaches](../claims/bkfc-contextual-slip-estimate-divergence.md) [+M]
- [Carelessness among middle school students in a science inquiry microworld is detected in roughly 8% of clip-level errors and 12% of student-level errors, lower than previously reported levels in mathematics contexts](../claims/carelessness-science-inquiry-lower-than-math.md) [+M]

## Related Research Methods
-

## Key Sources
- Jiayi Zhang, Ryan S. Baker, Namrata Srivastava, Jaclyn Ocumpaugh, Caitlin Mills, Bruce M. McLaren. (2025). Carelessness Detection using Performance Factor Analysis: A New Operationalization with Unexpectedly Different Relationship to Learning. arXiv. https://arxiv.org/abs/2503.04737
- Arnon Hershkovitz, Ryan S.J.d. Baker, Janice Gobert, Michael Wixon, Michael Sao Pedro. (2011). Discovery with Models: A Case Study on Carelessness in Computer-based Science Inquiry. https://www.educationaldatamining.org/
