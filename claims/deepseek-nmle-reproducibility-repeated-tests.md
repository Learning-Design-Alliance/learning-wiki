---
type: claim
title: DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems
description: DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems
id: deepseek-nmle-reproducibility-repeated-tests
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: liao-qian-qian-2026
    resource: "https://doi.org/10.1371/journal.pone.0361855"
    title: "Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855"
    author: Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# DeepSeek-R1 shows high output stability and reproducibility across repeated NMLE test runs on different computer systems

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Three repeated tests of DeepSeek-R1 on one NMLE set yielded accuracy rates of 94.0%, 93.3%, and 94.0% with no significant difference (P = 0.859), and errors overlapped heavily across runs. [→ Liao Qian-Qian 2026](#liao-qian-qian-2026)

## Evidence

### Liao Qian-Qian 2026

Liao Qian-Qian, Tang Yan-Feng, Ge Run, Zhu Ke-Wei, Xie Zhou-Ni, Lin Yu-Jiao, Li Yang-Chun, Li Zhuo-Jun. (2026). Comparative performance of DeepSeek-R1 and DeepSeek-V3 on China’s National Medical Licensing Examination questions (2004–2022). PLOS One. https://doi.org/10.1371/journal.pone.0361855

`q2 · i?` · `causal · r2`

Preliminary reproducibility testing in which three researchers ran three repeated tests on one randomly selected NMLE year via three different computer systems. The study reports highly consistent results and that DeepSeek-R1 often made mistakes on the same MCQs, with five identical overlapping errors between any two or all three runs.

> "the overall accuracy rates of DeepSeek-R1 on NMLE in Repeated test 1, Repeated test 2, and Repeated test 3 were 94.0%, 93.3%, and 94.0%, respectively, with no significant difference among the three repeated tests (S1 Table, P = 0.859)."

## Discussion


## Related Claims
- [DeepSeek performance does not differ significantly across the four NMLE units for either model](deepseek-nmle-no-unit-differences.md) — related
- [Smaller local LLMs show a minor position bias toward option ordering and partially guessing-like error variation, but accuracy remains relatively stable across permutations and repeated sampling runs](minor-position-bias-and-partial-guessing-in-small-llms.md) — related
- [In one study of repeated LLM scoring of 60 IELTS essays, Gemini 2.5 Flash was moderately reliable (ICC 0.63-0.75) while Claude Sonnet 4 and DeepSeek R1 stayed below 0.70 in most dimensions](llm-essay-scoring-reliability-stratification.md) — related
- [The two DeepSeek models share a high degree of overlapping incorrect answers on the NMLE (715 of 999 and 1,014 errors)](deepseek-overlapping-errors-nmle.md) — related
- [DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)](deepseek-r1-v3-nmle-no-accuracy-difference.md) — related
- [ChatGPT-4, Grok XI and Gemini showed strong test-retest consistency (kappa 0.869–0.916), whereas Qwen 2.5 (0.650) and DeepSeek-V3 (0.735) fluctuated more between sessions](llm-test-retest-consistency-dental-mcqs.md) — related
- [Within-judge variance of the repeated LLM-judge rubric is negligible, but cross-model-family agreement remains untested](within-judge-stability-llm-rubric.md) — related
- [Both DeepSeek models passed the Chinese NMLE with excellent scores across all 19 examination years (2004–2022)](deepseek-passes-nmle-all-years.md) — related
