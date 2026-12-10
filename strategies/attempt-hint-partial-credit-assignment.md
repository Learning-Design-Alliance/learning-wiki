---
type: strategy
id: attempt-hint-partial-credit-assignment
title: Assign partial credit scores from attempt counts and hint requests
description: "A concrete recipe for converting tutoring system response data into partial credit: the score moves toward zero as a student makes more attempts or requests more hints, and moves toward one when a student asks for no..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: wang-2013
    resource: "https://doi.org/10.1007/978-3-642-39112-5_19"
    title: "Wang, Y., & Heffernan, N. (2013). Extending Knowledge Tracing to Allow Partial Credit: Using Continuous versus Binary Nodes. Artificial Intelligence in Education (AIED 2013), Lecture Notes in Computer Science vol. 7926. https://doi.org/10.1007/978-3-642-39112-5_19"
    author: "Wang, Y., & Heffernan, N"
---

# Assign partial credit scores from attempt counts and hint requests

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (1 for, 2 mixed) · 3 studies (1 causal, 1 associational, 1 design), `q2`–`q3` · 0 of 3 report an effect size · 3 claims rest on one study

## Description
A concrete recipe for converting tutoring system response data into partial credit: the score moves toward zero as a student makes more attempts or requests more hints, and moves toward one when a student asks for no hints and needs only a second attempt. The article characterizes this as "a simple (non-optimized) method for assigning partial credit" used to produce the input for the KTPC model.

## Design Implications

### Context
#### Requirements
- Per-question records of attempt counts and hint requests for each student.
#### Constraints
- The method is non-optimized; the article does not claim it is an optimal scoring function.

### Target Learners
- students using intelligent tutoring systems

### Target Learning Goals
- converting response logs into continuous performance scores for student modeling

## Claims

- [A Knowledge Tracing model using partial credit input (KTPC) outperforms the original Knowledge Tracing model (OKT) reliably on real data](../claims/ktpc-outperforms-okt.md) [+W]
- [Most ASSISTment online metrics correlate significantly with MCAS scores; Attempt_Count and Avg_Question_Time do not](../claims/assistment-metrics-mcas-correlations.md) [~W]
- [Students rarely request on-demand hints in this tutor, with no significant differences between conditions or proficiency groups](../claims/on-demand-hint-requests-rare-and-equivalent.md) [~W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Wang, Y., & Heffernan, N. (2013). Extending Knowledge Tracing to Allow Partial Credit: Using Continuous versus Binary Nodes. Artificial Intelligence in Education (AIED 2013), Lecture Notes in Computer Science vol. 7926. https://doi.org/10.1007/978-3-642-39112-5_19
