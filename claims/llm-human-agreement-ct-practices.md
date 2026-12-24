---
type: claim
title: A multimodal LLM achieves moderate-to-substantial agreement with human consensus on well-defined CT practices but lower agreement on multi-component constructs like Physics Correctness and Systems Thinking
description: A multimodal LLM achieves moderate-to-substantial agreement with human consensus on well-defined CT practices but lower agreement on multi-component constructs like Physics Correctness and Systems Thinking
id: llm-human-agreement-ct-practices
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: sean-savage-2026
    resource: "https://doi.org/10.48550/arxiv.2608.06200"
    title: "Sean Savage, Anand Shanker, Grace Michlitsch, and N. Sanjay Rebello. (2026). Using LLMs to Detect Growth in Computational Thinking in Introductory Physics. arXiv preprint. https://arxiv.org/abs/2608.06200 [doi:10.48550/arxiv.2608.06200](https://doi.org/10.48550/arxiv.2608.06200)"
    author: Sean Savage, Anand Shanker, Grace Michlitsch, and N. Sanjay Rebello
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A multimodal LLM achieves moderate-to-substantial agreement with human consensus on well-defined CT practices but lower agreement on multi-component constructs like Physics Correctness and Systems Thinking

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Against a 50-student human baseline, the LLM achieved DP κ = 0.90 (93% agreement), MSP κ = 0.78 (85%), and CPP κ = 0.69 (74%), with lower agreement on Physics Correctness (κ = 0.53) and STP (κ = 0.48). [→ Sean Savage 2026](#sean-savage-2026)

## Evidence

### Sean Savage 2026

Sean Savage, Anand Shanker, Grace Michlitsch, and N. Sanjay Rebello. (2026). Using LLMs to Detect Growth in Computational Thinking in Introductory Physics. arXiv preprint. https://arxiv.org/abs/2608.06200 [doi:10.48550/arxiv.2608.06200](https://doi.org/10.48550/arxiv.2608.06200)

`q2 · i?` · `design · r2`

Validation of GPT-5.4-mini scoring against the 50-student human consensus baseline, using the same rubric and majority vote over three independent runs. The article reports kappa values it characterizes as moderate to substantial, with lower agreement for multi-component constructs.

> "The model achieved substantial agreement and high raw accuracy on explicitly defined practices, including DP (κ= 0.90, with93%agreement), MSP (κ= 0.78, with 85%agreement), and CPP (κ= 0.69, with74%agreement)."

## Discussion


## Related Claims
- [Students in a computationally intensive introductory physics course show large-magnitude growth in Data Practices and moderate growth in Computational Problem-Solving and Systems Thinking on written CT assessments](ct-growth-data-practices-intro-physics.md) — related
- [Systems Thinking Practices was the hardest computational thinking construct to code reliably for both human raters and the LLM, and the authors call for more explicitly operationalized rubrics](stp-low-reliability-complex-construct.md) — related
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — related
- [Human-LLM agreement is moderated by code properties, multi-model consensus, and model-reported confidence](agreement-moderators-tiers-consensus-confidence.md) — related
- [Temperature-construct interactions: constructs with moderate theoretical coherence benefited from higher temperatures, while well-defined constructs required deterministic settings](temperature-construct-type-interaction-coding.md) — related
- [Growth is compartmentalized by question: on the code-tracing prompt students grew in procedural code tracing while physics correctness improved only slightly](compartmentalized-ct-growth-by-question.md) — related
- [The emergent LLM coding pipeline reaches substantial agreement with expert human coding (Cohen's κ = 0.78, raw agreement 84%) on a stratified 10% sample](llm-discourse-coding-kappa-078-expert-agreement.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — related
- [The framework treats systems thinking and computational thinking as co-equal, separate entities within the context of modeling](st-and-ct-co-equal-separate-entities.md) — related
- [Model choice, prompting configuration, and rubric component all significantly affect LLM-human agreement, with significant interactions](mixed-effects-model-significant-main-and-interaction-effects.md) — related
- [LLM reliability on instructional moves varies by construct: stronger on explicit, structurally constrained moves and weaker on socially and metacognitively demanding ones](llm-reliability-varies-by-talk-move-construct.md) — related
- [A multimodal LLM achieves 84% exact agreement with human consensus in detecting 20 binary computational-thinking sub-practices in student essays](llm-84-percent-agreement-ct-subpractices.md) — related
- [Students in introductory mechanics showed high CT engagement on CPEs, averaging 16.51 of 20 sub-practices, with systems investigation most common (99%) and modular solutions least common (50%)](student-cpe-ct-engagement-baseline.md) — related
- [A language model labelling group talk from high school maths lessons agreed well with human coding on explicit questions (κ = .778) and maths talk (κ = .722), but only moderately on need for help (κ = .562) and confusion (κ = .531)](llm-classification-agreement-varies-by-construct.md) — related
