---
type: strategy
id: stress-testing-and-instructor-review-before-classroom-use
title: Stress-test AI grading with distorted and morphed submissions and have instructors review awards, including full-credit responses, before classroom use
description: "The article recommends deliberately challenging synthetic inputs to expose unsupported credit before student grades depend on the system: \"Stress testing can expose unsupported awards before classroom use.\" Instructor..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: zammel-2026
    resource: "https://arxiv.org/abs/2611.22726"
    title: "Zammel, O., Soares, C., Carvalhido, F., & Kortemeyer, G. (2026). Stress Testing a Multimodal Large Language Model Grading Assistant on Kinematics Graph Reading. arXiv preprint. https://arxiv.org/abs/2611.22726"
    author: "Zammel, O., Soares, C., Carvalhido, F., & Kortemeyer, G"
---

# Stress-test AI grading with distorted and morphed submissions and have instructors review awards, including full-credit responses, before classroom use

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (3 for) · 2 studies (1 qualitative, 1 design), `q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
The article recommends deliberately challenging synthetic inputs to expose unsupported credit before student grades depend on the system: "Stress testing can expose unsupported awards before classroom use." Instructors should review criterion-level awards and explanations — including full-credit responses, since a graph regarded as uninterpretable may not be rejected by the model — and then clarify the exercise or grading policy and regrade to examine consequences.

## Design Implications

### Context
#### Requirements
- A pool of graded synthetic submissions with criterion-level awards and explanations available for inspection.
#### Constraints
- The proposed integrated review workflow (Fig. 11) has not been evaluated in this study.

### Target Learners
- instructors adopting AI grading assistants for graphical physics assessment

### Target Learning Goals
- reliable and physically justified grading of graph-based physics responses

## Claims

- [A severely distorted velocity–time graph received full credit despite disconnected and branching traces and an unclear zero-velocity reference](../claims/full-credit-award-distorted-kinematics-graph.md) [+W]
- [Partial-credit awards rested on numerical cutoffs applied without a specified coordinate convention, leaving the basis of fractional awards unresolved](../claims/unresolved-coordinate-convention-partial-credit.md) [+W]
- [AI grading errors concentrate in graphical tasks and include both false positives on incorrect equations and false negatives from misread sketches and labels](../claims/ai-grading-failure-modes-graphical-tasks.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Zammel, O., Soares, C., Carvalhido, F., & Kortemeyer, G. (2026). Stress Testing a Multimodal Large Language Model Grading Assistant on Kinematics Graph Reading. arXiv preprint. https://arxiv.org/abs/2611.22726
