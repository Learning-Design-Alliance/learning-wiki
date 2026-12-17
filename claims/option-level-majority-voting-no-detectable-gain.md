---
type: claim
title: "Option-level majority voting reached 89% X-type accuracy versus 87% for the best single model, a paired margin not distinguishable from zero, while the 96% oracle bound indicates substantial error complementarity"
description: "Option-level majority voting reached 89% X-type accuracy versus 87% for the best single model, a paired margin not distinguishable from zero, while the 96% oracle bound indicates substantial error complementarity"
id: option-level-majority-voting-no-detectable-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: ran-xinyan-2026
    resource: "https://doi.org/10.2196/111146"
    title: "Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146"
    author: Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: ran-xinyan-2026-2
    resource: "https://doi.org/10.2196/111146"
    title: "Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146"
    author: Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# Option-level majority voting reached 89% X-type accuracy versus 87% for the best single model, a paired margin not distinguishable from zero, while the 96% oracle bound indicates substantial error complementarity

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2`–`r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The 3-of-5 vote achieved 89% accuracy vs 87% for the best single model, but the paired difference of 2.00 percentage points was not distinguishable from zero (exact McNemar P=.29). [→ Ran Xinyan 2026](#ran-xinyan-2026)
`q2 i?` The item-level oracle was 96% (288/300), and sweeping the vote threshold traded omission against false selection monotonically. [→ Ran Xinyan 2026 (2)](#ran-xinyan-2026-2)

## Evidence

### Ran Xinyan 2026

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q2 · i?` · `associational · r2`

Exploratory ensemble analysis on the 300 Chinese X-type items, with an option counted as selected when at least 3 of 5 models selected it; paired comparison against the best single model (Kimi K3, 87%) on the same items.

> "The paired difference is 2.00 percentage points (95% CI −1.33 to 5.33; exact McNemar P=.29), which is not distinguishable from zero. Because the comparator was selected as the best of 5 models on these same data, this comparison is conservative for the ensemble."

### Ran Xinyan 2026 (2)

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q2 · i?` · `associational · r3`

Exploratory diagnostic on the same 300 Chinese X-type items. The threshold sweep showed the per-opportunity omission rate rising from 0.72% to 7.76% while the false-selection rate fell from 14.36% to 1.10% across thresholds 1 to 5.

> "The item-level oracle, which counts an item as correct if at least 1 model returned the complete correct answer set, was 96% (288/300), indicating substantial complementary errors across models."

## Discussion


## Related Claims
- [Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted](llm-x-type-accuracy-penalty-medical-exams.md) — related
- [Each generalised plait ensemble (SVM, KNN, DCT) beats the single classifier, majority-vote and stacking ensemble of the same type in perceived task-difficulty classification (e.g., SVM plait error 14.54%, KNN plait 12.84%), though the DCT plait does not beat SVM stacking](plait-ensemble-outperforms-single-and-standard-ensembles.md) — related
- [Regression models outperform classification models for predicting postgraduate public health students' academic performance, with Ensemble (Soft Voting) reaching 74.25% accuracy versus Random Forest's 71.43%](regression-outperforms-classification-ap-prediction.md) — related
- [Ensemble (Soft Voting) is the best regression model for predicting postgraduate public health students' CGPA, with the lowest MAE (0.3383), lowest RMSE (0.4316) and highest R² (0.3832)](ensemble-soft-voting-best-regression-ap.md) — related
- [Candidate selection is a second bottleneck: an oracle ranker over proposed candidates substantially raises proportional match, and plausibility checks reject some valid distractors](candidate-selection-loss-oracle-ranker.md) — related
- [ChatGPT-4 achieves passing-level accuracy on 300 ABFM-type practice questions, with correct response rates of 88.67% (Custom Robot) and 87.33% (Regular)](chatgpt4-passing-accuracy-abfm-practice-questions.md) — related
