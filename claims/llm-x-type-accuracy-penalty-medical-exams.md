---
type: claim
title: Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted
description: Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted
id: llm-x-type-accuracy-penalty-medical-exams
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: ran-xinyan-2026
    resource: "https://doi.org/10.2196/111146"
    title: "Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146"
    author: Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian
    q: 3
    i: "?"
    kind: associational
    rigour: 2
---

# Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` After adjustment for model, language, discipline, and cohort, X-type accuracy was significantly lower than single-select accuracy (OR 0.17, 95% CI 0.11-0.26; P<.001). [→ Ran Xinyan 2026](#ran-xinyan-2026)

## Evidence

### Ran Xinyan 2026

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q3 · i?` · `associational · r2`

Cross-sectional benchmarking of 5 LLMs on 1644 items from 10 cohorts of the Chinese National Postgraduate Entrance Examination, analyzed with cluster-robust GEEs. Observed accuracy fell from 96.75% (single-select) to 84.23% (X-type), "a gap of 12.52 percentage points observed and 13.55 adjusted."

> "After adjustment for model, language, discipline, and cohort, X-type accuracy was significantly lower than single-select accuracy (reference-condition OR at GPT-5.6 Sol in Chinese 0.17, 95% CI 0.11‐0.26; P<.001; 16,426 responses, 1396 clusters)."

## Discussion


## Related Claims
- [Option-level majority voting reached 89% X-type accuracy versus 87% for the best single model, a paired margin not distinguishable from zero, while the 96% oracle bound indicates substantial error complementarity](option-level-majority-voting-no-detectable-gain.md) — related
- [LLM accuracy and strict omission on Chinese medical examination items show no significant Chinese-English language difference](no-language-effect-llm-chinese-english-medical-items.md) — related
- [All seven LLMs showed markedly lower accuracy on image-based than text-based DUS questions, with significant text-image gaps for five models but not Gemini or Claude](llms-lower-accuracy-image-based-dus-questions.md) — related
- [After opportunity standardization, LLM error direction on multiple-response items reverses from apparent omission dominance to a commission tilt (rate ratio 1.87)](opportunity-standardization-reverses-llm-error-direction.md) — related
- [Strict omission rates on medical multiple-response items do not differ significantly between the 5 evaluated LLMs](no-between-model-difference-strict-omission.md) — related
- [Accuracy on DUS questions is strongly sensitive to question format, highest for standard items (89.61%), lower for K-type items (75.71%), and lowest for visual items (55.56%)](dus-llm-accuracy-by-question-format.md) — related
