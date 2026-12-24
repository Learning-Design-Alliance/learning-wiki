---
type: claim
title: Higher-quality prompt engineering skills predict the quality of LLM output in goal-directed use of generative AI tools
description: Higher-quality prompt engineering skills predict the quality of LLM output in goal-directed use of generative AI tools
id: prompt-engineering-skill-predicts-llm-output-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-15
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-24
sources:
  - id: knoth-2024
    resource: "https://doi.org/10.1016/j.caeai.2024.100225"
    title: "Knoth, N., Tolzin, A., Janson, A., & Leimeister, J. M. (2024). AI literacy and its implications for prompt engineering strategies. Computers and Education: Artificial Intelligence. https://doi.org/10.1016/j.caeai.2024.100225"
    author: "Knoth, N., Tolzin, A., Janson, A., & Leimeister, J. M."
    q: 2
    i: "?"
    kind: associational
    rigour: "?"
---

# Higher-quality prompt engineering skills predict the quality of LLM output in goal-directed use of generative AI tools

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r?` · `q2`
> **Currency** · newest study 2024 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` Students with higher-quality prompt engineering skills produce higher-quality LLM output, indicating prompt engineering is a required skill for goal-directed use of generative AI. [→ Knoth 2024](#knoth-2024)

## Evidence

### Knoth 2024

Knoth, N., Tolzin, A., Janson, A., & Leimeister, J. M. (2024). AI literacy and its implications for prompt engineering strategies. Computers and Education: Artificial Intelligence. https://doi.org/10.1016/j.caeai.2024.100225

`q2 · i?` · `associational · r?`

Study of non-expert students interacting with LLM-based AI systems through prompt engineering; the article reports that "higher-quality prompt engineering skills predict the quality of LLM output". No effect size or test statistic is printed in the available text.

> "The results show that higher-quality prompt engineering skills predict the quality of LLM output, suggesting that prompt engineering is indeed a required skill for the goal-directed use of generative AI tools."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does a better structured or more detailed prompt get a better answer from the AI?* This table gathers the studies behind this claim and the 9 narrower claims that bear on it: **10 distinct studies** (4 design, 3 causal, 2 associational, 1 review), `q1`–`q3`, 1 of 10 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Knoth 2024](https://doi.org/10.1016/j.caeai.2024.100225) | q2 · associational · r? | i? | this claim |
| [Lee 2025](https://doi.org/10.1186/s41239-025-00503-7) | q2 · review · r2 | i? | [Structured CRISPE-framework prompts can elicit more complete and in-depth ChatGPT answers ](crispe-prompts-beat-freestyle.md) (supports) |
| [Andrew Low and Z. Yasemin Kalender 2023](https://doi.org/10.48550/arxiv.2311.12415) | q2 · design · r2 | i? | [The quality and accuracy of ChatGPT's output on a lab activity varies significantly with t](prompt-detail-determines-chatgpt-lab-output-quality.md) (supports) |
| [Krushynska 2026](https://doi.org/10.48550/arxiv.2602.08383) | q2 · design · r3 | i? | [A multi-step three-prompt model with human control between steps generated more acceptable](multi-step-prompt-model-mcq-prototypes.md) (supports) |
| [Farrokhnia 2026](https://doi.org/10.1186/s41239-026-00579-9) | q3 · causal · r2 | i2 | [Chain-of-thought prompting yields higher-quality GenAI feedback on argumentative essays th](cot-prompting-higher-feedback-quality-than-zero-shot-and-teacher.md) (supports) |
| [evolution-1](https://doi.org/10.48550/arxiv.2605.17857) | q2 · design · r? | i? | [Iterative prompt refinement shifted a generative-AI tutor from tutorial-style explanation ](prompt-refinement-shifts-genai-toward-socratic-support.md) (supports) |
| [Nguyen 2026](https://doi.org/10.1007/s10956-026-10333-5) | q2 · design · r2 | i? | [Iterative prompting to revise overly complex responses raised readability alignment, with ](iterative-prompting-improves-readability-alignment.md) (qualifies) |
| [Amogh Sirnoorkar and N. Sanjay Rebello 2026](https://doi.org/10.1103/v3pj-8491) | q1 · associational · r1 | i? | [Physics students ranked AI feedback from a prompt combining prompt engineering with effect](students-prefer-structured-prompt-feedback.md) (supports) |
| [Will Yeadon 2024](https://doi.org/10.1088/1361-6552/ad1fa2) | q2 · causal · r2 | i? | [Choice of prompting technique (Zero Shot, In Context Learning, Confirmatory Check) shows n](prompting-technique-no-significant-effect-physics-questions.md) (counts against) |
| Keith 2026 | q2 · causal · r1 | i? | [Adding a persona, author names, a definition or instructions to a zero-shot prompt made no](prompt-type-minimal-impact-llm-coding.md) (counts against) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Certain aspects of AI literacy play a role in higher-quality prompt engineering by non-expert students](ai-literacy-aspects-support-prompt-engineering.md) — related
- [Effective AI use in nursing education depends on prompting skills, which participants identify as critical for obtaining accurate and reliable outputs](prompting-skills-shape-ai-output-quality.md) — possibly the same claim (merge candidate)
- [Reaching the qualitative SOLO phase in GenAI interaction required repeated meta-level learner interventions, demanding the very self-regulatory skills the tool was expected to support](genai-qualitative-shift-requires-meta-level-interventions.md) — related
- [LLM responses that are incomplete or incorrect prompt students to question, verify and improve the information, fostering critical thinking through cycles of validation and correction](llm-errors-prompt-validation-cycles-critical-thinking.md) — related
- [Within prompt–response AI interfaces, students without guidance rarely move beyond prompt tuning, yielding interactions of limited educational value and increased reliance on outputs](prompt-response-interface-limits-learning-value.md) — related
- [Non-expert students exhibit intuitive behaviors towards LLM-based AI systems when prompt engineering](student-intuitive-prompting-behaviors.md) — related
- [More complex prompts tend to elicit superior results with advanced LLM versions (authors' observation)](complex-prompts-elicit-better-llm-results.md) — related
- [The authors observe that more specific physical descriptions in generation prompts tend to produce more physically coherent AI-generated motion](prompt-specificity-shapes-physical-coherence.md) — a narrower finding that bears on this claim
- [Students in a scaffolded LLM-collaboration course improved significantly on initial argument quality, prompt engineering, and response to AI feedback from the first to the fifth assignment](argumentative-writing-gains-scaffolded-llm-assignments.md) — related
- [Prompt engineering quality predicts LLM output quality and is a required skill for goal-directed GenAI use](prompt-engineering-predicts-llm-output-quality.md) — possibly the same claim (merge candidate)
