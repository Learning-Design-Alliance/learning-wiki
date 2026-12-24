---
type: claim
title: "Llama2-7B fine-tuned with QLoRA scored simulated teaching sessions less accurately than the best smaller fine-tuned language models on all five metacognitive modeling components"
description: "Llama2-7B fine-tuned with QLoRA scored simulated teaching sessions less accurately than the best smaller fine-tuned language models on all five metacognitive modeling components"
id: llama2-qlora-unsatisfactory-for-teaching-quality-tasks
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: weak
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: paiheng-xu-2024
    resource: "https://aclanthology.org/2024.naacl-long.246/"
    title: "Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 4375–4389. https://aclanthology.org/2024.naacl-long.246/"
    author: "Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Llama2-7B fine-tuned with QLoRA scored simulated teaching sessions less accurately than the best smaller fine-tuned language models on all five metacognitive modeling components

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On five metacognitive modeling components rated low, mid or high, Llama2-7B fine-tuned with QLoRA reached development-set F1 of 31% to 44%, against 53% to 76% for the best smaller model trained on the same whole transcripts. [→ Paiheng Xu 2024](#paiheng-xu-2024)

## Evidence

### Paiheng Xu 2024

Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 4375–4389. https://aclanthology.org/2024.naacl-long.246/

`q2 · i?` · `design · r2`

Model-choice comparison across BERT, DistilBERT, XLNet, RoBERTa, and Llama2-7B fine-tuned with QLoRA in instruction-following style, on 1,135 five-minute simulated sessions by pre-service teachers, split at random into training, development and test sets and scored against expert ratings. The Llama2 figures are for the development set only. In the two-level version (low against mid or high) Llama2 reached F1 of 48% to 69%, against 77% to 94% for the best smaller model on whole transcripts. The authors report Llama2 only marginally improves the majority baseline in most cases (Tables 7 and 11), and that p-tuning and classification-head variants gave similar results.

> "Notably, fine-tuning Llama2 with parameter-efficient methods results in unsatisfactory results in these subject-matter tasks."

## Discussion


## Related Claims
- [Fine-tuned PLMs measure high-inference teaching practices better when the variable requires less pedagogical expertise, matching human-rater agreement on lexical variables but degrading on inference-heavy ones](plm-performance-depends-on-pedagogical-expertise-required.md) — related
- [Existing KT methods fail to beat a majority-class baseline on the small CoMTA dialogue dataset but perform significantly better on the larger MathDial dataset.](existing-kt-methods-fail-on-small-comta-but-improve-with-more-data-on-mathdial.md) — related
- [IKS-Instruct fine-tuning is necessary for IKS pedagogical capability: a compact 7B fine-tune reaches a median judge score of 6.39, within 0.15 of a general-purpose reference, while the base model scores near zero on IKS-specific dimensions](iks-instruct-finetuning-necessary-for-iks-pedagogical-capability.md) — related
- [LoRA fine-tuning on control systems course data increases lexical and semantic similarity between model responses and course reference answers at both 3B and 7B model sizes](lora-improves-reference-answer-similarity-control-systems.md) — related
- [Filtering teaching transcripts to relevant sentences before scoring raised language-model accuracy for self-regulation modeling but not for the other four components of metacognitive modeling](two-stage-relevance-strategy-helps-multi-sentence-variables.md) — related
