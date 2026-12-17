---
type: claim
title: LLM accuracy and strict omission on Chinese medical examination items show no significant Chinese-English language difference
description: LLM accuracy and strict omission on Chinese medical examination items show no significant Chinese-English language difference
id: no-language-effect-llm-chinese-english-medical-items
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
---

# LLM accuracy and strict omission on Chinese medical examination items show no significant Chinese-English language difference

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r3` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` The adjusted OR for English vs Chinese on strict omission was 0.65 (95% CI 0.42-1.02; P=.06), and paired within-item accuracy differences of −0.06 to +1.22 percentage points were none significant after Holm correction. [→ Ran Xinyan 2026](#ran-xinyan-2026)

## Evidence

### Ran Xinyan 2026

Ran Xinyan, Yin Haolin, Yang Yueming, Duan Shanshan, Luo Xia, Liu Yang, Liao Mengqian. (2026). Error Direction of Large Language Models on Medical Multiple-Response Questions: Opportunity-Standardized Benchmark Study. JMIR Medical Education. https://doi.org/10.2196/111146

`q3 · i?` · `associational · r3`

Within-item paired exact McNemar tests across the 5 models compared Chinese originals with English translations checked by a second bilingual reviewer. The item type × language interaction was also nonsignificant (P=.82).

> "Within-item paired analysis showed between-language accuracy differences of −0.06 to +1.22 percentage points and strict-omission differences of −2.67 to +2.67 percentage points across models, none significant after Holm correction, with the smallest adjusted P value equal to .22 and .48, respectively"

## Discussion


## Related Claims
- [Large language models show markedly lower accuracy on medical multiple-response (X-type) items than on single-select items, a gap of 12.52 percentage points observed and 13.55 adjusted](llm-x-type-accuracy-penalty-medical-exams.md) — related
- [Strict omission rates on medical multiple-response items do not differ significantly between the 5 evaluated LLMs](no-between-model-difference-strict-omission.md) — related
- [Language of presentation (Chinese vs. English) has no significant main effect on LLM accuracy on Chinese medical licensing exam questions](no-language-effect-llm-medical-licensing.md) — a narrower finding that bears on this claim
- [GPT-4 performed significantly better on examinations from English-speaking countries (86% vs 80%, P=.02), while GPT-3.5 showed no such difference (P=.72)](gpt4-english-speaking-country-advantage.md) — related
- [After opportunity standardization, LLM error direction on multiple-response items reverses from apparent omission dominance to a commission tilt (rate ratio 1.87)](opportunity-standardization-reverses-llm-error-direction.md) — related
