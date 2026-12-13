---
type: claim
title: ChatGPT accuracy decreases significantly as AMBOSS question difficulty increases on Step 1 without the Attending Tip
description: ChatGPT accuracy decreases significantly as AMBOSS question difficulty increases on Step 1 without the Attending Tip
id: chatgpt-accuracy-declines-with-question-difficulty
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: gilson-et-al-2023
    resource: "https://doi.org/10.2196/45312"
    title: "Aidan Gilson, Conrad W Safranek, Thomas Huang, Vimig Socrates, Ling Chi, Richard Andrew Taylor, David Chartash. (2023). How Does ChatGPT Perform on the United States Medical Licensing Examination (USMLE)? The Implications of Large Language Models for Medical Education and Knowledge Assessment. JMIR Medical Education. https://doi.org/10.2196/45312"
    author: Aidan Gilson, Conrad W Safranek, Thomas Huang, Vimig Socrates, Ling Chi, Richard Andrew Taylor, David Chartash
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# ChatGPT accuracy decreases significantly as AMBOSS question difficulty increases on Step 1 without the Attending Tip

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On AMBOSS-Step1 without the Attending Tip, ChatGPT showed a significant decrease in accuracy as difficulty increased (P=.01), falling from 64% (9/14) on level 1 to 0% (0/9) on level 5 questions. [→ Gilson et al. 2023](#gilson-et-al-2023)

## Evidence

### Gilson et al. 2023

Aidan Gilson, Conrad W Safranek, Thomas Huang, Vimig Socrates, Ling Chi, Richard Andrew Taylor, David Chartash. (2023). How Does ChatGPT Perform on the United States Medical Licensing Examination (USMLE)? The Implications of Large Language Models for Medical Education and Knowledge Assessment. JMIR Medical Education. https://doi.org/10.2196/45312

`q2 · i?` · `design · r2`

Unpaired chi-square tests were used to determine whether question difficulty significantly affected ChatGPT's performance on the AMBOSS data sets. The article reports the significant Step 1 decline with "P=.01" and the printed accuracies at difficulty levels 1 and 5.

> "On Step 1 questions without the Attending Tip, ChatGPT had a significant decrease in accuracy as the AMBOSS-reported difficulty increased (P=.01), falling from 64% (9/14) accuracy on level 1 questions to 0% (0/9) accuracy on level 5 questions."

## Discussion


## Related Claims
- [Including the AMBOSS Attending Tip improves ChatGPT's performance relative to the user base](attending-tip-improves-chatgpt-performance.md) — related
- [ChatGPT achieves 44-64% accuracy across four USMLE-aligned question sets, exceeding the 60% passing benchmark on NBME-Free-Step1](chatgpt-usmle-accuracy-four-datasets.md) — related
- [LLM accuracy on the German M2 falls sharply with human-rated question difficulty, and the inverse relationship persists after rescue](accuracy-inversely-related-to-question-difficulty.md) — a broader claim this one bears on
- [Expert hints raised GPT-4V's accuracy and flattened its performance across question difficulty levels, while medical students' performance declined with difficulty](expert-hints-raise-gpt4v-accuracy-plateau-difficulty.md) — related
- [ChatGPT-3.5's exam performance was directly proportional to question difficulty, though one study found no difficulty effect](chatgpt-performance-proportional-question-difficulty.md) — a broader claim this one bears on
- [LLM accuracy declines steadily as question complexity increases, from roughly 80% on recall questions to 28.6–33.3% on case-analysis questions, mirroring the human trend](llm-accuracy-declines-with-question-complexity.md) — a broader claim this one bears on
