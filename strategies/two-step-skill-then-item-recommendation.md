---
type: strategy
id: two-step-skill-then-item-recommendation
title: Two-step skill-then-item recommendation for adaptive scheduling of multi-skill practice
description: "A proposed future scheduling recipe for settings where items involve multiple skills: first select the skill whose recall probability is closest to a given threshold, then select an item from the pool involving that s..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: choﬃn-2019
    resource: "https://arxiv.org/abs/1905.06873"
    title: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873"
    author: "Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J"
---

# Two-step skill-then-item recommendation for adaptive scheduling of multi-skill practice

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
A proposed future scheduling recipe for settings where items involve multiple skills: first select the skill whose recall probability is closest to a given threshold, then select an item from the pool involving that skill. The article writes: "We could think of a two-step recommendation strategy: ﬁrst, selecting the skill k⋆ whose recall probability is closest to a given threshold" — a strategy the authors say is consistent with the cognitive psychology literature — "and second, selecting an item among the pool of items that involve this skill".

## Design Implications

### Context
#### Requirements
- A student model that estimates current mastery and recall probability for any skill, such as DAS3H.
- An item pool tagged with skills via a q-matrix, from which items involving the selected skill can be drawn.
#### Constraints
- "it could be impossible to ﬁnd an item that involves only this skill k⋆"
- precocious skill reactivations can have a harmful impact on long-term memory; the authors propose as an alternative a score weighted by each skill's recall probability over skill combinations in the q-matrix.

### Target Learners
- students practicing mathematical skills with an adaptive spacing system

### Target Learning Goals
- long-term memory of skills rather than memorization of specific items

### Affordances
- [Das3H Student Learning Forgetting Model](../theories/knowledge-tracing-model-taxonomy.md)

## Claims

- [DAS3H outperforms DASH, IRT, MIRTb, PFA and AFM in AUC and NLL on three real-world educational datasets](../claims/das3h-outperforms-edm-models-three-datasets.md) [+W]
- [DASH trained on item-level versus KC-level practice history shows comparable AUC on ASSISTments 2012-2013](../claims/dash-items-vs-kc-comparable-auc.md) [~W]
- [Fitted DAS3H forgetting rates differ across skills: an exponents KC decays more than twice as fast as a shading KC](../claims/skill-specific-forgetting-rates-differ.md) [+W]
- [Estimating skill-specific practice-history parameters increases AUC by +0.03 to +0.04 over shared parameters](../claims/skill-specific-practice-parameters-increase-auc.md) [+W]

## Related Strategies

- [Spaced Retrieval Practice](spaced-retrieval-practice.md)
- [Spaced Repetition Scheduling](spaced-repetition-scheduling.md)

## Examples
-

## Key Sources
- Choﬃn, B., Popineau, F., Bourda, Y., & Vie, J.-J. (2019). DAS3H: Modeling Student Learning and Forgetting for Optimally Scheduling Distributed Practice of Skills. arXiv preprint. https://arxiv.org/abs/1905.06873
