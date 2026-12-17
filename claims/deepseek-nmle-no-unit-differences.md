---
type: claim
title: DeepSeek performance does not differ significantly across the four NMLE units for either model
description: DeepSeek performance does not differ significantly across the four NMLE units for either model
id: deepseek-nmle-no-unit-differences
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: liao-qian-qian-2026
    resource: "https://doi.org/10.1371/journal.pone.0361855"
    title: "Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855"
    author: Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# DeepSeek performance does not differ significantly across the four NMLE units for either model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` One-way ANOVA found no significant differences among the four NMLE units for DeepSeek-R1-0528 (P = 0.976) or DeepSeek-V3-0324 (P = 0.752), and the models performed comparably across units (all P > 0.05). [→ Liao Qian-Qian 2026](#liao-qian-qian-2026)

## Evidence

### Liao Qian-Qian 2026

Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855

`q3 · i?` · `causal · r2`

Unit-level analysis of annual average accuracy rates across NMLE Units 1–4 for both models, with Cohen's d values for unit comparisons all below 0.2 in absolute value, indicating small effect sizes. One exception: R1 achieved a significantly higher accuracy rate in Unit 1 during 2004–2013.

> "The ANOVA test revealed no significant difference (P = 0.976, Fig 2B). With DeepSeek-V3-0324, the annual average accuracy rates in NMLE Unit 1, Unit 2, Unit 3, and Unit 4 were 90.7% (88.4% – 93.0%), 92.0% (90.2% – 93.7%), 90.9% (89.3% – 92.5%), and 90.8% (88.9% – 92.8%), respectively (Table 1). Likewise, no significant difference was observed among them (P = 0.752, Fig 2C)."

## Discussion


## Related Claims
- [DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)](deepseek-r1-v3-nmle-no-accuracy-difference.md) — related
- [Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)](deepseek-passes-nmle-all-years.md) — related
- [The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)](deepseek-overlapping-errors-nmle.md) — related
- [DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems](deepseek-nmle-reproducibility-repeated-tests.md) — related
- [Across all question types and languages, Doubao-1.5-pro achieved the highest accuracy (92.0% ± 1.3%) and ChatGPT-4o the lowest (82.8% ± 3.7%) among six LLMs benchmarked](doubao-highest-chatgpt4o-lowest-accuracy.md) — related
- [DeepSeek achieved the highest overall NMLE performance among the four Chinese LLMs tested](deepseek-highest-chinese-llm-nmle-performance.md) — related
- [GPT-4 and DeepSeek performed comparably on the NMLE, and both far exceeded GPT-3.5](gpt4-and-deepseek-comparable-both-beat-gpt35.md) — related
- [GPT-4's accuracy was significantly higher than GPT-3.5's in all four NMLE units (2018-2024)](gpt4-significantly-outperforms-gpt35-all-nmle-units.md) — related
