---
type: claim
title: Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations
description: Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations
id: llm-blind-grading-lenient-hallucinations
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
---

# Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Without a mark scheme, all four tested LLM chatbots grade physics solutions more leniently than averaged human graders, with best-fit slopes well below 1 and positive intercepts. [→ Mok 2025](#mok-2025)
`q2 i?` The leniency is typically caused by hallucinations involving algebraic steps or mathematical expressions, where chatbots assert incorrect expressions are correct. [→ Mok 2025 (2)](#mok-2025-2)

## Evidence

### Mok 2025

Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)

`q2 · i?` · `design · r2`

Regression analysis of AI grades against averaged human grades (four UCL graduate graders) for 90 LLM-generated solutions, plotted in Figs. 10-13. The article reports "all LLM models appear to be much more lenient than human graders", ordered Claude 3.5 Sonnet, Gemini 1.5 Pro, GPT-4o, GPT-4.

> "In general, one can see that for blind grading, all LLM models appear to be much more lenient than human graders. In order of most to least, this seems to be Claude 3.5 Sonnet, Gemini 1.5 Pro, GPT-4o and GPT-4."

### Mok 2025 (2)

Mok, Akhtar, Clare, Li, Ida, Ross, and Campanelli. (2025). Using AI Large Language Models for Grading in Education: A Hands-On Test for Physics. arXiv. Originally published 2024. [doi:10.1088/1361-6552/adb92b](https://doi.org/10.1088/1361-6552/adb92b)

`q2 · i?` · `design · r2`

Qualitative examination of chatbot grading responses in the Results section; the article illustrates this with an EM problem where GPT-4, GPT-4o and Claude praised an incorrect electric-field expression, awarding 14, 13 and 11 marks respectively.

> "A closer examination of chatbots’ grading responses and feedback demonstrates that leniency in grading is typically a result of hallucinations, most often involving algebraic steps or mathematical expressions."

## Discussion

## Related Claims

- [Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers](llms-differ-liberal-restrictive-balanced-grading-styles.md) — the general claim this finding bears on, with the studies behind it
- [GPT-4's grading accuracy correlates with its problem-solving ability, and a mark scheme removes this dependence](gpt4-solving-grading-correlation.md) — related
- [Giving LLMs a mark scheme brought their grades closer to human grades on 90 AI-written physics solutions, most of all for GPT-4](mark-scheme-improves-llm-grading.md) — related
- [AI grades more leniently than teaching assistants and clusters rubric item grades more strongly, indicating holistic rather than differentiated grading](ai-grades-leniently-and-holistically.md) — possibly the same claim (merge candidate)
- [In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11](llm-grading-mixed-against-human-raters.md) — related
- [GenAI models differ in how leniently they grade the same answers, with GPTo1, PaLM2 and Claude3 giving higher marks than Llama2, Mistral7B and Cohere](genai-grade-differences-wilcoxon.md) — related
- [Claude3 and PaLM2 show substantial agreement but fall short on identifying failing grades](claude3-palm2-substantial-agreement-failing-grades.md) — related
- [Peer graders in these MOOCs score more leniently and with greater dispersion than the instructor](peer-grading-lenient-high-dispersion-moocs.md) — related
- [Students grading practice exams award significantly more points than a professional grader, about 25% more overall](peer-graders-more-lenient-than-professional.md) — related
- [Blind AI essay marking is harsher and more variable than human marking, and adding a marking scheme does not improve rank-order agreement](llm-essay-marking-harsh-low-rank-agreement.md) — related
- [LLM markers show robust rank-order agreement with human markers on blind university exam questions and structured curriculum questions](llm-rank-order-agreement-structured-physics-questions.md) — related
- [Three AI chatbots scored 80.0% of available marks when answering grade-12 IT exam questions](ai-chatbots-80-percent-exam-marks.md) — related
- [GPT-4o's alignment with human examiner marks deteriorated significantly when structured marking schemes were provided](gpt-4o-counter-responsiveness-marking-schemes.md) — related
- [GPT-4o, Perplexity, and Claude 3.5 awarded significantly higher marks than the human examiner under unguided conditions, while DeepSeek's difference was not confirmed by the Wilcoxon test](unguided-ai-overscoring-significant-three-models.md) — related
