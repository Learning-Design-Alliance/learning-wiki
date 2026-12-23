---
type: claim
title: "An AI model’s accuracy and its answer consistency do not always go together on a dentistry exam: Perplexity ranked second in accuracy but was the least consistent"
description: "An AI model’s accuracy and its answer consistency do not always go together on a dentistry exam: Perplexity ranked second in accuracy but was the least consistent"
id: ai-accuracy-and-consistency-diverge-dentistry-exam
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: de-araujo-tiago-schlindvein-2026
    resource: "https://doi.org/10.1590/1678-7765-2025-0708"
    title: "de Araujo Tiago Schlindvein, Chaves Eduardo Trota, Romero Vitor Henrique Digmayer, Machado Jaqueline Barbieri, de Araujo Lucas Peixoto, Martins Thiago Marchi, Lima Giana da Silveira, da Rosa Wellington Luiz de Oliveira. (2026). Assessing artificial intelligence models on text-based multiple-choice items in a standardized dentistry exam. Journal of Applied Oral Science. https://doi.org/10.1590/1678-7765-2025-0708"
    author: de Araujo Tiago Schlindvein, Chaves Eduardo Trota, Romero Vitor Henrique Digmayer, Machado Jaqueline Barbieri, de Araujo Lucas Peixoto, Martins Thiago Marchi, Lima Giana da Silveira, da Rosa Wellington Luiz de Oliveira
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# An AI model’s accuracy and its answer consistency do not always go together on a dentistry exam: Perplexity ranked second in accuracy but was the least consistent

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` DeepSeek and Gemini were the most consistent across five runs, and Perplexity the least consistent. [→ de Araujo Tiago Schlindvein 2026](#de-araujo-tiago-schlindvein-2026)

## Evidence

### de Araujo Tiago Schlindvein 2026

de Araujo Tiago Schlindvein, Chaves Eduardo Trota, Romero Vitor Henrique Digmayer, Machado Jaqueline Barbieri, de Araujo Lucas Peixoto, Martins Thiago Marchi, Lima Giana da Silveira, da Rosa Wellington Luiz de Oliveira. (2026). Assessing artificial intelligence models on text-based multiple-choice items in a standardized dentistry exam. Journal of Applied Oral Science. https://doi.org/10.1590/1678-7765-2025-0708

`q2 · i?` · `design · r2`

Agreement across five runs per question in the ENADE benchmark: "Perplexity was the least consistent (Fleiss’ Kappa = 0.639)", against 0.912 for DeepSeek and 0.894 for Gemini.

> "DeepSeek and Gemini were the most consistent models (Fleiss’ Kappa = 0.912 and 0.894, respectively), whereas Perplexity was the least consistent (Fleiss’ Kappa = 0.639), showing the greatest variability in incorrect responses."

## Discussion


## Related Claims
- [AI models gave more varied answers across repeated runs on dentistry exam questions they got wrong than on questions they got right](ai-answers-vary-more-across-runs-when-wrong-dentistry-exam.md) — related
- [ChatGPT-4, Grok XI and Gemini showed strong test-retest consistency (kappa 0.869–0.916), whereas Qwen 2.5 (0.650) and DeepSeek-V3 (0.735) fluctuated more between sessions](llm-test-retest-consistency-dental-mcqs.md) — reports the opposite
- [Large closed-weights LLMs show high test-retest reliability when scoring clinical summary statements across repeated runs](llm-high-test-retest-reliability-summary-statement-scoring.md) — related
- [DeepSeek V3 answered more Brazilian national dentistry exam questions correctly than ChatGPT-4o, Gemini 1.5 Flash, LLaMA 3 and Perplexity in April 2025](deepseek-v3-most-accurate-brazilian-enade-dentistry-items.md) — related
