---
type: claim
title: "A grader that must score each rubric dimension before giving a grade (REC-CBM) matched human grades on 60% to 75% of written answers, more often than other rubric-based models and prompted language models"
description: "A grader that must score each rubric dimension before giving a grade (REC-CBM) matched human grades on 60% to 75% of written answers, more often than other rubric-based models and prompted language models"
id: rec-cbm-best-task-accuracy-f1-every-backbone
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
    kind: design
    rigour: 2
---

# A grader that must score each rubric dimension before giving a grade (REC-CBM) matched human grades on 60% to 75% of written answers, more often than other rubric-based models and prompted language models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across three datasets and five underlying language models, REC-CBM had higher grade accuracy (0.602 to 0.746) and macro-F1 (0.466 to 0.615) than four other concept bottleneck models in all 15 comparisons. Its median macro-F1 gain over a standard concept bottleneck model was 6.3, 1.9 and 1.9 points on the three datasets. General language models prompted without training reached accuracies of only 0.070 to 0.561. [→ Chengshuai Zhao 2025](#chengshuai-zhao-2025)

## Evidence

### Chengshuai Zhao 2025

Zhao, C., Zhang, F., Chaudhary, K. S., Li, Y., Ting, L. P.-Y., Chen, Y.-C., & Liu, H. (2026). REC-CBM: Rubric-Aware Error-Correction Concept Bottleneck Models for Trustworthy Open-Ended Grading. arXiv preprint. https://doi.org/10.48550/arXiv.2605.27402

`q2 · i?` · `design · r2`

Benchmark evaluation on Mohler, ASAP 2.0, and MOCHA datasets with five PLM backbones and three baseline classes (fine-tuned PLMs, prompted LLMs, SOTA CBMs). The datasets hold 2,273 short computer science answers, 17,292 essays and 31,069 reading-comprehension answers, split 7:2:1 into training, development and test sets, with results averaged over five random seeds. REC-CBM also predicted the rubric-dimension scores best in 14 of 15 cases. Against ordinary fine-tuned models that show no rubric scores, the advantage was smaller and not uniform: in the results table the ordinary model had the higher macro-F1 for BERT and T5-Base on the essays and for T5-Base on the short answers. With RoBERTa, the strongest ordinary model, REC-CBM led by 0.7, 1.9 and 1.6 macro-F1 points. No significance tests are reported, and the rubric-dimension labels were drafted by language models and then checked by three experts.

> "REC-CBM wins every task-F1 and task-accuracy cell against the other four CBM baselines (15/15 each), and wins concept F1 in 14 of the 15 cells"

## Discussion


## Related Claims
- [In a grader that scores rubric dimensions first (REC-CBM), simulated corrections of those scores raised grade accuracy by 3 to 6 points, and wrong scores cut it by about 34 to 44 points](rec-cbm-intervention-faithfulness-asymmetry.md) — related
