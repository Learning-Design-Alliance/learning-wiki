---
type: claim
title: A Random Forest model trained on baseline cognitive profiles classified AIT improvers with validation AUC 0.889 and was selected as the optimal model.
description: A Random Forest model trained on baseline cognitive profiles classified AIT improvers with validation AUC 0.889 and was selected as the optimal model.
id: random-forest-classified-ait-improvers-auc-0889
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: yuxiang-chen-2026
    resource: "https://doi.org/10.1186/s12909-026-09793-5"
    title: "Yuxiang Chen, Anna Zhao, Haoran Yang, Xia Yang, Tingting Cheng, Xianqi Rao, Jianzhong Zhou, Lin Li and Ziliang Li. (2026). The influence of anti-involution training on the critical thinking of young healthcare professionals in dental outpatient clinics: a pre-post quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09793-5"
    author: Yuxiang Chen, Anna Zhao, Haoran Yang, Xia Yang, Tingting Cheng, Xianqi Rao, Jianzhong Zhou, Lin Li and Ziliang Li
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# A Random Forest model trained on baseline cognitive profiles classified AIT improvers with validation AUC 0.889 and was selected as the optimal model.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Random Forest achieved average AUC 0.912 (training), 0.889 (validation), and 0.868 (test), and was judged the optimal model among nine classifiers. [→ Yuxiang Chen 2026](#yuxiang-chen-2026)

## Evidence

### Yuxiang Chen 2026

Yuxiang Chen, Anna Zhao, Haoran Yang, Xia Yang, Tingting Cheng, Xianqi Rao, Jianzhong Zhou, Lin Li and Ziliang Li. (2026). The influence of anti-involution training on the critical thinking of young healthcare professionals in dental outpatient clinics: a pre-post quasi-experimental study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09793-5

`q2 · i?` · `causal · r1`

Machine-learning modeling on the same dataset (n = 91, 5-fold cross-validation, 7:3 split) using LASSO-selected features; "the average AUC for the training set was 0.912 (0.843–0.980)" with calibration and DCA analyses supporting Random Forest selection. AUC is not an effect size.

> "The results revealed that the average AUC for the training set was 0.912 (0.843–0.980), while for the validation set, it was 0.889 (0.740–0.990). The AUC for the test set was 0.868 (0.731-1.000)"

## Discussion
Problems in the article itself, found on checking this page against it: Table 3 cannot be right: the seven post-training subscale means sum to 256.88, not the printed total of 261.747 (the pre-training means do sum to 249.93), so the total gain would be about 6.9, not 11.813; the SDs of the changes do not match the printed confidence intervals and p values; the self-confidence interval (-3.891 to -0.131) excludes zero while p = 0.075.

## Related Claims
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](mmla-k8-random-forest-best-performance.md) — a broader claim this one bears on
- [A random forest classified flagged versus non-flagged word problems with the best accuracy of five tested models (AUC = 0.75)](random-forest-best-auc-flagged-problems.md) — related
