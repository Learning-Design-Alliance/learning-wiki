---
type: claim
title: "The best textual encoder depends on text granularity: BERT for short concept texts, Vicuna when question descriptions are available"
description: "The best textual encoder depends on text granularity: BERT for short concept texts, Vicuna when question descriptions are available"
id: sinkt-encoder-choice-text-granularity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: fu-et-al-2024
    title: Fu et al. 2024
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: fu-et-al-2024-2
    title: Fu et al. 2024 (2)
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# The best textual encoder depends on text granularity: BERT for short concept texts, Vicuna when question descriptions are available

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 design `r2` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` On datasets containing only concept text, BERT as textual encoder yields better results than Vicuna. [→ Fu et al. 2024](#fu-et-al-2024)
`q3 i?` On the dataset with question descriptions, Vicuna demonstrates improved performance over BERT. [→ Fu et al. 2024 (2)](#fu-et-al-2024-2)

## Evidence

### Fu et al. 2024

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Overall performance comparison (Table 2, observation 2) across the three concept-text-only datasets. The article reports "using BERT [9] as the textual encoder yields better results" there, attributing this to concept texts of 1-3 words that BERT encodes well at word level.

> "When the datasets only contain textual information of concepts (ASSIST09, ASSIST12, Junyi), using BERT [9] as the textual encoder yields better results."

### Fu et al. 2024 (2)

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Overall performance comparison on the Programming dataset (Table 2), the only dataset containing question descriptions. The article reports Vicuna "demonstrates improved performance, since generative models have a better understanding of sentence-level text typical of question descriptions".

> "In contrast, when SINKT is provided with question texts (Prgogramming), Vicuna [39] demonstrates improved performance, since generative models have a better understanding of sentence-level text typical of question descriptions."

## Discussion


## Related Claims
- [Ablations show textual initialization, GAT structural encoding, jumping knowledge, and the GPT-4 concept graph each contribute to SINKT's performance](sinkt-ablation-module-contributions.md) — related
- [Including full question text yields the best NTKT performance; removing text degrades AUC (ID-only 77.06% vs full text 90.32%)](question-text-improves-kt-accuracy.md) — related
