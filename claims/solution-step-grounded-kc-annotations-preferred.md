---
type: claim
title: KC annotations grounded in generated solution steps are preferred over annotations without solution steps, and larger LLMs annotate better
description: KC annotations grounded in generated solution steps are preferred over annotations without solution steps, and larger LLMs annotate better
id: solution-step-grounded-kc-annotations-preferred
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
    kind: causal
    rigour: 2
---

# KC annotations grounded in generated solution steps are preferred over annotations without solution steps, and larger LLMs annotate better

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Larger Llama models consistently produce better automated KC annotations under the same evaluation criteria. [→ Ozyurt 2025](#ozyurt-2025)

## Evidence

### Ozyurt 2025

Ozyurt, Y., Feuerriegel, S., and Sachan, M. (2025). Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing. Preprint. Under review. https://arxiv.org/abs/2410.01727

`q2 · i?` · `causal · r2`

Second automated evaluation varying Llama model size with the same five criteria; the article reports that 'the largest LLMs consistently achieve better performance' on annotation quality.

> "For this, we pick the Llama models (Dubey et al., 2024) of different sizes and used the same 5 criteria as in the earlier part. Overall, the largest LLMs consistently achieve better performance"

## Discussion


## Related Claims
- [Curricular chain-of-thought prompting improves competency-classification accuracy over zero-shot, with gains concentrated in larger models, while definition-based prompting does not improve performance](curricular-cot-improves-accuracy-larger-models.md) — related
- [Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time](human-evaluators-prefer-llm-kc-annotations.md) — related
