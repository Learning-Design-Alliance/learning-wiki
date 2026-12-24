---
type: claim
title: "A language model labelling group talk from high school maths lessons agreed well with human coding on explicit questions (κ = .778) and maths talk (κ = .722), but only moderately on need for help (κ = .562) and confusion (κ = .531)"
description: "A language model labelling group talk from high school maths lessons agreed well with human coding on explicit questions (κ = .778) and maths talk (κ = .722), but only moderately on need for help (κ = .562) and confusion (κ = .531)"
id: llm-classification-agreement-varies-by-construct
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: hur-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030"
    title: "Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D’Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030"
    author: "Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D’Angelo, C., & Bosch, N."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A language model labelling group talk from high school maths lessons agreed well with human coding on explicit questions (κ = .778) and maths talk (κ = .722), but only moderately on need for help (κ = .562) and confusion (κ = .531)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Human–LLM agreement on 200 randomly coded instances was high for the more objective constructs (explicit question κ = .778; discussing math κ = .722) and more moderate for need help (κ = .562) and might be confused (κ = .531). [→ Hur 2026](#hur-2026)

## Evidence

### Hur 2026

Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D’Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030

`q2 · i?` · `design · r2`

Reliability assessment of yes/no labels from a locally run Mistral model (Mistral-Small-3.2-24B), given automatic transcripts of small-group talk in 15 lessons by three teachers, against human judgment on 200 randomly selected instances, with sample size set by simulation-based power analysis (10,000 iterations) targeting a Cohen's κ confidence interval width below 0.2. Agreement between two human coders is not reported, so there is no human benchmark for the harder labels. The article reports "high agreement between humans and LLM" for explicit question and discussing math, and more moderate agreement for need help (κ = .562) and might be confused (κ = .531).

> "Inter - rater reliability showed high agreement between humans and LLM for the more objective con- structs “explicit question” (κ = .778) and “discussing math” ( κ = .722)."

## Discussion


## Related Claims
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — reports the opposite
- [LLM configurations show high within-configuration reliability when re-coding the same chat log dataset, with ChatGPT4o/temperature=0 highest](llm-within-configuration-reliability-high.md) — related
- The interview coding achieved high inter-rater reliability, with Cohen's Kappa of 0.82 between independent coders — related
- [An LLM-based AI Evaluator agrees with expert human raters on collaboration transcripts at a level similar to inter-expert agreement](llm-evaluator-agreement-matches-expert-raters.md) — related
- [The simulated learner tracks a real-student KT model with calibration error 0.049, and the helpfulness rubric transfers to real classroom transcripts](educlaw-bench-simulator-calibration.md) — related
- [LLM ratings of classroom transcripts are more correlated with each other than with expert human ratings, across the same and different tasks](llm-llm-agreement-exceeds-llm-human-classroom-ratings.md) — related
- An independent human second coder reached moderate agreement (kappa = 0.395) with the AI-assisted primary coding on the five-category outcome — related
- [LLM coders replicate many human discursive moves but lack questioning, adaptive responsiveness, and emotional expressiveness](claim-llms-replicate-discursive-moves-lack-questioning.md) — related
- [Systems Thinking Practices is the hardest CT construct to code reliably for both human raters and the LLM, requiring more explicitly operationalized rubrics](stp-low-reliability-complex-construct.md) — related
- [During member checks, multilingual 8th-grade students contested both LLM classifications of their talk and the coding scheme itself, especially the Off-task and Claim codes](students-contest-llm-talk-classifications-and-coding-scheme.md) — related
- [Unadjusted foundation models achieve only moderate agreement (Cohen's κ = 0.38–0.58) with expert annotations when classifying instructional moves in authentic classroom transcripts](llm-baseline-moderate-kappa-talk-moves.md) — related
- [A customised GPT-4 agreed with a human coder on over 90% of coded dialogue turns in both math and Chinese lessons](gpt4-human-coder-agreement-over-90-percent.md) — related
- [A multimodal LLM achieves moderate-to-substantial agreement with human consensus on well-defined CT practices but lower agreement on multi-component constructs like Physics Correctness and Systems Thinking](llm-human-agreement-ct-practices.md) — related
