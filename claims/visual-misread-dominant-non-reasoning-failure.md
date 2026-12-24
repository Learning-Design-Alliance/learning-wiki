---
type: claim
title: "On 68 figure-based maths problems that only reasoning AI models solved, 85% of the non-reasoning models' failed answers were judged to misread the figure"
description: "On 68 figure-based maths problems that only reasoning AI models solved, 85% of the non-reasoning models' failed answers were judged to misread the figure"
id: visual-misread-dominant-non-reasoning-failure
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: croteau-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088"
    title: "Croteau, E., & Heffernan, N. (2026). Seeing Is Solving: MLLMs, Reasoning, and Refusal in Visual Math. Manuscript, Worcester Polytechnic Institute. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088"
    author: "Croteau, E., & Heffernan, N."
    q: 2
    i: "?"
    kind: qualitative
    rigour: 2
---

# On 68 figure-based maths problems that only reasoning AI models solved, 85% of the non-reasoning models' failed answers were judged to misread the figure

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · qualitative `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 68 items that at least one reasoning model solved and no non-reasoning model did, 58 of 68 failed non-reasoning answers (85.3%) misread the figure and 9 (13.2%) were refusals. Of the 68 correct reasoning answers, 15 (22.1%) also misread the figure and 52 (76.5%) had no error. [→ Croteau 2026](#croteau-2026)

## Evidence

### Croteau 2026

Croteau, E., & Heffernan, N. (2026). Seeing Is Solving: MLLMs, Reasoning, and Refusal in Visual Math. Manuscript, Worcester Polytechnic Institute. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088

`q2 · i?` · `qualitative · r2`

Hand coding of one correct and one failed answer for each of the 83 items (of 376) that one model family solved and the other did not, with model names hidden. The 68 items here were coded by the first author alone. On the other 15 items, which only non-reasoning models solved, two raters agreed modestly (Krippendorff's alpha 0.584 for non-reasoning answers), and the failed reasoning answers were 8 refusals and 7 misreadings. The items were chosen because the families differ, so the shares do not describe how often each family misreads figures in general. No effect size is printed.

> "non-reasoning losers were labeled Visual misread in 58/68 (85.3%; 95% CI [75.0, 91.8]) and refused in 9/68 (13.2%; 95% CI [7.1, 23.3]), while reasoning winners were labeled Visual misread in 15/68 (22.1%; 95% CI [13.8, 33.3])"

## Discussion


## Related Claims
- [Told to refuse when information is missing, six multimodal AI models declined 95% to 99% of attempts at middle-school maths problems whose essential figure had been removed](mllms-refuse-without-required-figures.md) — related
- [Six multimodal AI models solved 34% to 58% of middle-school maths problems that depend on a figure, with no reliable difference detected between reasoning and non-reasoning models as groups](reasoning-mllms-higher-accuracy-image-required-math.md) — related
- [Six multimodal AI models agreed only moderately on which figure-dependent middle-school maths problems they could solve (mean kappa 0.54)](moderate-cross-model-agreement-solvability.md) — related
- [Four process-level error categories account for roughly nine in ten attributed failures in VCoT geometry solving](four-process-error-categories-dominate-failures.md) — related
- [Multimodal input consistently improves accuracy but not F1, model size correlates moderately with performance, and reasoning models show mixed results](multimodality-size-reasoning-mixed-effects.md) — related
- [Some MLLM failures occur when a higher-level SciVis interpretation is grounded in an unsupported visual encoding rather than the encoding specified by the visualization and caption](mllm-encoding-mapping-error-unsupported-grounding.md) — a narrower finding that bears on this claim
- [MLLMs show recurring failures in fine-grained quantitative estimation, often identifying the encoding and measurement strategy but misestimating precise values](mllm-fine-grained-quantitative-misestimation-scivis.md) — related
- [LLM errors on multimodal physics problems fall into four categories, with visual processing errors most prevalent, and error type distribution does not differ significantly across models](four-category-llm-multimodal-error-taxonomy.md) — related
- [Vision-assisted extraction identified chart type in all sampled images but showed ±5–10% numeric estimation error and two failure modes correctable via mandatory review](llm-chart-extraction-accuracy-failure-modes.md) — related
- [A three-step structured multimodal dialogue intervention corrected 82% of baseline errors and raised multimodal accuracy to 95%, with visual processing errors corrected at 100% but context misinterpretation errors resistant](structured-dialogue-corrects-82-percent-llm-errors.md) — related
