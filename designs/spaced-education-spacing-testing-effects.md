---
type: design
id: spaced-education-spacing-testing-effects
title: Spaced education as a strategy combining the spacing effect and the testing effect
description: "Spaced education is a learning strategy that 'harnesses the spacing effect and the testing effect to enhance learning'."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: grad-2021
    resource: "https://doi.org/10.1007/s10459-020-10020-z"
    title: "Grad, R., Leger, D., Kaczorowski, J., Schuster, T., Adler, S., Aman, M., Archibald, D., Beaulieu, M.-C., Chmelicek, J., Cornelissen, E., Delleman, B., Hadj-Mimoune, S., Horvey, S., Macaluso, S., Mintsioulis, S., Murdoch, S., Ng, B., Papineau, A., Rangwala, S., Rousseau, M., Rudkin, T., Schabort, I., Schultz, K., Snow, P., Wong, E., Wu, P., Brailovsky, C. (2021). Does spaced education improve clinical knowledge among Family Medicine residents? A cluster randomized controlled trial. Advances in Health Sciences Education, 26, 771–783. https://doi.org/10.1007/s10459-020-10020-z"
    author: Grad, R., Leger, D., Kaczorowski, J., Schuster, T., Adler, S., Aman, M., Archibald, D., Beaulieu, M.-C., Chmelicek, J., Cornelissen, E., Delleman, B., Hadj-Mimoune, S., Horvey, S., Macaluso, S., Mintsioulis, S., Murdoch, S., Ng, B., Papineau, A., Rangwala, S., Rousseau, M., Rudkin, T., Schabort, I., Schultz, K., Snow, P., Wong, E., Wu, P., Brailovsky, C
---

# Spaced education as a strategy combining the spacing effect and the testing effect

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Spaced education is a learning strategy that 'harnesses the spacing effect and the testing effect to enhance learning'. The spacing effect holds that spaced encounters 'improve learning retention when compared with mass distribution of the same information'; the testing effect holds that retrieved information is 'better retained than information that is simply studied'. This trial operationalized it as mobile-app alerts prompting case completion and review.

## Design Implications

### Context
#### Requirements
- Distributed (spaced) repeated encounters with learning content over time rather than massed presentation
- Retrieval practice through test questions with feedback rather than passive study
#### Constraints
- In this trial, delivery through mobile-app alerts over 67 weeks produced no significant improvement in certification examination scores among Family Medicine residents

### Target Learners
- Family Medicine residents
- medical students
- practicing physicians

### Learning Goals
- clinical knowledge acquisition
- knowledge retention

### Claims
- [Spaced Education Alerts No Significant Clinical Knowledge Gain](../claims/spaced-education-alerts-no-significant-clinical-knowledge-gain.md) [~M]

## Patterns Used
- [Spaced Learning](../patterns/spaced-learning.md): distributing case-completion and review encounters across 67 weeks of mobile-app alerts instead of massed presentation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Alert prompt** (Trigger): no wiki element named. Receives a mobile-app alert prompting them to complete a case and review.
2. **Case completion** (Retrieve): [Retrieval Practice](../elements/retrieval-practice.md). Answers test questions on clinical cases, retrieving knowledge rather than passively studying.
3. **Feedback** (Correct): [Provide Feedback](../elements/provide-feedback.md). Gets feedback on their test-question answers.
4. **Spaced re-encounter** (Revisit): [Spaced Learning](../elements/spaced-learning.md). Repeats case-completion and review encounters distributed across 67 weeks instead of massed presentation.

## Principles Applied
- [Spaced Learning](../principles/spaced-learning.md)
- [Retrieval Practice](../principles/retrieval-practice.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Grad, R., Leger, D., Kaczorowski, J., Schuster, T., Adler, S., Aman, M., Archibald, D., Beaulieu, M.-C., Chmelicek, J., Cornelissen, E., Delleman, B., Hadj-Mimoune, S., Horvey, S., Macaluso, S., Mintsioulis, S., Murdoch, S., Ng, B., Papineau, A., Rangwala, S., Rousseau, M., Rudkin, T., Schabort, I., Schultz, K., Snow, P., Wong, E., Wu, P., Brailovsky, C. (2021). Does spaced education improve clinical knowledge among Family Medicine residents? A cluster randomized controlled trial. Advances in Health Sciences Education, 26, 771–783. https://doi.org/10.1007/s10459-020-10020-z
