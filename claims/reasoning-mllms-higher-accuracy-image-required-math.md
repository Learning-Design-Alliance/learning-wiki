---
type: claim
title: "Six multimodal AI models solved 34% to 58% of middle-school maths problems that depend on a figure, with no reliable difference detected between reasoning and non-reasoning models as groups"
description: "Six multimodal AI models solved 34% to 58% of middle-school maths problems that depend on a figure, with no reliable difference detected between reasoning and non-reasoning models as groups"
id: reasoning-mllms-higher-accuracy-image-required-math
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

# Six multimodal AI models solved 34% to 58% of middle-school maths problems that depend on a figure, with no reliable difference detected between reasoning and non-reasoning models as groups

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 376 figure-dependent items shown with their figures, o4-mini (57.7%, 95% CI 52.7 to 62.8) and o3 (52.4%, 47.3 to 57.5) solved the most, the third reasoning model, grok-4, solved 40.2%, and the three non-reasoning models solved 34.0% to 42.6%. The gap between the two families (+12.77 percentage points) was not statistically reliable (p=0.197). [→ Croteau 2026](#croteau-2026)

## Evidence

### Croteau 2026

Croteau, E., & Heffernan, N. (2026). Seeing Is Solving: MLLMs, Reasoning, and Refusal in Visual Math. Manuscript, Worcester Polytechnic Institute. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1088

`q2 · i?` · `causal · r2`

Three reasoning models (grok-4, o3, o4-mini) and three non-reasoning models (gpt-4.1, gpt-4o, grok-2-vision) each attempted 376 Illustrative Mathematics items for grades 6–8 three times with the figure; an item counted as solved when at least two of three runs were correct. Permutation tests with only three models a side detected no reliable family difference in accuracy (p=0.197), refusals with the figure present (+8.63 points, p=0.298) or run-to-run consistency (−2.30 points, p=0.400). Each model gave the same correctness result in all three runs on 79% to 85% of items. No standardized effect size is printed.

> "Reasoning models achieve the highest majority-correct item-level solved rates (o4-mini 57.7%, o3 52.4%), while non-reasoning models range from mid-30s to low-40s."

## Discussion


## Related Claims
- [Told to refuse when information is missing, six multimodal AI models declined 95% to 99% of attempts at middle-school maths problems whose essential figure had been removed](mllms-refuse-without-required-figures.md) — related
- [Six multimodal AI models agreed only moderately on which figure-dependent middle-school maths problems they could solve (mean kappa 0.54)](moderate-cross-model-agreement-solvability.md) — related
- [On 68 figure-based maths problems that only reasoning AI models solved, 85% of the non-reasoning models' failed answers were judged to misread the figure](visual-misread-dominant-non-reasoning-failure.md) — related
- [On the MathDial problem set with SymPy access, o3-mini(high) and Claude 3.5 Sonnet achieved the highest problem-solving accuracy at 90.00%](o3-mini-highest-mathdial-accuracy.md) — related
- [Multimodal input consistently improves accuracy but not F1, model size correlates moderately with performance, and reasoning models show mixed results](multimodality-size-reasoning-mixed-effects.md) — related
- [Multimodal prompts caused o4-mini to skip numerical integration and produce only qualitative final responses despite recovering much of the analytical structure](multimodal-prompts-cause-skipped-numerical-integration.md) — related
- [Only the well-specified text-only prompt produced a correct quantitative result from o4-mini, while underspecified prompts led to numerical errors and misleading final results](prompt-specificity-shapes-lrm-physics-solution-correctness.md) — related
- [LLM accuracy drops from 96% on text-only to 74% on multimodal physics problems, with significant differences emerging among models](multimodal-physics-accuracy-drops-to-74-percent.md) — related
- [The Multimodal Interference Effect: mapping visual representations to physical concepts degrades LLM performance even on non-visual problem aspects](multimodal-interference-effect-llms.md) — related
