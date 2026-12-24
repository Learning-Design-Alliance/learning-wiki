---
type: claim
title: "Multi-agent workflows with a curation step scored slightly higher than single-prompt baselines on GPT-4 ratings of generated mathematics questions, mostly on difficulty matching and answerability"
description: "Multi-agent workflows with a curation step scored slightly higher than single-prompt baselines on GPT-4 ratings of generated mathematics questions, mostly on difficulty matching and answerability"
id: multi-agent-workflows-improve-generated-math-question-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: kia-karbasi-2026
    resource: "https://arxiv.org/abs/2611.35679"
    title: "Kia Karbasi. (2026). On Applications of Natural Language Processing and Artificial Intelligence in Intelligent Tutoring Systems. arXiv:2611.35679. https://arxiv.org/abs/2611.35679"
    author: Kia Karbasi
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Multi-agent workflows with a curation step scored slightly higher than single-prompt baselines on GPT-4 ratings of generated mathematics questions, mostly on difficulty matching and answerability

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Multi-agent workflows with self-curation averaged 4.64–4.65 of 5 on GPT-4 ratings of generated mathematics questions, against 4.40–4.42 for single-prompt baselines; without curation they averaged 4.34–4.45. [→ Kia Karbasi 2026](#kia-karbasi-2026)

## Evidence

### Kia Karbasi 2026

Kia Karbasi. (2026). On Applications of Natural Language Processing and Artificial Intelligence in Intelligent Tutoring Systems. arXiv:2611.35679. https://arxiv.org/abs/2611.35679

`q2 · i?` · `design · r2`

Evaluation study of LLM-based agentic question-generation workflows (Teacher Critic Cycle and Collective Consensus) scored from 1 to 5 by GPT-4 on clarity, relevance, importance, difficulty matching and answerability. The author calls the gains incremental, reports a ceiling effect in the scores, and notes that no human ratings were collected to check them. The dissertation's summary names relevance, answerability and difficulty matching as the main gains; on relevance the few-shot baseline (4.93) was already level with the curated workflows (4.92 and 4.99).

> "We show that collaborative multi-agent workflows improve the pedagogical quality of automatically generated mathematics questions, especially on relevance, answerability, and difficulty matching."

## Discussion

## Related Claims

- [Iterative generate-then-refine with multi-axis critiques raises the share of generated simulations that pass all of the system's own critiques from 3.5% after first generation to 69.3% after 10 improvement rounds](generate-then-refine-raises-usable-simulations-3-5-to-69-3.md) — the general claim this finding bears on, with the studies behind it
- [Artifact-grounded agent responses are rated significantly higher than transcript-only responses on groundedness, analytical depth, helpfulness, relevance, and overall quality](artifact-grounded-responses-rated-higher.md) — related
- [The IRead question generation model, fine-tuned on in-text OpenStax questions, matched reference questions in human ratings and outperformed zero-shot GPT-4 on automatic metrics](iread-qg-model-evaluation-performance.md) — related
- [Epi2Diff achieves the best performance across all four item-difficulty test sets and all reported metrics, outperforming SLM fine-tuning, LLM prompting, and supervised LLM adaptation baselines](epi2diff-best-across-four-difficulty-benchmarks.md) — related
