---
type: claim
title: Integrating the cross-course concept graph and semantic-enhanced knowledge transfer module improves baseline KT models
description: Integrating the cross-course concept graph and semantic-enhanced knowledge transfer module improves baseline KT models
id: semantic-enhanced-transfer-improves-baselines
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: han-et-al-2025
    resource: "https://arxiv.org/abs/2505.13489"
    title: "Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489"
    author: Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: han-et-al-2025-2
    resource: "https://arxiv.org/abs/2505.13489"
    title: "Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489"
    author: Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Integrating the cross-course concept graph and semantic-enhanced knowledge transfer module improves baseline KT models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`–`q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Replacing baselines' original question representations with representations from the semantic-enhanced knowledge transfer module improves AUC by an average of 0.96%. [→ Han et al. 2025](#han-et-al-2025)
`q1 i?` Attention visualization indicates TransKT links a learner's current interaction to same-course and cross-course interactions based on semantic similarity of concept names. [→ Han et al. 2025 (2)](#han-et-al-2025-2)

## Evidence

### Han et al. 2025

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

Variant experiment (Table 3) in which baselines' original question representations are replaced with representations extracted by the proposed semantic-enhanced knowledge transfer module. The enhanced variants "perform better on the CCKT dataset than their original versions", with "average improvements of 0.96% in AUC."

> "As shown in Table 3, the results indicate that these baselines perform better on the CCKT dataset than their original versions. Specifically, they achieve average improvements of 0.96% in AUC."

### Han et al. 2025 (2)

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q1 · i?` · `design · r2`

Qualitative visualization (Figure 3) of interaction-level attention weights for a single learner at one timestep. Unlike AKT, TransKT "extends its focus to interactions y1 and y4" within the same course and to cross-course interactions, which the article links to semantic similarity of concept names.

> "In contrast, TransKT not only emphasizes interactions y2 and y3 but also extends its focus to interactions y1 and y4 (“time complex- ity”) within the same course, as well as cross-course interac- tions x1 and x2 (“pointer”)."

## Discussion


## Related Claims
- [CSG-KT significantly outperforms classical, graph-based and SOTA knowledge tracing baselines across four real-world datasets](csg-kt-outperforms-kt-baselines.md) — related
- [Modeling knowledge transfer within and across domains alleviates the cold-start problem on unseen concepts](knowledge-transfer-alleviates-cold-start-kt.md) — related
- [TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets](transkt-outperforms-kt-baselines-cross-course.md) — related
- [Ablations show every TransKT component contributes, with the cross-course concept graph the most critical](transkt-ablation-component-contributions.md) — related
- [As a content-based approach, TransKT incorporates new questions or concepts without additional training](transkt-content-based-no-retraining.md) — related
