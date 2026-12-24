---
type: claim
title: "Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding"
description: "Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding"
id: prompt-type-minimal-impact-llm-coding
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
---

# Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Prompt type had no reliable main effect on correlation with human codes (partial η² = .03, p = .136) and only small effects on error rate, but its effect depended on the coding task. [→ Keith 2026](#keith-2026)

## Evidence

### Keith 2026

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `causal · r1`

Five prompt types (plain zero-shot, or with a persona, the theorists' names, a definition or coding instructions) were crossed with four models and three coding dimensions on 67 papers by 39 students in one course. No pairwise contrast on correlation was significant (largest |Δz| = 0.10, all p > .077). Prompt type did affect error rate (p < .001), but explained only 0.1% of deviance. It interacted with coding dimension (correlation: partial η² = .09, p = .010): the authors saw some indication that definitions or instructions reduced errors in judging correct definitions but impaired detection of listed concepts. Over-crediting was greatest with instructions (0.157) and least with definitions (0.079). Few-shot and chain-of-thought prompts were not tested.

> "Prompt type showed no overall main effect (partial η² = .03)."

## Discussion

## Related Claims

- [Higher-quality prompt engineering skills predict the quality of LLM output in goal-directed use of generative AI tools](prompt-engineering-skill-predicts-llm-output-quality.md) — the general claim this finding bears on, with the studies behind it
- [Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly](coding-dimension-listing-easier-than-correct-defining.md) — related
- [Curricular chain-of-thought prompting improves competency-classification accuracy over zero-shot, with gains concentrated in larger models, while definition-based prompting does not improve performance](curricular-cot-improves-accuracy-larger-models.md) — related
- [In blind verification, model selection matters more than source type: Bradley-Terry ranking interleaves human coders and LLMs, with per-model win rates spanning significant human advantage to numerical LLM advantage](bradley-terry-model-selection-matters-more-than-source-type.md) — related
- [Chain-of-thought prompting yields higher-quality GenAI feedback on argumentative essays than Zero-shot prompting and teacher feedback](cot-prompting-higher-feedback-quality-than-zero-shot-and-teacher.md) — related
- [Reasoning-capable model variants and chain-of-thought prompting yield no measurable improvement in either alignment axis for classroom evaluation](reasoning-variants-no-alignment-improvement.md) — related
- [Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions](variance-decomposition-model-prompt-weak-levers.md) — related
- [In-context learning did not consistently improve LLM annotation reliability over zero-shot prompting for engagement coding](icl-no-better-than-zero-shot-engagement-coding.md) — related
- [A construction-focused correctness rubric underperformed behavior-focused and undefined prompts for LLM scoring of code explanations](construction-rubric-underperformed-llm-scoring.md) — related
- [Prompting with category information or few-shot examples yields limited improvement in distribution alignment, with zero-shot closest for most models](prompting-strategies-limited-alignment-gain.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
- [Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts](theory-complexity-affects-llm-coding-agreement.md) — related
- [Giving GPT-4 up to six example essays did not appreciably improve its coding of student essays for self-affirmation over instructions alone, with accuracy staying at 0.89 to 0.91](gpt4-zero-shot-below-finetuned-bert-fewshot-plateau.md) — related
- [Prompting technique effects are task-dependent: few-shot and self-consistency help, while chain-of-thought helps praise detection but hurts error recognition](prompting-techniques-task-dependent-tutor-moves.md) — a broader claim this one bears on
