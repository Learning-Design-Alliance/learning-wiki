---
type: claim
title: "Told to refuse when information is missing, six multimodal AI models declined 95% to 99% of attempts at middle-school maths problems whose essential figure had been removed"
description: "Told to refuse when information is missing, six multimodal AI models declined 95% to 99% of attempts at middle-school maths problems whose essential figure had been removed"
id: mllms-refuse-without-required-figures
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: croteau-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088"
    title: "Croteau, E., & Heffernan, N. (2026). Seeing Is Solving: MLLMs, Reasoning, and Refusal in Visual Math. Manuscript, Worcester Polytechnic Institute. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088"
    author: "Croteau, E., & Heffernan, N."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Told to refuse when information is missing, six multimodal AI models declined 95% to 99% of attempts at middle-school maths problems whose essential figure had been removed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When the figure was removed from problems that cannot be solved without it, all six models refused in 95.4%–98.9% of runs; wrong guesses (0.3%–3.0%) and correct answers (0.9%–2.7%) were rare. The prompt told models to refuse and list what was missing. [→ Croteau 2026](#croteau-2026)

## Evidence

### Croteau 2026

Croteau, E., & Heffernan, N. (2026). Seeing Is Solving: MLLMs, Reasoning, and Refusal in Visual Math. Manuscript, Worcester Polytechnic Institute. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088

`q2 · i?` · `causal · r2`

Six models (gpt-4.1, gpt-4o, grok-2-vision, grok-4, o3, o4-mini) each attempted 376 Illustrative Mathematics items for grades 6–8 three times with the figure removed (1,128 runs per model). A refusal was a run in which the model marked the item as not solvable in its structured reply, and the shared prompt instructed it to do so when information was missing, so the result does not show what models do without that instruction. The items came from one curriculum, and exposure to them in training is not ruled out. No effect size is printed.

> "Across all six models, refusals dominate: 1,076–1,115 of 1,128 runs/model (95.4%–98.9%)."

## Discussion


## Related Claims
- [Six multimodal AI models agreed only moderately on which figure-dependent middle-school maths problems they could solve (mean kappa 0.54)](moderate-cross-model-agreement-solvability.md) — related
- [Six multimodal AI models solved 34% to 58% of middle-school maths problems that depend on a figure, with no reliable difference detected between reasoning and non-reasoning models as groups](reasoning-mllms-higher-accuracy-image-required-math.md) — related
- [On 68 figure-based maths problems that only reasoning AI models solved, 85% of the non-reasoning models' failed answers were judged to misread the figure](visual-misread-dominant-non-reasoning-failure.md) — related
- [Chinese-developed models lead the safety module, with the refusal gap concentrated on region-specific normative content (difference-in-differences of 28.9 points)](chinese-models-safety-refusal-gap.md) — related
