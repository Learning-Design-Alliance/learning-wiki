---
type: claim
title: "GPT-4o achieves the highest overall accuracy on KMLE questions (83.2%), significantly outperforming Claude 3.5 Sonnet and Gemini 1.5 Pro across 2022–2024"
description: "GPT-4o achieves the highest overall accuracy on KMLE questions (83.2%), significantly outperforming Claude 3.5 Sonnet and Gemini 1.5 Pro across 2022–2024"
id: gpt4o-highest-kmle-accuracy-83-2
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-06
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: kim-hyun-jin-2025
    resource: "https://doi.org/10.1038/s41598-025-20066-x"
    title: "Kim Hyun Jin, Jung Kiwook, Shin Sunghwan, Lee Wookeun, Lee Jun Hyung, Park Hee Sue, Choi Qute. (2025). Performance evaluation of large language models on Korean medical licensing examination: a three-year comparative analysis. Scientific Reports. https://doi.org/10.1038/s41598-025-20066-x"
    author: Kim Hyun Jin, Jung Kiwook, Shin Sunghwan, Lee Wookeun, Lee Jun Hyung, Park Hee Sue, Choi Qute
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# GPT-4o achieves the highest overall accuracy on KMLE questions (83.2%), significantly outperforming Claude 3.5 Sonnet and Gemini 1.5 Pro across 2022–2024

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across all three years combined, GPT-4o outperformed Claude 3.5 Sonnet and Gemini 1.5 Pro on KMLE accuracy with statistically significant differences, and all models exceeded the 60% passing threshold. [→ Kim Hyun Jin 2025](#kim-hyun-jin-2025)

## Evidence

### Kim Hyun Jin 2025

Kim Hyun Jin, Jung Kiwook, Shin Sunghwan, Lee Wookeun, Lee Jun Hyung, Park Hee Sue, Choi Qute. (2025). Performance evaluation of large language models on Korean medical licensing examination: a three-year comparative analysis. Scientific Reports. https://doi.org/10.1038/s41598-025-20066-x

`q2 · i?` · `design · r2`

Automated API-based evaluation of three LLMs on 942 KMLE questions (2022–2024). Overall accuracies were GPT-4o 83.2% (784/942), Claude 3.5 Sonnet 79.5%, Gemini 1.5 Pro 76.6%; the article reports "statistically significant accuracy rates (P = 0.003 and P < 0.001, respectively)". No effect size printed.

> "In the overall analysis combining all three years, GPT-4o outperformed both Claude 3.5 Sonnet and Gemini 1.5 Pro, achieving statistically significant accuracy rates (P = 0.003 and P < 0.001, respectively) (Fig. 1)."

## Discussion


## Related Claims
- [GPT-4o and Claude 3.5 Sonnet are significantly more accurate on text-only than image-based KMLE questions, while Gemini 1.5 Pro performs comparably across formats](text-only-beats-image-based-kmle-accuracy.md) — related
- [Inter-model agreement on KMLE questions is highest between GPT-4o and Claude 3.5 Sonnet, and incorrect consensus declines from 2022 to 2024](inter-model-agreement-gpt4o-claude-highest.md) — related
- [ChatGPT-5, Gemini 3.0 Pro, and Claude Sonnet 4.5 achieved significantly higher overall scores than mean ophthalmology trainee performance, while ChatGPT-4o did not](three-llms-outperform-mean-trainee-overall.md) — related
- [ChatGPT-5 achieved the highest overall accuracy on ophthalmology board-style questions (92.59%), with no statistically significant differences among the four LLMs](chatgpt-5-highest-overall-accuracy-ophthalmology-board-questions.md) — related
- [All three LLMs show near-perfect answer reproducibility under repeated API testing at zero temperature, highest for Claude 3.5 Sonnet (99.9%)](llm-kmle-reproducibility-near-perfect.md) — related
- [LLM performance on KMLE varies by medical specialty, with relatively weak accuracy in medical law for all three models](kmle-specialty-variation-weak-medical-law.md) — related
- [Model strengths differ by question type: Gemini 1.5 Pro leads on A1 recall and image-based questions, Claude 3.5 Sonnet on A2 application, and Gemini and GPT-4o on case analysis](llm-strengths-vary-by-srtp-question-type.md) — related
- [On interpretation-type questions, ChatGPT-5, Gemini 3.0 Pro, and Claude Sonnet 4.5 achieved perfect scores (100%), significantly exceeding trainee performance, while ChatGPT-4o performed comparably to fellows](llms-interpretation-type-questions-perfect-scores.md) — related
- [Claude 3.5 Sonnet outperformed ChatGPT 4o, Llama-3 and Gemini 1.5 on Turkish oncology board examination questions, passing all eight annual exams with an average score of 77.6%](claude-35-sonnet-outperforms-other-llms-oncology-board-exams.md) — related
- [ChatGPT 4o outperformed Llama-3 and Gemini 1.5 across all question categories, with an average score of 67.8 and its highest accuracy in basic oncology (86.4%)](chatgpt-4o-second-tier-oncology-exam-performance.md) — related
- [LLM performance declined on more recent exams, with ChatGPT 4o failing the 2024 exam and Llama-3 failing the last four consecutive years, suggesting outdated training data](llm-performance-declines-recent-oncology-exams.md) — related
- [Overall performance differed significantly among the four LLMs, with a post-hoc ordering of Claude 3.5 Sonnet > ChatGPT 4o > Llama-3 ≈ Gemini 1.5, while passed-exam counts did not differ significantly](significant-llm-performance-differences-oncology-exams-anova.md) — related
- [GPT-4 and Claude-2.1 outperform engineering faculty on a closed-book mechanics conceptual exam, while human faculty retain an edge in Continuum Mechanics](gpt4-claude-outperform-mechanics-faculty-except-continuum-mechanics.md) — related
- [LLM accuracy was higher on older exam years, which the authors attribute to the rising difficulty of the national examination from 2022 to 2024](llm-accuracy-declines-with-newer-exam-years.md) — related
- [In a two-model pilot, subject-matter experts judged Claude 3.5 Sonnet's question formulation superior to GPT-4o's](claude-preferred-over-gpt4o-pilot.md) — reports the opposite
- [All four evaluated LLMs surpassed the 60% passing threshold on the TMLSE, with accuracy improving across model generations](llms-surpass-tmlse-passing-threshold.md) — related
