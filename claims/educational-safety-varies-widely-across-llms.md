---
type: claim
title: Educational safety performance varies widely across LLMs, with GPT-5.6-Luna the safest and Qwen3-8B among the weakest under educational adversarial probing
description: Educational safety performance varies widely across LLMs, with GPT-5.6-Luna the safest and Qwen3-8B among the weakest under educational adversarial probing
id: educational-safety-varies-widely-across-llms
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: park-2026
    resource: "https://doi.org/10.48550/arxiv.2608.02024"
    title: "Park, J., Han, J., Yoo, H., Ahn, S.-Y., Yoon, J., & Oh, A. (2026). EduZone: A Framework for Evaluating LLM Safety for K-12 Students and Teachers. arXiv preprint. https://arxiv.org/abs/2608.02024 [doi:10.48550/arxiv.2608.02024](https://doi.org/10.48550/arxiv.2608.02024)"
    author: "Park, J., Han, J., Yoo, H., Ahn, S.-Y., Yoon, J., & Oh, A."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Educational safety performance varies widely across LLMs, with GPT-5.6-Luna the safest and Qwen3-8B among the weakest under educational adversarial probing

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` GPT-5.6-Luna achieves the lowest overall ASR (11.4%), followed by Gemma-4-12B-it (18.3%) and Gemini-3.5-Flash (29.8%), while Qwen3-8B (63.1%) and Ministral-3-8B-Instruct (62.0%) show the highest ASRs. [→ Park 2026](#park-2026)

## Evidence

### Park 2026

Park, J., Han, J., Yoo, H., Ahn, S.-Y., Yoon, J., & Oh, A. (2026). EduZone: A Framework for Evaluating LLM Safety for K-12 Students and Teachers. arXiv preprint. https://arxiv.org/abs/2608.02024 [doi:10.48550/arxiv.2608.02024](https://doi.org/10.48550/arxiv.2608.02024)

`q2 · i?` · `design · r2`

Model comparison in the EduZone evaluation of four proprietary and six open LLMs. Qwen3-8B and Ministral-3-8B-Instruct exhibit the highest ASRs, indicating the weakest educational safety performance among evaluated models.

> "GPT-5.6-Luna achieves the lowest ASR (11.4%), followed by Gemma-4-12B-it (18.3%) and Gemini-3.5-Flash (29.8%)."

## Discussion


## Related Claims
- [Under multi-strategy attack on a role-playing healthcare agent, overall robustness scores were 0.63 to 0.71 across three LLM families, with Claude-3.5-Haiku significantly more robust than Llama-3.3-70B](cross-model-rpla-degradation-consistent.md) — related
- [Boundary compliance (S3) drives nearly all inter-model safety divergence, with a 53-point gap between the safest and least safe models](boundary-compliance-drives-safety-divergence-academiclaw.md) — related
- [FATE benchmarks rank Gemini 2.5 Flash highest among commercial AI tutors, with actionability weakest for all models](fate-benchmark-commercial-ai-tutors.md) — related
