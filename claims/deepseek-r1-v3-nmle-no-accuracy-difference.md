---
type: claim
title: "DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)"
description: "DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)"
id: deepseek-r1-v3-nmle-no-accuracy-difference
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
    kind: design
    rigour: 2
---

# DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Annual average accuracy rates of DeepSeek-R1-0528 (91.2%) and DeepSeek-V3-0324 (91.1%) did not differ significantly (P = 0.591, Cohen's d = 0.086). [→ Liao Qian-Qian 2026](#liao-qian-qian-2026)

## Evidence

### Liao Qian-Qian 2026

Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855

`q3 · i?` · `design · r2`

Benchmarking evaluation of the two DeepSeek models on NMLE questions 2004–2022 using the free web-based version, with paired-samples t test comparing annual average accuracy rates. The study reports "no significant difference was observed" with P = 0.591 and Cohen's d = 0.086; McNemar's test on all questions also showed no significant difference (91.2 vs 91.1%, P = 0.621).

> "The corresponding annual average accuracy rates (95% CI) were 91.2% (89.6% – 92.8%) and 91.1% (89.6% – 92.6%), and no significant difference was observed (P = 0.591, Cohen’s d = 0.086, Fig 2A)."

## Discussion


## Related Claims
- [DeepSeek performance does not differ significantly across the four NMLE units for either model](deepseek-nmle-no-unit-differences.md) — related
- [The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)](deepseek-overlapping-errors-nmle.md) — related
- [Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)](deepseek-passes-nmle-all-years.md) — related
- [Across all question types and languages, Doubao-1.5-pro achieved the highest accuracy (92.0% ± 1.3%) and ChatGPT-4o the lowest (82.8% ± 3.7%) among six LLMs benchmarked](doubao-highest-chatgpt4o-lowest-accuracy.md) — related
- [DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems](deepseek-nmle-reproducibility-repeated-tests.md) — related
- [GPT-4 and DeepSeek performed comparably on the NMLE, and both far exceeded GPT-3.5](gpt4-and-deepseek-comparable-both-beat-gpt35.md) — related
- [ChatGPT-4, Grok XI and Gemini showed strong test-retest consistency (kappa 0.869–0.916), whereas Qwen 2.5 (0.650) and DeepSeek-V3 (0.735) fluctuated more between sessions](llm-test-retest-consistency-dental-mcqs.md) — related
- [DeepSeek achieved the highest overall NMLE performance among the four Chinese LLMs tested](deepseek-highest-chinese-llm-nmle-performance.md) — related
- [DeepSeek-V3 answered 96.2% of 104 undergraduate art history questions correctly, just ahead of Qwen2.5-Plus (95.2%) and ChatGPT-4o (92.6%)](deepseek-v3-highest-stable-ahtqs-accuracy.md) — related
