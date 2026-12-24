---
type: design
id: nyu-beliefs-panel-information-experiment
title: NYU information-experiment survey generating a panel of subjective beliefs about major-specific outcomes
description: An online survey administered to 501 NYU undergraduates (final sample 488) in May–June 2010, taking about 90 minutes and paying $30.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-24
sources:
  - id: matthew-wiswall-and-basit-zafar-2014
    resource: "https://www.newyorkfed.org/research/staff_reports/sr500"
    title: "Matthew Wiswall and Basit Zafar. (2014). Determinants of College Major Choice: Identification using an Information Experiment. Federal Reserve Bank of New York Staff Reports, no. 500. https://www.newyorkfed.org/research/staff_reports/sr500"
    author: Matthew Wiswall and Basit Zafar
---

# NYU information-experiment survey generating a panel of subjective beliefs about major-specific outcomes

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An online survey administered to 501 NYU undergraduates (final sample 488) in May–June 2010, taking about 90 minutes and paying $30. In an Initial Stage respondents reported population and self beliefs; in an Intermediate Stage respondents were "randomly selected to receive 1 of 4 possible information treatments"; in a Final Stage all received all treatment information and self beliefs were re-elicited. Beliefs covered earnings at three ages, earnings uncertainty thresholds, ability ranks, labor supply, marriage, and spousal outcomes, conditional on five major groups.

## Design Implications

### Context
#### Requirements
- Logical consistency checks (probabilities summing to 100) and no revision of prior answers after treatments
- Accurate population statistics computed from the Current Population Survey and the National Survey of College Graduates
#### Constraints
- Sample limited to full-time NYU freshmen, sophomores, and juniors who were at least 18 and US citizens, a high-ability group (mean SAT math 700)

### Target Learners
- undergraduate college students

### Learning Goals
- educational and occupational decision-making under uncertainty

### Claims
- [Information Treatment Logical Belief Updating](../claims/information-treatment-logical-belief-updating.md) [+M]

## Patterns Used
- [Assumption Surfacing and Revision](../patterns/assumption-surfacing-and-revision.md): structuring the survey as elicit initial beliefs about major-specific outcomes, then confront respondents with accurate population statistics via the information treatments, then re-eliciting self beliefs in the final stage to capture belief revision

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Initial Stage** (elicit beliefs): [Belief Inventory](../elements/belief-inventory.md). Report population and self beliefs about major-specific outcomes before receiving any information.
2. **Intermediate Stage** (information treatment): no wiki element named. Receive one randomly assigned information treatment confronting them with accurate population statistics.
3. **Final Stage** (revise beliefs): [Reassessment](../elements/reassessment.md). Receive all treatment information and re-report self beliefs to capture belief revision.

## Related Designs
- 

## Examples
-

## Key Sources
- Matthew Wiswall and Basit Zafar. (2014). Determinants of College Major Choice: Identification using an Information Experiment. Federal Reserve Bank of New York Staff Reports, no. 500. https://www.newyorkfed.org/research/staff_reports/sr500
