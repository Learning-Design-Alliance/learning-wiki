---
type: strategy
id: calibrate-new-items-against-known-q-matrix-rows
title: Calibrate new items one at a time against items with known attribute requirements
description: "For tests whose Q-matrix is partly known, the article proposes learning unknown items against the known ones: \"once the attribute requirements of a subset of J − 1 items are known, one can calibrate other items, one a..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: liu-jingchen-2012
    resource: "https://doi.org/10.1177/0146621612456591"
    title: "Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591"
    author: Liu Jingchen, Xu Gongjun, and Ying Zhiliang
---

# Calibrate new items one at a time against items with known attribute requirements

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 2 studies (2 theoretical), `q1`–`q2` · 0 of 2 report an effect size · 3 claims rest on one study

## Description
For tests whose Q-matrix is partly known, the article proposes learning unknown items against the known ones: "once the attribute requirements of a subset of J − 1 items are known, one can calibrate other items, one at a time, using those known items." Each calibration minimizes the S-function over the unknown item's row only, which "requires 2K evaluations of the S-function and is therefore efficient."

## Design Implications

### Context
#### Requirements
- A subset of items whose attribute requirements are already known, for example expert-specified or previously calibrated items, within the DINA-model framework.
#### Constraints
- The article cautions that an estimated Q-matrix may not be an appropriate replacement of the a priori Q-matrix provided by the "expert" (such as exam makers), and can serve as validation as well as a method of calibration.

### Target Learners
- examinees in educational assessment programs where new items are calibrated against existing ones

### Target Learning Goals
- validating and calibrating item-attribute specifications used to diagnose examinees' skills

## Claims

- [Simulation shows the proposed estimator recovers the true Q-matrix 98 times out of 100 at sample size 500 and never misses it with larger samples](../claims/q-matrix-estimator-simulation-recovery.md) [+W]
- [The Q-matrix is identifiable under the DINA and DINO diagnostic classification models under stated completeness, discrimination, and items-per-attribute conditions](../claims/qmatrix-identifiability-dina-dino.md) [+W]
- [Q-matrix identifiability weakens without a complete matrix or known guessing parameters, and some Q-matrices cannot be distinguished from alternatives](../claims/q-matrix-identifiability-weaker-conditions.md) [~W]

## Related Strategies

- [Use calibrated Rasch item banks to enable equated repeat testing and potential computer adaptive testing of therapist competence](calibrated-item-bank-repeat-adaptive-testing.md)

## Examples
-

## Key Sources
- Liu Jingchen, Xu Gongjun, and Ying Zhiliang. (2012). Data-Driven Learning of Q-Matrix. Applied Psychological Measurement, 36(7), 548-564. https://doi.org/10.1177/0146621612456591
