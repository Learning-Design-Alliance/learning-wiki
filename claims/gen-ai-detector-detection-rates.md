---
type: claim
title: "The Gen-AI detector classifies assisted responses robustly within and across semesters and flags 20.87% of post-Gen-AI responses as potentially assisted"
description: "The Gen-AI detector classifies assisted responses robustly within and across semesters and flags 20.87% of post-Gen-AI responses as potentially assisted"
id: gen-ai-detector-detection-rates
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: shengran-guo-2026
    resource: "https://arxiv.org/abs/2610.41215"
    title: "Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215"
    author: Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The Gen-AI detector classifies assisted responses robustly within and across semesters and flags 20.87% of post-Gen-AI responses as potentially assisted

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The detector achieves .959 accuracy and .960 F1 on held-out within-semester testing and .951 accuracy cross-semester, and identifies 2,896 of 13,874 post-Gen-AI responses (20.87%) as potentially assisted. [→ Shengran Guo 2026](#shengran-guo-2026)

## Evidence

### Shengran Guo 2026

Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215

`q2 · i?` · `design · r2`

Application of the trained Gen-AI Detector to F22–F24 responses; the article prints the flagged count and per-semester rates of 13.40% to 23.85%. Table 1 separately reports within-semester testing accuracy .959 and F1 .960 (N=1,004) and cross-semester accuracy .951 (N=11,458). No effect size.

> "At a threshold of .5, it identifies 2,896 of 13,874 responses (20.87%) as potentially assisted, with semester-level rates ranging from 13.40% to 23.85%."

## Discussion

## Related Claims

- [Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions](ai-detection-unreliable-biased-high-stakes.md) — the general claim this finding bears on, with the studies behind it
- [The stylometric detector misclassified 4 of 18 independently authored documents as GPT-assisted (FPR 22.2%) and 2 of 18 GPT-assisted documents (FNR 11.1%), with wide confidence intervals](stylometric-detector-fpr-22-fnr-11.md) — related
- [Random Forest using nine interpretable stylometric features detects GPT-assisted student writing with held-out ROC-AUC of 0.870 and F1 of 0.842](stylometric-features-detect-gpt-assisted-writing-rf-auc-0870.md) — related
- [Instructors and teaching assistants detect AI-generated code with only 69% accuracy and a 22% false positive rate, with large variability between raters](instructor-ai-detection-insufficient.md) — related
