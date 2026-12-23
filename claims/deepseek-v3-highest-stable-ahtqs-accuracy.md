---
type: claim
title: "DeepSeek-V3 answered 96.2% of 104 undergraduate art history questions correctly, just ahead of Qwen2.5-Plus (95.2%) and ChatGPT-4o (92.6%)"
description: "DeepSeek-V3 answered 96.2% of 104 undergraduate art history questions correctly, just ahead of Qwen2.5-Plus (95.2%) and ChatGPT-4o (92.6%)"
id: deepseek-v3-highest-stable-ahtqs-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: zhang-y-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1875025"
    title: "Zhang Y, Zhang F and Zhang Z (2026). Effect of large language model assistance on undergraduate art history question-answering performance: a randomized crossover pilot study. Front. Psychol. 17:1875025. https://doi.org/10.3389/fpsyg.2026.1875025"
    author: Zhang Y, Zhang F and Zhang Z
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# DeepSeek-V3 answered 96.2% of 104 undergraduate art history questions correctly, just ahead of Qwen2.5-Plus (95.2%) and ChatGPT-4o (92.6%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` DeepSeek-V3 averaged 96.2% accuracy over three runs, against 95.2% for Qwen2.5-Plus and 92.6% for ChatGPT-4o (SD = 0.6%); DeepSeek-V3 and Qwen2.5-Plus both gave the same score every run. [→ Zhang Y 2026](#zhang-y-2026)

## Evidence

### Zhang Y 2026

Zhang Y, Zhang F and Zhang Z (2026). Effect of large language model assistance on undergraduate art history question-answering performance: a randomized crossover pilot study. Front. Psychol. 17:1875025. https://doi.org/10.3389/fpsyg.2026.1875025

`q2 · i?` · `causal · r1`

API-based benchmarking of three LLMs on the 104-item AHTQS, each tested three times under default settings. The article describes the comparison as a pragmatic selection step rather than an exhaustive ranking of all available LLMs. A second table gives lower accuracies on the two halves of the same question set (DeepSeek-V3 94.2% and 88.5%), which the article does not explain.

> "DeepSeek-V3 achieved the best overall performance among the three LLMs, with an average accuracy rate of 96.2%, outperforming Qwen2.5-Plus (95.2%) and ChatGPT-4o(92.6%).Moreover,DeepSeek-V3attainedthehighest or joint-highest accuracy across all four question categories."

## Discussion
Problems in the article itself, found on checking this page against it: Tables 1 and 2 cannot both be right: accuracy on the two halves of the question set (DeepSeek-V3 94.2% and 88.5%; ChatGPT-4o 84.6% and 80.8%) averages well below the whole-set figures (96.2% and 92.6%).

## Related Claims
- [Across all question types and languages, Doubao-1.5-pro achieved the highest accuracy (92.0% ± 1.3%) and ChatGPT-4o the lowest (82.8% ± 3.7%) among six LLMs benchmarked](doubao-highest-chatgpt4o-lowest-accuracy.md) — related
- [Complex Type C integrative questions distinguish models most: the Deepseek-R1 vs. ChatGPT-4o accuracy gap on Type C was nearly 25%](type-c-questions-distinguish-models.md) — related
- [DeepSeek-R1-0528 and DeepSeek-V3-0324 show no significant difference in annual average accuracy on the Chinese NMLE (91.2% vs 91.1%)](deepseek-r1-v3-nmle-no-accuracy-difference.md) — related
- [DeepSeek-R1 and Qwen2.5-32B significantly outperformed GPT-4o on both question-level and case-level accuracy](deepseek-qwen32b-outperform-gpt4o-clinical-cases.md) — related
- [DeepSeek-V3 assistance significantly improved undergraduates' art history question-answering accuracy in a randomized crossover pilot](llm-assistance-improves-art-history-accuracy-pilot.md) — related
- [All three LLMs achieved higher factual accuracy than two university instructors on the structured AHTQS benchmark](llms-exceed-teacher-factual-accuracy-ahtqs.md) — related
