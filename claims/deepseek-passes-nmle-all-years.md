---
type: claim
title: Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)
description: Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)
id: deepseek-passes-nmle-all-years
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

# Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` DeepSeek-R1-0528 and DeepSeek-V3-0324 exceeded the 360-point passing threshold in every year, with annual average scores of 547.4 (512–570) and 546.6 (510–568). [→ Liao Qian-Qian 2026](#liao-qian-qian-2026)

## Evidence

### Liao Qian-Qian 2026

Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855

`q3 · i?` · `design · r2`

Evaluation of both models on 11,400 NMLE MCQs (600 per year, 2004–2022) against the printed passing score of 360 (60% accuracy threshold). Table 1 reports per-unit and total correct answers and accuracy rates for each year; both models passed every year with average scores of 547.4 and 546.6.

> "the annual average scores (range) of DeepSeek-R1-0528 and DeepSeek-V3-0324 in NMLE from 2004 to 2022 were 547.4 (512–570) and 546.6 (510–568), respectively (Table 1)."

## Discussion


## Related Claims
- [DeepSeek performance does not differ significantly across the four NMLE units for either model](deepseek-nmle-no-unit-differences.md) — related
- [The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)](deepseek-overlapping-errors-nmle.md) — related
- [DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)](deepseek-r1-v3-nmle-no-accuracy-difference.md) — related
- [All tested LLMs exceeded the NMLE passing threshold yet stayed below 80% accuracy across all units and years](llms-pass-nmle-but-ceiling-below-80-percent.md) — a broader claim this one bears on
- [GPT-4 performed comparably to average human NMLE examinees, DeepSeek slightly exceeded them, and no tested LLM reached the top-10% human threshold](llm-nmle-performance-versus-human-examinees.md) — related
- [DeepSeek achieved the highest overall NMLE performance among the four Chinese LLMs tested](deepseek-highest-chinese-llm-nmle-performance.md) — related
- [DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems](deepseek-nmle-reproducibility-repeated-tests.md) — related
- [GPT-4 and GPT-4o accuracy exceeds the NMLE passing threshold and the typical national pass rate](gpt4-gpt4o-exceed-nmle-passing-threshold.md) — related
