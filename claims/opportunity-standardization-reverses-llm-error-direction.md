---
type: claim
title: After opportunity standardization, LLM error direction on multiple-response items reverses from apparent omission dominance to a commission tilt (rate ratio 1.87)
description: After opportunity standardization, LLM error direction on multiple-response items reverses from apparent omission dominance to a commission tilt (rate ratio 1.87)
id: opportunity-standardization-reverses-llm-error-direction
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
    rigour: 3
  - id: ran-xinyan-2026-2
    resource: "https://doi.org/10.2196/111146"
    title: "Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146"
    author: Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian
    q: 3
    i: "?"
    kind: associational
    rigour: 2
---

# After opportunity standardization, LLM error direction on multiple-response items reverses from apparent omission dominance to a commission tilt (rate ratio 1.87)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2`–`r3` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` The per-opportunity false-selection rate (6.69%) was roughly twice the per-opportunity omission rate (3.57%; rate ratio 1.87, 95% CI 1.28-2.74; adjusted OR 0.38, P=.002). [→ Ran Xinyan 2026](#ran-xinyan-2026)
`q3 i?` The omission-bias index independently verified the commission tilt (pooled OBI −0.039, 95% CI −0.062 to −0.018). [→ Ran Xinyan 2026 (2)](#ran-xinyan-2026-2)

## Evidence

### Ran Xinyan 2026

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q3 · i?` · `associational · r3`

Option-level GEE analysis of 12,000 option-opportunity records from 3000 evaluable X-type responses, clustered by item. X-type items averaged "2.79 correct vs 1.21 incorrect options per item, a 2.3-fold imbalance in error opportunities" that drove the raw omission dominance.

> "A total of 299 omissions arose from 8380 omission opportunities (3.57%; 95% CI 3.19%‐3.99%), whereas 242 false selections arose from 3620 false-selection opportunities (6.69%; 95% CI 5.92%‐7.55%), and the error rate per false-selection opportunity was roughly twice that per omission opportunity (rate ratio 1.87, 95% CI 1.28‐2.74; adjusted OR 0.38, 95% CI 0.20‐0.70; P=.002; 12,000 option opportunities, 300 clusters)"

### Ran Xinyan 2026 (2)

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q3 · i?` · `associational · r2`

The OBI, defined as the within-response proportion of correct options omitted minus the proportion of incorrect options selected, was negative pooled across conditions; a bounding analysis gave an unconditional mean of −0.028, still negative.

> "Pooled across conditions it was −0.039 with 95% CI −0.062 to −0.018 based on 2580 contributing responses, while 420 responses were undefined because the key exhausted all options."

## Discussion


## Related Claims
- [The commission tilt holds in the balanced-opportunity answer-key stratum (rate ratio 3.00) and does not change significantly with answer-key size](commission-tilt-balanced-opportunity-stratum.md) — a narrower finding that bears on this claim
- [Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted](llm-x-type-accuracy-penalty-medical-exams.md) — related
- [Strict omission rates on medical multiple-response items do not differ significantly between the 5 evaluated LLMs](no-between-model-difference-strict-omission.md) — related
- [LLM accuracy and strict omission on Chinese medical examination items show no significant Chinese-English language difference](no-language-effect-llm-chinese-english-medical-items.md) — related
- [Errors of commission on the first test predicted better final-test recall than errors of omission](commission-errors-better-final-recall-than-omission.md) — related
