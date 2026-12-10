---
type: claim
title: "PSI-KT's inferred prerequisite graphs best align with annotated ground truth, and their edge probabilities positively and significantly predict causal support"
description: "PSI-KT's inferred prerequisite graphs best align with annotated ground truth, and their edge probabilities positively and significantly predict causal support"
id: psi-kt-prerequisite-graph-interpretability
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: zhou-et-al-2024
    resource: "https://arxiv.org/abs/2403.13179"
    title: "Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179"
    author: "Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero"
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: zhou-et-al-2024-2
    resource: "https://arxiv.org/abs/2403.13179"
    title: "Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179"
    author: "Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero"
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# PSI-KT's inferred prerequisite graphs best align with annotated ground truth, and their edge probabilities positively and significantly predict causal support

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the Junyi15 dataset, PSI-KT's inferred prerequisite graph shows superior alignment with expert-annotated and crowd-sourced ground-truth graphs across mean reciprocal rank, negative log-likelihood and Jaccard similarity criteria. [→ Zhou et al. 2024](#zhou-et-al-2024)
`q2 i?` Inferred edge probabilities, regressed against Bayesian causal support computed from consecutive interactions, yield larger coefficients than baselines, indicating superior operational interpretability of the graphs. [→ Zhou et al. 2024 (2)](#zhou-et-al-2024-2)

## Evidence

### Zhou et al. 2024

Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179

`q2 · i?` · `design · r2`

Graph-evaluation on Junyi15, which provides expert-identified prerequisites and crowd-sourced ratings, using mean reciprocal rank, negative log-likelihood and Jaccard similarity against annotated graphs. "The results in Table 5 (left columns) consistently highlight PSI-KT's superior performance across all criteria".

> "The results in Table 5 (left columns) consistently highlight PSI-KT's superior performance across all criteria (see Appendix A.7.1 for details)."

### Zhou et al. 2024 (2)

Hanqi Zhou, Robert Bamler, Charley M. Wu, & Álvaro Tejero-Cantero. (2024). Predictive, Scalable and Interpretable Knowledge Tracing on Structured Domains. Published as a conference paper at ICLR 2024. https://arxiv.org/abs/2403.13179

`q2 · i?` · `design · r2`

Bayesian causal induction over consecutive interactions (candidate cause KC i, effect KC k, with a constant background cause), regressing causal support on inferred edge probabilities (Fig. 5c, Table 5 right). "The larger coefficients indicate that our inferred graphs possess superior operational interpretability".

> "We then use regression to predict supporti→k as a function of edge probabilities aij inferred from different models. The results are visualized in Figure 5c and summarized in Table 5 (right). The larger coefficients indicate that our inferred graphs possess superior operational interpretability (Sec. 4.3)."

## Discussion


## Related Claims
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](zero-shot-llm-link-prediction-beats-supervised.md) — related
- [GPT4's zero-shot concept graph recovery exceeds the best traditional supervised baseline, Node2vec, without relying on expert annotations.](gpt4-zeroshot-concept-graph-recovery-exceeds-supervised-baselines.md) — related
- [PSI-KT's inferred cognitive traits forecast interpretable behavioral outcomes, personalizing the rate of forgetting and predicting initial performance on novel KCs](psi-kt-traits-forecast-behavioral-outcomes.md) — related
