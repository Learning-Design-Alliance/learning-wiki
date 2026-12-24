---
type: claim
title: "Informational errors account for more than 95% of LLM incorrect responses on the TMLSE, exceeding logical and statistical errors"
description: "Informational errors account for more than 95% of LLM incorrect responses on the TMLSE, exceeding logical and statistical errors"
id: informational-errors-dominant-llm-failure-mode
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: wang-fang-yu-2026
    resource: "https://doi.org/10.1097/JCMA.0000000000001445"
    title: "Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling. (2026). Generative AI in the Taiwan Medical Laboratory Scientist Examination: Performance and educational utility. Journal of the Chinese Medical Association. https://doi.org/10.1097/JCMA.0000000000001445"
    author: Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Informational errors account for more than 95% of LLM incorrect responses on the TMLSE, exceeding logical and statistical errors

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Across all four models, informational errors (failure to retrieve or apply accurate domain knowledge) constituted the predominant failure mode, at more than 95% of incorrect responses. [→ Wang Fang-Yu 2026](#wang-fang-yu-2026)

## Evidence

### Wang Fang-Yu 2026

Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling. (2026). Generative AI in the Taiwan Medical Laboratory Scientist Examination: Performance and educational utility. Journal of the Chinese Medical Association. https://doi.org/10.1097/JCMA.0000000000001445

`q3 · i?` · `design · r2`

Three blinded senior medical laboratory scientists classified all incorrect responses (e.g., 915 for GPT-3.5 at 95.6% informational; 186 for GPT-5.2 at 98.9%) into informational, logical, or statistical categories. The classification was based on the models' answers and explanations.

> "Overall, informational errors accounted for the vast majority of incorrect responses across all models, whereas logical and statistical errors were relatively infrequent, implying that errors in LLMs are primarily driven by limitations in domain knowledge rather than by reasoning or calculation."

## Discussion


## Related Claims
- [An exploratory LLM-judge audit labels knowledge gaps (39.1%) and reasoning errors (26.9%) as the most frequent failure modes among incorrect frontier-model responses](llm-judge-audit-failure-modes.md) — related
- [AI chatbots' incorrect answers on the CINECA test are predominantly logical errors rather than information or statistical errors](chatbot-incorrect-answers-predominantly-logical-errors.md) — reports the opposite
- [Zero-shot LLM errors follow four recurring patterns: over-interpretation, failure to detect relevant information, hallucination, and failure to generate a response](llm-competency-error-patterns-four-types.md) — related
- [Clinical reasoning and prioritization failures dominated LLM errors on the NNLE](clinical-reasoning-prioritization-error-dominance.md) — related
- [LLM errors on multimodal physics problems fall into four categories, with visual processing errors most prevalent, and error type distribution does not differ significantly across models](four-category-llm-multimodal-error-taxonomy.md) — related
