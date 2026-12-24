---
type: claim
title: "Filtering teaching transcripts to relevant sentences before scoring raised language-model accuracy for self-regulation modeling but not for the other four components of metacognitive modeling"
description: "Filtering teaching transcripts to relevant sentences before scoring raised language-model accuracy for self-regulation modeling but not for the other four components of metacognitive modeling"
id: two-stage-relevance-strategy-helps-multi-sentence-variables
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

# Filtering teaching transcripts to relevant sentences before scoring raised language-model accuracy for self-regulation modeling but not for the other four components of metacognitive modeling

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Picking out relevant sentences first raised the best development-set F1 for Self-Regulation from 53% to 69%. The best F1 was no higher for Self-Instruction (60% against 63%), Unpacking (65% against 67%) or Objective (72% against 74%), and was lower for Ending (61% against 76%). [→ Paiheng Xu 2024](#paiheng-xu-2024)

## Evidence

### Paiheng Xu 2024

Xu, P., Liu, J., Jones, N., Cohen, J., & Ai, W. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages 4375–4389. https://aclanthology.org/2024.naacl-long.246/

`q2 · i?` · `design · r2`

Fine-tuned models scored five-minute simulated sessions by pre-service teachers against expert ratings, with the sentence filter trained on the 199 transcripts that had sentence-level relevance annotations. The figures compare the best model with and without the filter in the paper's Table 7, for three-level ratings on the development set; differences of two or three points are within the spread across repeated runs. The authors' text says the strategy also helps Self-Instruction, but the best score in their table does not show it. The authors suspect components with multiple relevant sentences per session are less prone to relevance-classifier error, since missing one or two sentences empties the input for Objective and Ending, which have only a few relevant sentences.

> "we find that the two-stage strategy helps Self-Instruction and Self-Regulation in the three-way setting, despite their moderate F1 scores on the relevant (positive) class in the first stage."

## Discussion


## Related Claims
- [Fine-tuned PLMs measure high-inference teaching practices better when the variable requires less pedagogical expertise, matching human-rater agreement on lexical variables but degrading on inference-heavy ones](plm-performance-depends-on-pedagogical-expertise-required.md) — related
- [Language models scored recorded maths lessons about as closely to human ratings from teachers' talk alone as from teacher and student talk together, though agreement was modest on most measures](teacher-utterances-alone-sufficient-for-classroom-measures.md) — related
- [ChatGPT zero-shot relevance extraction for instruction-quality assessment retrieves mostly irrelevant utterances and overestimates instruction quality](chatgpt-zero-shot-relevance-extraction-unreliable.md) — related
- [Llama2-7B fine-tuned with QLoRA scored simulated teaching sessions less accurately than the best smaller fine-tuned language models on all five metacognitive modeling components](llama2-qlora-unsatisfactory-for-teaching-quality-tasks.md) — related
