---
type: claim
title: "On LectureBank, LECDPR's two-stage prompting retains strong performance with a 1.5B LLM, while marginal gains vanish once the Qwen2 family exceeds 7B parameters"
description: "On LectureBank, LECDPR's two-stage prompting retains strong performance with a 1.5B LLM, while marginal gains vanish once the Qwen2 family exceeds 7B parameters"
id: two-stage-prompting-robust-across-llm-scales
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiao-et-al-2026
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: xiao-et-al-2026-2
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# On LectureBank, LECDPR's two-stage prompting retains strong performance with a 1.5B LLM, while marginal gains vanish once the Qwen2 family exceeds 7B parameters

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` LECDPR retains strong prerequisite-prediction performance when the text-generation LLM is as small as Qwen2-1.5B. [→ Xiao et al. 2026](#xiao-et-al-2026)
`q2 i?` Once the Qwen2 family exceeds 7B parameters, the marginal gain from larger LLMs vanishes. [→ Xiao et al. 2026 (2)](#xiao-et-al-2026-2)

## Evidence

### Xiao et al. 2026

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `causal · r1`

LLM-substitution experiments reported for the LectureBank dataset (Figure 5), replacing Qwen2-7B with smaller and different-family models: 'LECDPR retains strong performance even when only a small LLM is available'.

> "Conversely, experiments with Qwen2-1.5B show that LECDPR retains strong performance even when only a small LLM is available, demonstrating the effectiveness of our two-stage prompting across varying model scales."

### Xiao et al. 2026 (2)

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `causal · r2`

Same LectureBank substitution experiments: once the Qwen2 family 'exceeds 7B parameters the marginal gain vanishes', which the authors attribute to the prompting strategy exhausting available semantic evidence at a medium scale.

> "We observe that once the Qwen2 family exceeds 7B parameters the marginal gain vanishes, indicating that the proposed prompting strategy already exhausts the available semantic evidence at a medium scale."

## Discussion


## Related Claims
- [LECDPR outperforms ten baselines on ACC, AUC and F1 across the UCD, LectureBank and MOOC prerequisite-prediction benchmarks](lecdpr-outperforms-baselines-three-datasets.md) — related
- [CDPK performance scales with model size, with a sharp Pareto-frontier drop-off below around 8B parameters](cdpk-scales-with-model-size-dropoff-below-8b.md) — related
- [Ablation on UCD shows every LECDPR module contributes, with graph embedding and fusion removal reducing the model to a pure text-matching classifier](lecdpr-ablation-module-contributions.md) — related
