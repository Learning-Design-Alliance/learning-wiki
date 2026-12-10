---
type: claim
title: "Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time"
description: "Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time"
id: human-evaluators-prefer-llm-kc-annotations
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: ozyurt-2025
    resource: "https://arxiv.org/abs/2410.01727"
    title: "Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727"
    author: Ozyurt, Y., Feuerriegel, S., and Sachan, M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a human evaluation, seven domain experts preferred the original dataset KCs over LLM-generated annotations only 5% of the time. [→ Ozyurt 2025](#ozyurt-2025)

## Evidence

### Ozyurt 2025

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `design · r2`

Human evaluation on 100 randomly selected XES3G5M questions: seven domain expert evaluators compared annotations from the original dataset, Llama-3.1-70B, and GPT-4o, preferring 'the original KCs over the LLM-generated KC annotations' only '5 % of the time'.

> "Only 5 % of the time the evaluators preferred the original KCs over the LLM-generated KC annotations. This percentage is even lower than our automated evaluation of KC annotations in our ablation studies."

## Discussion


## Related Claims
- [Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains](human-experts-prefer-llm-generated-kcs.md) — related
- [KC annotations grounded in generated solution steps are preferred over annotations without solution steps, and larger LLMs annotate better](solution-step-grounded-kc-annotations-preferred.md) — related
- [LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA](concept-extraction-redundant-kc-labels.md) — related
- [Human evaluation finds LLM-generated KCs more interpretable than human-written KCs, with comparable mapping precision and equal-or-greater coverage](human-evaluation-llm-generated-kc-quality.md) — related
