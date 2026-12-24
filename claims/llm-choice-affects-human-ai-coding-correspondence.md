---
type: claim
title: "Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure"
description: "Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure"
id: llm-choice-affects-human-ai-coding-correspondence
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
    kind: design
    rigour: 2
---

# Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Correlation with human codes differed across four models (partial η² = .19, p < .001), though Claude Sonnet 4 and GPT 4.1 Full did not reliably differ. [→ Keith 2026](#keith-2026)
`q2 i?` GPT 4.1 Mini correlated less well with human codes than every other model and had the highest error rate (26%, against 13% for Claude Sonnet 4). [→ Keith 2026 (2)](#keith-2026-2)

## Evidence

### Keith 2026

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `causal · r1`

Four models, five zero-shot prompt types and three coding dimensions were crossed on 67 papers covering four theories, by 39 students in one US university's criminological theory course, and Fisher Z-transformed correlations with human codes were compared across the 240 cells (model R² = .63). Human codes were agreed by consensus and no inter-rater reliability could be calculated.

> "Agreement with human scores differed across models (partial η² = .19)."

### Keith 2026 (2)

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `design · r2`

Tukey-adjusted contrasts put GPT 4.1 Mini below all other models on correlation (all Δz > 0.10, p < .007), while GPT 4.1 Full and Claude Sonnet 4 did not differ (Δz = 0.02, p = .88). Estimated error rates were 13% for Claude Sonnet 4, 15% for GPT 4.1 Full, 20% for Gemini 2.5 Pro and 26% for GPT 4.1 Mini, all differences p < .001. Claude Sonnet 4 had almost no bias (-0.03, 95% CI -0.06 to 0.00, on a scale from -1 to 1); the others credited more concepts than the humans did (0.13, 0.15 and 0.23).

> "GPT4.1 Mini was significantly worse than all other models (all Δzs > 0.10, ps <.007), standing alone in the lowest tier."

## Discussion


## Related Claims
- [Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly](coding-dimension-listing-easier-than-correct-defining.md) — related
- [Chatbots' simulated survey answers correlated .5 to .73 with 19 adults' own answers, and more closely when the prompt included each person's interview](claude-highest-human-alignment-interview-prompts.md) — related
- [Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts](theory-complexity-affects-llm-coding-agreement.md) — related
- [Human-LLM agreement is moderated by code properties, multi-model consensus, and model-reported confidence](agreement-moderators-tiers-consensus-confidence.md) — related
- [GPT-4o mini achieved the lowest ACT balance MAE (6.12) in replicating human supervisor ratings across 49 full transcripts](gpt-4o-mini-lowest-act-balance-mae.md) — related
- [The LLM observation function's per-answer mastery evidence correlates with true mastery at r = 0.68 pooled, but only r ≈ 0.15 within the weak tier, making it least reliable for low-ability learners](collearn-observation-function-within-tier-reliability.md) — related
- [Claude's few-shot scoring behaved erratically across items: best few-shot model on Item 1 but by far the worst model on Item 2](claude-erratic-few-shot-performance-across-items.md) — related
- [Grammatical Accuracy is the most stable and objective scoring dimension for LLMs, while Task Response is the most challenging](grammatical-accuracy-most-stable-llm-scoring-dimension.md) — related
- [LLM grading performance relative to human graders is mixed: comparable in 12 reviewed cases, worse in 11, with the strongest alignment on short, straightforward tasks](llm-grading-mixed-against-human-raters.md) — related
- [GPT-style (decoder-only) models agreed less with human scorers than encoder-based models on short-answer items in a meta-regression of eight studies, though the gap was not reliable in every analysis](decoder-only-underperforms-encoders-scoring.md) — related
- [Llama 4 Maverick shows the strongest human-LLM alignment, while Claude Sonnet 4 performs weakest with poor calibration](llama-strongest-human-llm-alignment-claude-weakest.md) — related
- [LLM-generated erroneous code aligns with authentic student errors at levels that depend on model and prompting strategy, with Claude Sonnet 4 most consistently aligned](llm-error-alignment-depends-on-model-and-prompting-strategy.md) — related
- [LLMs differ systematically in grading strictness, forming liberal, restrictive, and balanced grading styles on programming assignments](llms-differ-liberal-restrictive-balanced-grading-styles.md) — related
- [Inter-rater reliability between human experts and AI coding is very low](low-irr-experts-vs-ai-coding.md) — related
- [LLM marking of code-based scientific plots achieves exceptionally strong rank-order agreement with human markers](llm-plot-marking-strong-rank-agreement.md) — related
- [Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding](prompt-type-minimal-impact-llm-coding.md) — related
