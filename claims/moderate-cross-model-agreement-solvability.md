---
type: claim
title: "Six multimodal AI models agreed only moderately on which figure-dependent middle-school maths problems they could solve (mean kappa 0.54)"
description: "Six multimodal AI models agreed only moderately on which figure-dependent middle-school maths problems they could solve (mean kappa 0.54)"
id: moderate-cross-model-agreement-solvability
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

# Six multimodal AI models agreed only moderately on which figure-dependent middle-school maths problems they could solve (mean kappa 0.54)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Pairwise Cohen's kappa on whether a model solved an item in at least two of three runs averaged 0.54: 0.64 among the three non-reasoning models, 0.56 among the three reasoning models and 0.50 across the two families. All six models solved 76 of the 376 items. [→ Croteau 2026](#croteau-2026)

## Evidence

### Croteau 2026

Croteau, E., & Heffernan, N. (2026). Seeing Is Solving: MLLMs, Reasoning, and Refusal in Visual Math. Manuscript, Worcester Polytechnic Institute. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088

`q2 · i?` · `causal · r2`

Agreement among six models on 376 Illustrative Mathematics items (grades 6–8) shown with their figures, counting an item as solved when at least two of three runs were correct. Pairwise kappa ranged from 0.39 to 0.68. The differences between family averages are descriptive; no test of them is reported. No standardized effect size applies.

> "Within-family agreement exceeded cross-family: the non-reasoning trio averaged κ = 0.64, the reasoning trio κ = 0.56, while cross-family pairs averaged κ = 0.50."

## Discussion


## Related Claims
- [Told to refuse when information is missing, six multimodal AI models declined 95% to 99% of attempts at middle-school maths problems whose essential figure had been removed](mllms-refuse-without-required-figures.md) — related
- [Same-model LLM configuration pairs agree more than cross-model pairs, and agreement decreases monotonically as temperature difference increases](llm-pairwise-agreement-model-type-temperature.md) — a broader claim this one bears on
- [Six multimodal AI models solved 34% to 58% of middle-school maths problems that depend on a figure, with no reliable difference detected between reasoning and non-reasoning models as groups](reasoning-mllms-higher-accuracy-image-required-math.md) — related
- [On 68 figure-based maths problems that only reasoning AI models solved, 85% of the non-reasoning models' failed answers were judged to misread the figure](visual-misread-dominant-non-reasoning-failure.md) — related
- [Same-center cross-organ handbook agreement exceeds different-center same-organ agreement by 0.024, but the institution contrast is sensitive to coverage thresholds and document selection](same-center-cross-organ-agreement-exceeds-cross-center-same-organ.md) — related
