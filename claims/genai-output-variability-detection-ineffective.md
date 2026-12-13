---
type: claim
title: GenAI output variability across repeated identical prompts undermines detection software, per the article
description: GenAI output variability across repeated identical prompts undermines detection software, per the article
id: genai-output-variability-detection-ineffective
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-11
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: peterson-s-2025
    resource: "https://doi.org/10.3389/feduc.2025.1610836"
    title: "Peterson S (2025). Addressing student use of generative AI in schools and universities through academic integrity reporting. Front. Educ. 10:1610836. https://doi.org/10.3389/feduc.2025.1610836"
    author: Peterson S
    q: 1
    i: "?"
    kind: theoretical
    rigour: 2
---

# GenAI output variability across repeated identical prompts undermines detection software, per the article

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r2` · `q1`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q1 i?` GenAI returns different results for the same inquiry prompt given repeatedly, which the article argues renders GenAI detection software ineffective. [→ Peterson S 2025](#peterson-s-2025)

## Evidence

### Peterson S 2025

Peterson S (2025). Addressing student use of generative AI in schools and universities through academic integrity reporting. Front. Educ. 10:1610836. https://doi.org/10.3389/feduc.2025.1610836

`q1 · i?` · `theoretical · r2`

Author-conducted demonstration repeating quantitative and qualitative prompts in OpenAI five times consecutively (Table 3). The article argues "GenAI has a qualitative output response structure, meaning responses generated from a single inquiry prompt will return diﬀerent results consecutively," rendering detection ineffective.

> "GenAI has a qualitative output response structure, meaning responses generated from a single inquiry prompt will return diﬀerent results consecutively. This feature is what renders GenAI detection software ineﬀective because the predictive and pattern-based responses change as their referenced datasets update"

## Discussion


## Related Claims
- [GPT-2 generates different text for the same prompt across repeated runs, demonstrating its stochastic output](gpt2-stochastic-output-varies-across-runs.md) — a narrower finding that bears on this claim
- [The GPT-4o question generator repeatedly asked the same questions, an issue the authors attribute to zero temperature and prompts that did not emphasize adapting to learner responses](cl-gpt4o-repeated-questions-limitation.md) — related
- [Detection-oriented integrity approaches are increasingly misaligned with GenAI-augmented assessment (theoretical argument)](detection-approaches-misaligned-genai-assessment.md) — related
- [The same prompt submitted simultaneously by three researchers returned three responses of different quality, illustrating LLM output inconsistency](llm-same-prompt-different-quality-responses.md) — related
