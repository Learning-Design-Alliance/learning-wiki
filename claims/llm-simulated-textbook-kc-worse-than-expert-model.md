---
type: claim
title: LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model
description: LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model
id: llm-simulated-textbook-kc-worse-than-expert-model
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wang-et-al-2025
    resource: "https://arxiv.org/abs/2511.09935"
    title: "Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935"
    author: Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A three-prompt GPT-4o-mini KC extraction model identifying 569 KCs from 646 MCQs achieved an item-blocked RMSE of 0.4285, significantly higher (worse) than the expert-designed LOs-new-MCQ model's 0.4206 with 101 KCs. [→ Wang et al. 2025](#wang-et-al-2025)

## Evidence

### Wang et al. 2025

Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935

`q2 · i?` · `design · r2`

Cross-validation evaluation fitting an Additive Factor Model to student steps from the E-learning dataset, comparing the GPT-generated KC model against the teacher-coded LOs-new-MCQ model over ten random seeds with item-blocked RMSE. The three-prompt model "identified 569 KCs from 646 MCQs, achieved a RMSE of 0.4285", significantly higher than the expert model's 0.4206.

> "the resulting model, which identified 569 KCs from 646 MCQs, achieved a RMSE of 0.4285—a value significantly (𝑡(18) = 12.8944, 𝑝 < .001) higher than that of expert-designed LOs-new-MCQ model, which has 101 KCs and a RMSE of 0.4206."

## Discussion


## Related Claims
- [LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA](concept-extraction-redundant-kc-labels.md) — related
- [Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach](cosine-similarity-merging-improves-llm-kc-model.md) — related
- [KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270](kc-merge-threshold-rmse-tradeoff.md) — related
- [Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none](llm-top-five-kc-suggestions-partial-match.md) — related
- [LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC](llm-kc-labels-superfluous-wording.md) — related
- [Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains](human-experts-prefer-llm-generated-kcs.md) — related
