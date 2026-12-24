---
type: claim
title: "Human–machine agreement on openness and depth was higher under a rubric revised to operationalize pedagogical constructs"
description: "Human–machine agreement on openness and depth was higher under a rubric revised to operationalize pedagogical constructs"
id: rubric-revision-improves-machine-alignment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
sources:
  - id: pei-yu-tseng-2026
    resource: "https://doi.org/10.48550/arxiv.2606.23629"
    title: "Pei-Yu Tseng, Mahir Akgun, and Peng Liu. (2026). Why Machines Misread Pedagogical Quality: Human–Machine Alignment in LLM-Based Pretest Question Evaluation. arXiv preprint. https://arxiv.org/abs/2606.23629 [doi:10.48550/arxiv.2606.23629](https://doi.org/10.48550/arxiv.2606.23629)"
    author: Pei-Yu Tseng, Mahir Akgun, and Peng Liu
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Human–machine agreement on openness and depth was higher under a rubric revised to operationalize pedagogical constructs

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly
> **Design limits** · Pei-Yu Tseng 2026: the intervention came bundled with another change (read from the study by two models, 2026-11-04)

## Subclaims
`q2 i?` With direct evaluation, openness agreement was 83.3% under the revised rubric against 55.7% under the initial one, and depth agreement was 95.0% against 70.5%; each rubric was applied to its own set of generated questions. [→ Pei-Yu Tseng 2026](#pei-yu-tseng-2026)

## Evidence

### Pei-Yu Tseng 2026

Pei-Yu Tseng, Mahir Akgun, and Peng Liu. (2026). Why Machines Misread Pedagogical Quality: Human–Machine Alignment in LLM-Based Pretest Question Evaluation. arXiv preprint. https://arxiv.org/abs/2606.23629 [doi:10.48550/arxiv.2606.23629](https://doi.org/10.48550/arxiv.2606.23629)

`q2 · i?` · `causal · r1`

Experiment 2 (revised rubric, direct evaluation) compared machine scores with human instructor ratings on a question pool generated under the revised rubric, so the questions differ from those in Experiment 1. The quote reports the printed agreement, bias and MSE changes; no standardised effect size is printed.

> "openness agreement increased from 55.7% to 83.3%, bias decreased from 0.66 to 0.22, and MSE from 1.08 to 0.32. For depth, agreement increased from 70.5% to 95.0%, with very small remaining error."

## Discussion

## Related Claims

- [Prompt quality and detailed scoring rubrics significantly influence the accuracy and consistency of LLM-generated grades](prompt-rubric-quality-drives-llm-grading.md) — the general claim this finding bears on, with the studies behind it
- [Combining the revised rubric with rationale-first evaluation yields the highest human–machine alignment, with dimension-specific gains](combined-rubric-rationale-highest-alignment.md) — related
- [Under the initial rubric with direct evaluation, machine raters systematically underestimate openness while relevance and clarity align near-perfectly](initial-rubric-openness-systematic-underestimation.md) — related
- [Rationale-first evaluation improves depth alignment under the initial rubric but yields only limited gains for openness](rationale-first-limited-gains-openness.md) — related
- [Focused rubric refinement that made required physics and scoring conditions explicit reduced AI–official disagreements on targeted questions (e.g., Grover item MAD 1.1 to 0.4 marks, r 0.70 to 0.82)](explicit-rubric-conditions-reduce-ai-disagreement.md) — related
- [Systems Thinking Practices was the hardest computational thinking construct to code reliably for both human raters and the LLM, and the authors call for more explicitly operationalized rubrics](stp-low-reliability-complex-construct.md) — related
- [GPT-4o's rubric-guided grading of team communication disagreed with instructors at near-chance levels (55% RMSE), while GPT-5.2 improved but remained insufficiently aligned (35%)](llm-communication-grading-insufficient-alignment-ttx.md) — related
- [Adding explanation text to rubric items targeting observed machine-grading errors cut cases where GPT-4o differed from both human graders from 21.7% to 9.6% on Question 2](rubric-explanation-targeting-machine-errors.md) — related
