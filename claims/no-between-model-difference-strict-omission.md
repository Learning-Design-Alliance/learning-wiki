---
type: claim
title: Strict omission rates on medical multiple-response items do not differ significantly between the 5 evaluated LLMs
description: Strict omission rates on medical multiple-response items do not differ significantly between the 5 evaluated LLMs
id: no-between-model-difference-strict-omission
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

# Strict omission rates on medical multiple-response items do not differ significantly between the 5 evaluated LLMs

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Adjusted ORs across models spanned 0.87 to 1.18 with all confidence intervals including 1, and no pairwise comparison survived Holm correction (smallest adjusted P=.46). [→ Ran Xinyan 2026](#ran-xinyan-2026)

## Evidence

### Ran Xinyan 2026

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q3 · i?` · `associational · r2`

Between-model GEE comparison of strict omission across 10 model-language conditions (3000 X-type responses, 300 clusters). Strict omission rates ranged from 5.67% (GPT-5.6 Sol, English) to 10.67% (Kimi K3, English).

> "With GPT-5.6 Sol in Chinese as reference, adjusted ORs across models spanned 0.87 to 1.18 with all confidence intervals including 1 (3000 responses, 300 clusters; Table 2), and no pairwise comparison survived Holm correction, with the smallest adjusted P value equal to .46."

## Discussion


## Related Claims
- [LLM accuracy and strict omission on Chinese medical examination items show no significant Chinese-English language difference](no-language-effect-llm-chinese-english-medical-items.md) — related
- [After opportunity standardization, LLM error direction on multiple-response items reverses from apparent omission dominance to a commission tilt (rate ratio 1.87)](opportunity-standardization-reverses-llm-error-direction.md) — related
- [Inter-model agreement is moderate, indicating models do not consistently identify the same questions correctly](moderate-inter-model-agreement-endodontic-questions.md) — related
- [LLM accuracy on multilingual medical multiple-choice questions varies substantially by model, with Claude-Sonnet-3.7 highest (87%) and open models lowest (64%-73%)](llm-accuracy-varies-by-model-medical-mcq.md) — related
- [Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted](llm-x-type-accuracy-penalty-medical-exams.md) — related
- [The commission tilt holds in the balanced-opportunity answer-key stratum (rate ratio 3.00) and does not change significantly with answer-key size](commission-tilt-balanced-opportunity-stratum.md) — related
