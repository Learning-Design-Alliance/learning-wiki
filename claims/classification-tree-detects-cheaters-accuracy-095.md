---
type: claim
title: A classification tree combining process-data indicators detects cheaters with 0.95 accuracy but low sensitivity (0.42) and high specificity (0.99)
description: A classification tree combining process-data indicators detects cheaters with 0.95 accuracy but low sensitivity (0.42) and high specificity (0.99)
id: classification-tree-detects-cheaters-accuracy-095
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: ranger-j-2020
    title: Ranger J 2020
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: ranger-j-2020-2
    title: Ranger J 2020 (2)
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# A classification tree combining process-data indicators detects cheaters with 0.95 accuracy but low sensitivity (0.42) and high specificity (0.99)

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A pruned classification tree with six splits classified 0.95 of examinees correctly, detecting 28 of 66 cheaters (sensitivity 0.42) with seven false alarms among 667 regular respondents (specificity 0.99). [→ Ranger J 2020](#ranger-j-2020)
`q2 i?` The N2 statistic (number of revisions at last change) was the most important predictor in the pruned tree. [→ Ranger J 2020 (2)](#ranger-j-2020-2)

## Evidence

### Ranger J 2020

Ranger J, Schmidt N and Wolgast A (2020) The Detection of Cheating on E-Exams in Higher Education—The Performance of Several Old and Some New Indicators. Front. Psychol. 11:568825. https://doi.org/10.3389/fpsyg.2020.568825

`q2 · i?` · `causal · r2`

Classification-tree analysis (rpart, Gini, 0/1 loss, weighted cases) of the field-experiment data; specificity was 0.99 with seven of 667 regular respondents misclassified. Accuracy, sensitivity and specificity are printed; no effect size.

> "The pruned classiﬁcation tree classiﬁed 0.95 of the examinees in the original (unweighted) sample correct ly. Altogether 28 of the 66 cheaters were detected (sensitivity: 0.42)."

### Ranger J 2020 (2)

Ranger J, Schmidt N and Wolgast A (2020) The Detection of Cheating on E-Exams in Higher Education—The Performance of Several Old and Some New Indicators. Front. Psychol. 11:568825. https://doi.org/10.3389/fpsyg.2020.568825

`q2 · i?` · `causal · r2`

Relative-importance analysis of the pruned cheater-detection tree; the article reports the N2 revision indicator as most important. No effect size is printed.

> "The importance of the variables in the pruned tree is given in Table 4, upper part. The N2 statistic was most important."

## Discussion


## Related Claims
- [A classification tree identifies the specific form of cheating with 0.93 accuracy, separating general form before specific variants](classification-tree-identifies-cheating-form-093.md) — related
- [Default random forest settings classify only 16% of DFW students correctly in Sample 1, and tuning the decision threshold raises DFW accuracy to 43%](default-rf-poor-dfw-tuning-raises-43-percent.md) — related
- [Response-time indicators detect pre-knowledge cheating but not test collusion in e-exams](response-time-indicators-detect-pre-knowledge.md) — related
- [Response-revision indicators detect test collusion in e-exams, with wrong-to-right changes in the last revision (NC2) performing best](revision-indicators-detect-test-collusion.md) — related
