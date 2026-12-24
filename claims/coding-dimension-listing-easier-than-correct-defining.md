---
type: claim
title: "Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly"
description: "Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly"
id: coding-dimension-listing-easier-than-correct-defining
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: keith-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    title: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    author: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: keith-2026-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    title: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    author: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across four models and five prompts, the correlation with human codes was r = .75 for listing a concept, .67 for defining it and .56 for defining it correctly (partial η² = .39). [→ Keith 2026](#keith-2026)
`q2 i?` Estimated error rates followed the same order: 11% for listing, 19% for defining and 27% for correctly defining, where the models also over-credited students most. [→ Keith 2026 (2)](#keith-2026-2)

## Evidence

### Keith 2026

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `causal · r1`

Four models with five zero-shot prompt types coded 67 papers by 39 students in one US university's criminological theory course, and their concept counts were correlated with human codes in 240 design cells. Listing agreed better than defining, and defining better than correctly defining (all p < .001). Human codes were agreed by consensus and no inter-rater reliability could be calculated.

> "Listing surpassed defining (Δz = 0.15, p < .001) and correctly defining (Δz = 0.33, p < .001); defining also exceeded correctly defining (Δz = 0.18, p < .001)."

### Keith 2026 (2)

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `causal · r2`

In a mixed-effects error model (8,040 observations from 39 students) all differences between the three dimensions were significant (Tukey-adjusted p < .001). In a separate model of bias, on a scale from -1 to 1, the models credited more concepts than the human coders did, most of all for correct definitions (0.254, against 0.071 for defining and 0.027 for listing).

> "Listing showed the lowest error rate (logit = -2.08, SE = 0.07, p̂  = .11), followed by defining (-1.48, 0.07, .19) and correctly defining (-0.99, 0.07, .27)."

## Discussion


## Related Claims
- [Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding](prompt-type-minimal-impact-llm-coding.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
- [Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts](theory-complexity-affects-llm-coding-agreement.md) — related
- [Anchored judge prompts restore score discrimination and raise the reward's agreement with independent human ratings (Spearman ρ 0.672→0.741)](judge-anchoring-raises-human-agreement.md) — related
- [Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions](variance-decomposition-model-prompt-weak-levers.md) — related
- [LLM scoring performance is dimension-specific: Reasoning shows the strongest agreement and Terminology the weakest across all three strategies](dimension-specific-scoring-reasoning-strongest-terminology-weakest.md) — a narrower finding that bears on this claim
- [The LLM evaluator score discriminates between simulated-student motivation profiles](llm-evaluator-discriminates-student-profiles.md) — related
