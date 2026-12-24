---
type: claim
title: "In a grader that scores rubric dimensions first (REC-CBM), simulated corrections of those scores raised grade accuracy by 3 to 6 points, and wrong scores cut it by about 34 to 44 points"
description: "In a grader that scores rubric dimensions first (REC-CBM), simulated corrections of those scores raised grade accuracy by 3 to 6 points, and wrong scores cut it by about 34 to 44 points"
id: rec-cbm-intervention-faithfulness-asymmetry
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: chengshuai-zhao-2025
    resource: "https://doi.org/10.48550/arXiv.2605.27402"
    title: "Zhao, C., Zhang, F., Chaudhary, K. S., Li, Y., Ting, L. P.-Y., Chen, Y.-C., & Liu, H. (2026). REC-CBM: Rubric-Aware Error-Correction Concept Bottleneck Models for Trustworthy Open-Ended Grading. arXiv preprint. https://doi.org/10.48550/arXiv.2605.27402"
    author: "Zhao, C., Zhang, F., Chaudhary, K. S., Li, Y., Ting, L. P.-Y., Chen, Y.-C., & Liu, H."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In a grader that scores rubric dimensions first (REC-CBM), simulated corrections of those scores raised grade accuracy by 3 to 6 points, and wrong scores cut it by about 34 to 44 points

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Replacing the model's rubric scores with the correct labels raised grade accuracy from 0.70 to 0.75 on short answers, 0.64 to about 0.70 on essays and 0.72 to about 0.75 on reading-comprehension answers. Replacing them with wrong labels lowered it to 0.275, about 0.30 and about 0.28, and random labels lowered it by 32.5 points or more. [→ Chengshuai Zhao 2025](#chengshuai-zhao-2025)

## Evidence

### Chengshuai Zhao 2025

Zhao, C., Zhang, F., Chaudhary, K. S., Li, Y., Ting, L. P.-Y., Chen, Y.-C., & Liu, H. (2026). REC-CBM: Rubric-Aware Error-Correction Concept Bottleneck Models for Trustworthy Open-Ended Grading. arXiv preprint. https://doi.org/10.48550/arXiv.2605.27402

`q2 · i?` · `causal · r2`

The authors simulated an educator's corrections on three public grading datasets: they replaced the rubric scores the model was most confident about with the correct (oracle), wrong or random labels, up to 4, 8 and 7 dimensions, and recomputed the grade without retraining. No educator took part, so the result shows that the grade follows the rubric scores, not that teachers can or will find the scores that need correcting. No significance tests are reported.

> "Oracle stays at or above the no-intervention baseline on every dataset and saturates well before k=K"

## Discussion


## Related Claims
- [A grader that must score each rubric dimension before giving a grade (REC-CBM) matched human grades on 60% to 75% of written answers, more often than other rubric-based models and prompted language models](rec-cbm-best-task-accuracy-f1-every-backbone.md) — related
