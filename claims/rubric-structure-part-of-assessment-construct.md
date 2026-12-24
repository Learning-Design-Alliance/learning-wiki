---
type: claim
title: "Rewording a language model's marking prompt changed its balanced accuracy by 1 percentage point, while redesigning the rubric lowered it by 27 points"
description: "Rewording a language model's marking prompt changed its balanced accuracy by 1 percentage point, while redesigning the rubric lowered it by 27 points"
id: rubric-structure-part-of-assessment-construct
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: moiz-imran-2026
    resource: "https://doi.org/10.48550/arXiv.2606.23205"
    title: "Imran, M., & Bulathwela, S. (2026). The Correct Answer Trap: Pedagogically-Grounded Detection and Feedback for Hidden Misconceptions. PEAF 2026: Workshop on Pedagogical Evaluation of Automated Feedback. https://doi.org/10.48550/arXiv.2606.23205"
    author: "Imran, M., & Bulathwela, S."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Rewording a language model's marking prompt changed its balanced accuracy by 1 percentage point, while redesigning the rubric lowered it by 27 points

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across three prompt variants for detecting misconceptions in maths explanations, on the same model and test set, balanced accuracy differed by only 1 percentage point for minor wording changes but dropped 27 percentage points when the rubric was redesigned as a holistic one. [→ Moiz Imran 2026](#moiz-imran-2026)

## Evidence

### Moiz Imran 2026

Imran, M., & Bulathwela, S. (2026). The Correct Answer Trap: Pedagogically-Grounded Detection and Feedback for Hidden Misconceptions. PEAF 2026: Workshop on Pedagogical Evaluation of Automated Feedback. https://doi.org/10.48550/arXiv.2606.23205

`q2 · i?` · `causal · r2`

Prompt-variant experiment reported briefly in the Method section, on the same model and test set of Eedi student responses. The model is not named and no significance test or per-prompt scores are printed. The rubric kept for the study sorted answers into clear reasoning, needs clarification, misconception detected, and wrong answer. The paper reports a "1 percentage point (pp) balanced accuracy difference" for wording changes versus a "27pp drop" for rubric redesign.

> "Testing three prompt variants on the same model and test set, we find performance robust to minor wording changes (1 percentage point (pp) balanced accuracy difference) but sensitive to holistic rubric redesign (27pp drop)."

## Discussion


## Related Claims
- [Removing detailed rubric explanations from prompts improved grading accuracy across all approaches in an ablation study](simplified-prompts-outperform-detailed-rubrics.md) — related
- [Rubric-enhanced prompting (Variant 2) raises LLM assigned scores relative to the no-rubric baseline, with model-specific gaps at particular taxonomy levels](rubric-prompting-raises-llm-assigned-scores.md) — related
- [DysLexLens is moderately robust to paraphrased queries (Answer Relevancy 0.58) but sensitive to keyword-perturbed queries (0.34)](query-robustness-paraphrase-keyword-perturbation.md) — related
- [Prompt-based scoring prompts developed on one year's test generalize to the next year's edition with only minor adjustments](prompt-scoring-generalizes-across-test-editions.md) — related
- [A construction-focused correctness rubric underperformed behavior-focused and undefined prompts for LLM scoring of code explanations](construction-rubric-underperformed-llm-scoring.md) — related
- [Small input perturbations such as minor spelling errors can reduce state-of-the-art dialogue and assessment model accuracy by over 30%](its-dialogue-models-brittleness-perturbations.md) — related
- [The two targeted ablations produce small, partially counter-directional effects: removing the construct map does not materially change the composite score (p = 0.34 on equivalence)](varia-ablation-null-effects.md) — a narrower finding that bears on this claim
- [Prompt quality and detailed scoring rubrics significantly influence the accuracy and consistency of LLM-generated grades](prompt-rubric-quality-drives-llm-grading.md) — related
- [Giving a language model the mark scheme cut false alarms against students with correct reasoning from 25.4% to 18.0% but did not help it find hidden misconceptions](mark-scheme-reduces-false-positives.md) — related
- [Frontier LLMs achieve the best balance between detecting misconceptions in correct-answer cases and not over-flagging correct students, while fine-tuned local models achieve under 58% TM recall](frontier-llms-best-balance-tm-detection.md) — related
- [Prompt composition shifts LLM grading bias: rubric-only prompts yield stricter grading, examples-only prompts more lenient grading, and combining both produces the best results](rubric-examples-prompt-variant-balances-grading-bias.md) — related
- [A fine-tuned BERT classifier found only 57% of the misconceptions hidden behind correct maths answers while catching every wrong-answer case](fine-tuned-classifiers-miss-correct-answer-misconceptions.md) — related
