---
type: claim
title: Ablation on UCD shows every LECDPR module contributes, with graph embedding and fusion removal reducing the model to a pure text-matching classifier
description: Ablation on UCD shows every LECDPR module contributes, with graph embedding and fusion removal reducing the model to a pure text-matching classifier
id: lecdpr-ablation-module-contributions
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
    rigour: 2
  - id: xiao-et-al-2026-2
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Ablation on UCD shows every LECDPR module contributes, with graph embedding and fusion removal reducing the model to a pure text-matching classifier

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Removing graph embedding and fusion (GE) drops performance, indicating that graph structure and semantic information are complementary. [→ Xiao et al. 2026](#xiao-et-al-2026)
`q2 i?` Removing mask alignment (MA) degrades the model to a simple late fusion baseline. [→ Xiao et al. 2026 (2)](#xiao-et-al-2026-2)

## Evidence

### Xiao et al. 2026

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `causal · r2`

Ablation study on UCD under unified data splits and hyperparameter settings (Table 3): with graph embedding and fusion removed, only the LLM semantic embedding remains and the article reports 'performance dropping, indicating that graph structure and semantic information are complementary'.

> "If only the LLM semantic embedding is retained, the model reduces to a pure text-matching classifier, with performance dropping, indicating that graph structure and semantic information are complementary."

### Xiao et al. 2026 (2)

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `design · r2`

Second ablation condition on UCD (Table 3): disabling the masked contrastive alignment between semantic and relational spaces 'degrades to a simple late fusion baseline', which the authors say confirms the role of forcing the graph encoder to reconstruct LLM-generated semantics.

> "When the contrastive alignment between semantic and relational spaces is disabled, the model degrades to a simple late fusion baseline."

## Discussion


## Related Claims
- [Ablations show textual initialization, GAT structural encoding, jumping knowledge, and the GPT-4 concept graph each contribute to SINKT's performance](sinkt-ablation-module-contributions.md) — related
- [Static Knowledge Grounding and Dynamic Personal Memory are complementary: removing both yields the largest quality degradation](skg-dpm-complementary-ablation-deeptutor.md) — related
- [On LectureBank, LECDPR's two-stage prompting retains strong performance with a 1.5B LLM, while marginal gains vanish once the Qwen2 family exceeds 7B parameters](two-stage-prompting-robust-across-llm-scales.md) — related
