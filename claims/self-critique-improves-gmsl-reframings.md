---
type: claim
title: "One round of self-critique improves GPT-4's GMSL reframings, and nearly doubles students' hypothetical challenge-seeking relative to original utterances"
description: "One round of self-critique improves GPT-4's GMSL reframings, and nearly doubles students' hypothetical challenge-seeking relative to original utterances"
id: self-critique-improves-gmsl-reframings
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-19
evidence_strength: moderate
newest_evidence: 2023
source_checked: 2026-12-22
sources:
  - id: kunal-handa-2023
    resource: "https://doi.org/10.18653/v1/2023.emnlp-main.549"
    title: "Kunal Handa, Margaret Clapper, Jessica Boyle, Rose E Wang, Diyi Yang, David S Yeager, Dorottya Demszky. (2023). \"Mistakes Help Us Grow\": Facilitating and Evaluating Growth Mindset Supportive Language in Classrooms. [doi:10.18653/v1/2023.emnlp-main.549](https://doi.org/10.18653/v1/2023.emnlp-main.549)"
    author: Kunal Handa, Margaret Clapper, Jessica Boyle, Rose E Wang, Diyi Yang, David S Yeager, Dorottya Demszky
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: kunal-handa-2023-2
    resource: "https://doi.org/10.18653/v1/2023.emnlp-main.549"
    title: "Kunal Handa, Margaret Clapper, Jessica Boyle, Rose E Wang, Diyi Yang, David S Yeager, Dorottya Demszky. (2023). \"Mistakes Help Us Grow\": Facilitating and Evaluating Growth Mindset Supportive Language in Classrooms. [doi:10.18653/v1/2023.emnlp-main.549](https://doi.org/10.18653/v1/2023.emnlp-main.549)"
    author: Kunal Handa, Margaret Clapper, Jessica Boyle, Rose E Wang, Diyi Yang, David S Yeager, Dorottya Demszky
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# One round of self-critique improves GPT-4's GMSL reframings, and nearly doubles students' hypothetical challenge-seeking relative to original utterances

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2023 · checked against its sources 2026-12-22 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q2 i?` Prompting the model to improve its own response raises ratings by 1-6% over zero-critique generations. [→ Kunal Handa 2023](#kunal-handa-2023)
`q2 i?` MODEL (1-CRITIQUE) almost doubles students' likelihood of choosing hard assignments compared to ORIGINAL. [→ Kunal Handa 2023 (2)](#kunal-handa-2023-2)

## Evidence

### Kunal Handa 2023

Kunal Handa, Margaret Clapper, Jessica Boyle, Rose E Wang, Diyi Yang, David S Yeager, Dorottya Demszky. (2023). "Mistakes Help Us Grow": Facilitating and Evaluating Growth Mindset Supportive Language in Classrooms. [doi:10.18653/v1/2023.emnlp-main.549](https://doi.org/10.18653/v1/2023.emnlp-main.549)

`q2 · i?` · `causal · r2`

Survey comparison of the two model conditions in the teacher and student evaluation. "self-critique facilitates GMSL" with a 1-6% rating increase for one critique over zero critiques.

> "We also find that self-critique facilitates GMSL, increas- ing ratings for MODEL (1- CRITIQUE ) compared to MODEL (0- CRITIQUES ) by 1-6%."

### Kunal Handa 2023 (2)

Kunal Handa, Margaret Clapper, Jessica Boyle, Rose E Wang, Diyi Yang, David S Yeager, Dorottya Demszky. (2023). "Mistakes Help Us Grow": Facilitating and Evaluating Growth Mindset Supportive Language in Classrooms. [doi:10.18653/v1/2023.emnlp-main.549](https://doi.org/10.18653/v1/2023.emnlp-main.549)

`q2 · i?` · `design · r2`

Student survey challenge-seeking item (binary choice of easy vs. hard extra-credit assignment) comparing MODEL (1-CRITIQUE) to ORIGINAL; the model condition "almost doubles students' likelihood of choosing hard assignments".

> "Notably, MODEL (1- CRITIQUE ) almost doubles students' likelihood of choosing hard assignments (hypothet- ical challenge-seeking behavior), which is the most important GMSL student outcome, in contrast to ORIGINAL ."

## Discussion


## Related Claims
- [GPT-4 reframings of unsupportive teacher utterances are rated as more growth mindset supportive than the original utterances across all survey dimensions](gpt4-reframings-outperform-original-utterances.md) — related
- [Model reframings consistently receive better ratings than expert-teacher reframings, including 23% higher challenge-seeking behavior](model-reframings-beat-expert-teacher-reframings.md) — related
- [About 22.8% of task-related teacher utterances in the elementary math transcripts contained unsupportive language](high-rate-unsupportive-language-transcripts.md) — related
- [Reframings contain more explicit growth mindset supportive language than original utterances, with model reframings using the most GMSL diction](reframings-contain-more-gmsl-lexicon.md) — related
