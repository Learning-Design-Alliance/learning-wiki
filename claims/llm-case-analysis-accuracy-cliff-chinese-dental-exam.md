---
type: claim
title: "LLM accuracy on case analysis questions falls to approximately 50% while basic knowledge accuracy exceeds 80%, with a significant negative question-type effect"
description: "LLM accuracy on case analysis questions falls to approximately 50% while basic knowledge accuracy exceeds 80%, with a significant negative question-type effect"
id: llm-case-analysis-accuracy-cliff-chinese-dental-exam
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: shen-weibin-2026
    resource: "https://doi.org/10.2196/106193"
    title: "Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193"
    author: Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LLM accuracy on case analysis questions falls to approximately 50% while basic knowledge accuracy exceeds 80%, with a significant negative question-type effect

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Accuracy was generally above 80% in sections 1-3 but dropped to approximately 50% for all six models on section 4 case analysis questions, and GEE estimated a case analysis question coefficient of -0.318 (P<.001). [→ Shen Weibin 2026](#shen-weibin-2026)

## Evidence

### Shen Weibin 2026

Shen Weibin, Wang Bin, Zhang Teng, Guo Yucheng. (2026). Evaluation of Large Language Model Performance in China's Stomatology Attending Physician Qualification Examination: Cross-Sectional Comparative Study. JMIR Formative Research. https://doi.org/10.2196/106193

`q2 · i?` · `associational · r2`

Generalized estimating equations analysis of case analysis question scores (0/0.5/1) across 6 models and 3 rounds on commercially published mock papers, with Baichuan-M3 and the basic knowledge section as references. The article reports the section 4 "regression coefficient for case analysis questions (section 4) was –0.318 (P<.001)".

> "Regarding question type, the regression coefficient for case analysis questions (section 4) was –0.318 (P<.001), precisely quantifying the significant resistance posed by multiple-choice questions to model performance."

## Discussion
Problems in the article itself, found on checking this page against it: The Jaccard range for the 22 unsolved questions is printed as 0.30–0.83, yet the same paragraph gives values of about 0.25, 0.28 and 0.07.

## Related Claims
- [GPT-4 exceeds pass marks on India NEET-PG and UK PLAB 1 but falls below pass on clinical reasoning and procedural items](gpt4-neetpg-plab-pass-clinical-reasoning-below.md) — related
- [LLM accuracy declines steadily as question complexity increases, from roughly 80% on recall questions to 28.6–33.3% on case-analysis questions, mirroring the human trend](llm-accuracy-declines-with-question-complexity.md) — related
- [Large language models scored at or above passing thresholds on some medical exams but performed modestly or poorly on others, with highly variable performance in non-English languages](llm-medical-exam-performance-mixed.md) — a broader claim this one bears on
- [Both chatbots achieve above-90% accuracy on fundamental medical sciences questions with no significant difference between models or sub-disciplines](llms-fundamental-medical-sciences-dus-high-accuracy.md) — related
- [LLMs, particularly GPT-4, can match or exceed medical students' examination performance](llms-match-or-exceed-medical-students-exam-performance.md) — related
