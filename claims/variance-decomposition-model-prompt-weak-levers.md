---
type: claim
title: Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions
description: Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions
id: variance-decomposition-model-prompt-weak-levers
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
sources:
  - id: michael-hardy-2026
    resource: "https://doi.org/10.48550/arxiv.2603.00883"
    title: "Michael Hardy, Yunsung Kim. (2026). Knowledge without Wisdom: Measuring Misalignment between LLMs and Intended Impact. arXiv. https://arxiv.org/abs/2603.00883 [doi:10.48550/arxiv.2603.00883](https://doi.org/10.48550/arxiv.2603.00883)"
    author: Michael Hardy, Yunsung Kim
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# Model and prompt choice account for only a small share of misalignment error, which concentrates in transcript-conditioned higher-order interactions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r3` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A fully crossed Generalizability Theory decomposition shows LLM and PROMPT main effects explain little squared error (median shares 0.07 and 0.02), while higher-order interactions conditioning on classroom text dominate. [→ Michael Hardy 2026](#michael-hardy-2026)
`q2 i?` The dominant variance shares occur in interactions such as LLM×ITEM×OBS (0.19) and LLM×PROMPT×OBS (0.14), with a cell-specific remainder of 0.24. [→ Michael Hardy 2026](#michael-hardy-2026)

## Evidence

### Michael Hardy 2026

Michael Hardy, Yunsung Kim. (2026). Knowledge without Wisdom: Measuring Misalignment between LLMs and Intended Impact. arXiv. https://arxiv.org/abs/2603.00883 [doi:10.48550/arxiv.2603.00883](https://doi.org/10.48550/arxiv.2603.00883)

`q2 · i?` · `associational · r3`

Fully crossed random-effects variance decomposition (Table 1) of squared misalignment error over OBS, ITEM, LLM, PROMPT facets. The abstract states model and/or prompting strategy "only reliably accounts for 15% of all measured misalignment error."

> "the main effects of LLM and PROMPTexplain only a small portion of the squared-error landscape (median shares 0.07 and 0.02)"

## Discussion


## Related Claims
- Zero-shot prompt type has minimal impact on LLM-human coding concordance — related
- Prompt type interacts with coding dimension in error rates: definitions and instructions can impair detection of listing — related
- Prompt settings and temperature settings have significant main effects on correlations among the three LLM chatbots — related
- LLM-human agreement is highest for identifying whether students listed a concept and lowest for judging definition correctness — related
- [In classroom video labeling, high raw agreement (often exceeding 90%) co-occurred with low chance-corrected κ due to temporal misalignment](raw-agreement-kappa-paradox-classroom-video.md) — related
- [LLM-assigned difficulty labels fail to predict empirical item difficulty in classroom retrieval practice (ρ=0.06), as do co-generated Bloom levels (ρ=0.02)](llm-difficulty-labels-fail-to-predict-empirical-item-difficulty.md) — related
- [Off-the-shelf LLMs are systematically misaligned with human item-difficulty judgments and struggle to simulate lower-proficiency states](off-the-shelf-llms-misaligned-human-difficulty-judgments.md) — related
- [During member checks, multilingual 8th-grade students contested both LLM classifications of their talk and the coding scheme itself, especially the Off-task and Claim codes](students-contest-llm-talk-classifications-and-coding-scheme.md) — related
- [Reasoning-capable model variants and chain-of-thought prompting yield no measurable improvement in either alignment axis for classroom evaluation](reasoning-variants-no-alignment-improvement.md) — related
- [GPT-4o and GPT-5.2 achieve higher accuracy and more fully correct answers on university IVDA multiple-choice questions than the smaller Mistral-7B and DeepSeek-R1 models](gpt-models-outperform-smaller-llms-on-ivda-mcqs.md) — related
- [Smaller local LLMs show a minor position bias toward option ordering and partially guessing-like error variation, but accuracy remains relatively stable across permutations and repeated sampling runs](minor-position-bias-and-partial-guessing-in-small-llms.md) — related
- [GPT-4o mini achieved the lowest ACT balance MAE (6.12) in replicating human supervisor ratings across 49 full transcripts](gpt-4o-mini-lowest-act-balance-mae.md) — related
- [Prompt-level interventions to reduce cognates mostly failed, while lower sampling temperature and model self-checking offered partial mitigation](prompt-interventions-cognate-mitigation.md) — related
- [LLMs struggle with nuanced coding schemes but binary question detection is feasible with simple prompts](llm-struggle-nuanced-coding-binary-feasible.md) — related
- Sampling error accounts for only 0.015% of the variance, suggesting small bias from sampling error — related
- [Model choice, prompting configuration, and rubric component all significantly affect LLM-human agreement, with significant interactions](mixed-effects-model-significant-main-and-interaction-effects.md) — related
- [Higher GAI temperature setting (0.9) was associated with higher student ratings of virtual simulated patients, with a small effect](gai-temperature-0-9-higher-ratings.md) — related
- [A small set of latent factors (3–4) predicts individual error patterns far better than graph-type or question-type decompositions](latent-factors-outperform-design-categories.md) — related
- [In the generalizability study, students (16.47%) and residual error (55.38%) dominate score variance, with items at 9.98% and occasions at 2.10%](gtheory-variance-components-pio-vsaq.md) — related
- [High LLM performance often impedes accurate item difficulty estimation, as models struggle to simulate student capability limitations even when explicitly prompted to adopt specific proficiency levels](high-performance-impedes-difficulty-estimation.md) — related
- [LLM difficulty estimates are systematically misaligned with human judgments, and instead of aligning with humans, models converge toward a shared machine consensus](llm-difficulty-misalignment-machine-consensus.md) — related
