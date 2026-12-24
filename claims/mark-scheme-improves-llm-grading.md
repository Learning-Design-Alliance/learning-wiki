---
type: claim
title: "Giving LLMs a mark scheme brought their grades closer to human grades on 90 AI-written physics solutions, most of all for GPT-4"
description: "Giving LLMs a mark scheme brought their grades closer to human grades on 90 AI-written physics solutions, most of all for GPT-4"
id: mark-scheme-improves-llm-grading
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-20
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: mok-2025
    resource: "https://doi.org/10.1088/1361-6552/adb92b"
    title: "Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)"
    author: Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: mok-2025-2
    resource: "https://doi.org/10.1088/1361-6552/adb92b"
    title: "Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)"
    author: Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: mok-2025-3
    resource: "https://doi.org/10.1088/1361-6552/adb92b"
    title: "Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)"
    author: Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Giving LLMs a mark scheme brought their grades closer to human grades on 90 AI-written physics solutions, most of all for GPT-4

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly
> **Design limits** · Mok 2024 (3): the intervention came bundled with another change (read from the study by two models, 2026-11-20)

## Subclaims
`q2 i?` Introducing a mark scheme shifts each LLM's best-fit line closer to the y = x line, rectifying over-leniency to various extents. [→ Mok 2025](#mok-2025)
`q2 i?` With a mark scheme, GPT-4's best-fit line lies very close to y = x (r = 0.80), and it sometimes grades harsher than humans by failing to recognise equivalent solutions. [→ Mok 2025 (2)](#mok-2025-2)
`q2 i?` Mark-scheme grading raises the Pearson correlation coefficient for every LLM, on average by 0.085, with GPT-4 most consistent at r = 0.80 (up from 0.75). [→ Mok 2025 (3)](#mok-2025-3)

## Evidence

### Mok 2025

Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)

`q2 · i?` · `design · r2`

Regression comparison of blind versus mark-scheme grading across the four LLMs (Figs. 10-14), on 90 solutions to 30 undergraduate physics problems. GPT-4 wrote the solutions, not students, and four graduate students graded them for comparison. Gemini and Claude improve but remain fairly lenient; the article reports the shift "closer to the ideal line" for all models.

> "Introducing a mark scheme into the grading approach appears to rectify over-leniency in grading to various extents, causing the best-fit line to shift closer to the ideal line."

### Mok 2025 (2)

Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)

`q2 · i?` · `design · r2`

Results-section analysis of GPT-4 mark-scheme grading (Fig. 13: y = (0.92 ± 0.07)x + (7 ± 5), r = 0.80). Harshness cases arose from GPT-4 "sticking to the exact solution given by the mark scheme too rigidly", e.g. awarding only 2/7 marks for equivalent expressions.

> "Thie use of the mark scheme on GPT-4 causes by far the largest shift to the line of best fit, placing it very close to the y = x line. In fact, the use of the mark scheme for GPT-4 shows a new behaviour, with many cases when the LLM is marking harsher than the humans."

### Mok 2025 (3)

Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)

`q2 · i?` · `causal · r1`

Grading-consistency analysis using Pearson r across blind and mark-scheme conditions for all four LLMs; the article prints the average r increase of 0.085 and reports GPT-4 with a mark scheme as most consistent at r = 0.8.

> "It can be observed that with the use of the mark scheme, the correlation coefficient increases, and LLM grading becomes slightly more consistent and less distributed. This is not surprising since grading based on a mark scheme is a more systematic approach. On average (per LLM), the increase in r-value is 0.085."

## Discussion


## Related Claims
- [GPT-4's grading accuracy correlates with its problem-solving ability, and a mark scheme removes this dependence](gpt4-solving-grading-correlation.md) — related
- [Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations](llm-blind-grading-lenient-hallucinations.md) — related
- [Prompt quality and detailed scoring rubrics significantly influence the accuracy and consistency of LLM-generated grades](prompt-rubric-quality-drives-llm-grading.md) — a broader claim this one bears on
- [Graded Exemplars Shift an LLM Grader by the Level They Are Marked At](graded-exemplars-shift-an-llm-grader-by-the-level-they-are-marked-at.md) — related
- [In one study of five LLMs scoring 60 undergraduate essays on IELTS rubric dimensions, systematic underestimation of human scores was the dominant bias trend, with some models also compressing scores into a narrow range](llm-essay-scoring-systematic-underestimation.md) — related
- [Prompt composition shifts LLM grading bias: rubric-only prompts yield stricter grading, examples-only prompts more lenient grading, and combining both produces the best results](rubric-examples-prompt-variant-balances-grading-bias.md) — related
- [Blind AI essay marking is harsher and more variable than human marking, and adding a marking scheme does not improve rank-order agreement](llm-essay-marking-harsh-low-rank-agreement.md) — reports the opposite
- [When six earlier LLMs graded university physics solutions with a mark scheme, most over-marked weak answers, and only ChatGPT-o3 scaled its marks closely with human marks](pb1-ai-grading-over-marking-o3-alignment.md) — reports the opposite
- [Pointwise rubric prompting is stricter than whole-rubric prompting: PRE slashes average scores while CRE stays near human leniency on OOP](pre-stricter-than-cre.md) — related
- [Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview](claude-highest-human-alignment-interview-prompts.md) — related
- [Giving a language model the mark scheme cut false alarms against students with correct reasoning from 25.4% to 18.0% but did not help it find hidden misconceptions](mark-scheme-reduces-false-positives.md) — related
