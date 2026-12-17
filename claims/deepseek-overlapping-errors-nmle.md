---
type: claim
title: The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)
description: The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)
id: deepseek-overlapping-errors-nmle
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

# The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` DeepSeek-R1-0528 and DeepSeek-V3-0324 answered 999 and 1,014 MCQs incorrectly, with 715 overlapping errors, accounting for 71.6% and 70.5% of each model's incorrect answers. [→ Liao Qian-Qian 2026](#liao-qian-qian-2026)

## Evidence

### Liao Qian-Qian 2026

Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855

`q3 · i?` · `design · r2`

Question-level paired analysis of all NMLE responses 2004–2022. The high overlap suggests both models err on the same items; three case examples in Table 2 show errors arising from misreading textual descriptions, inappropriate clinical decisions, and misinterpreting imaging findings.

> "DeepSeek-R1-0528 and DeepSeek-V3-0324 answered 999 and 1,014 questions incorrectly. There were a total of 715 overlapping incorrect answers, accounting for 71.6% and 70.5% of the total incorrect answers for DeepSeek-R1-0528 and DeepSeek-V3-0324, respectively (S4 Table)."

## Discussion


## Related Claims
- [DeepSeek performance does not differ significantly across the four NMLE units for either model](deepseek-nmle-no-unit-differences.md) — related
- [DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)](deepseek-r1-v3-nmle-no-accuracy-difference.md) — related
- [Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)](deepseek-passes-nmle-all-years.md) — related
- [DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems](deepseek-nmle-reproducibility-repeated-tests.md) — related
- [ChatGPT-4, Grok XI and Gemini showed strong test-retest consistency (kappa 0.869–0.916), whereas Qwen 2.5 (0.650) and DeepSeek-V3 (0.735) fluctuated more between sessions](llm-test-retest-consistency-dental-mcqs.md) — related
