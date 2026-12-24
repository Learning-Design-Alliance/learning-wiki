---
type: claim
title: Fine-tuned PLMs measure high-inference teaching practices better when the variable requires less pedagogical expertise, matching human-rater agreement on lexical variables but degrading on inference-heavy ones
description: Fine-tuned PLMs measure high-inference teaching practices better when the variable requires less pedagogical expertise, matching human-rater agreement on lexical variables but degrading on inference-heavy ones
id: plm-performance-depends-on-pedagogical-expertise-required
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: paiheng-xu-2024
    resource: "https://aclanthology.org/volumes/2024.naacl-long/"
    title: "Paiheng Xu, Jing Liu, Nathan Jones, Julie Cohen, and Wei Ai. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers). https://aclanthology.org/volumes/2024.naacl-long/"
    author: Paiheng Xu, Jing Liu, Nathan Jones, Julie Cohen, and Wei Ai
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: paiheng-xu-2024-2
    resource: "https://aclanthology.org/volumes/2024.naacl-long/"
    title: "Paiheng Xu, Jing Liu, Nathan Jones, Julie Cohen, and Wei Ai. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers). https://aclanthology.org/volumes/2024.naacl-long/"
    author: Paiheng Xu, Jing Liu, Nathan Jones, Julie Cohen, and Wei Ai
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Fine-tuned PLMs measure high-inference teaching practices better when the variable requires less pedagogical expertise, matching human-rater agreement on lexical variables but degrading on inference-heavy ones

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the SimSE dataset, PLMs achieve Spearman correlations over 0.8 for low-expertise components (Objective, Ending) but notably worse performance for high-expertise components (Unpacking, Self-Instruction, Self-Regulation), though still comparable to human-rater agreement levels. [→ Paiheng Xu 2024](#paiheng-xu-2024)
`q2 i?` In the NCTE dataset, PLMs perform better on MLANG (assessable by lexical usage, Spearman 0.42) than on REMED and LANGIMP, which require further mathematical inference (Spearman 0.28 and 0.20). [→ Paiheng Xu 2024 (2)](#paiheng-xu-2024-2)

## Evidence

### Paiheng Xu 2024

Paiheng Xu, Jing Liu, Nathan Jones, Julie Cohen, and Wei Ai. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers). https://aclanthology.org/volumes/2024.naacl-long/

`q2 · i?` · `design · r2`

Test-set results from fine-tuned PLMs on 1,135 SimSE simulation sessions rated on five metacognitive modeling components. Objective and Ending reached Spearman correlations over 0.8 (three-way) and F1 over 0.9 (binary); the three high-expertise components performed notably worse, though "still obtaining comparable correlation levels as achieved by human raters."

> "In Table 3, Objective and Ending have significant Spearman correlations over 0.8 in the three-way setting and F1 scores over 0.9 in the binary setting. However, components that require higher levels of pedagogical expertise, i.e., Unpacking, Self-Instruction, and Self-Regulation, have notably worse performance"

### Paiheng Xu 2024 (2)

Paiheng Xu, Jing Liu, Nathan Jones, Julie Cohen, and Wei Ai. (2024). The Promises and Pitfalls of Using Language Models to Measure Instruction Quality in Education. Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers). https://aclanthology.org/volumes/2024.naacl-long/

`q2 · i?` · `design · r2`

Test-set results on 9,886 NCTE classroom segments rated on MQI variables, using teacher text only. MLANG reached Spearman 0.42±0.02 (three-way), while REMED and LANGIMP reached 0.28±0.01 and 0.20±0.04, consistent with the pattern that lexical variables are easier for models.

> "Similarly, in Table 4, LLMs work better for MLANG which can be assessed by lexical usage, while perform worse on REMED and LANGIMP, which require further inferences of mathematical knowledge."

## Discussion


## Related Claims
- [AI is currently not best practice for competency-based micro-credential assessment; human assessors remain indispensable](ai-not-best-practice-competency-based-assessment.md) — related
- [Attachment to LLMs exhibits cruel optimism: desired efficiency collides with the vigilance and expertise students do not yet possess](cruel-optimism-of-llms-in-education.md) — related
- [Raters scored significantly higher than AI on Emotional Support and significantly lower than AI on Instructional Support, with no difference for Classroom Organization](raters-ai-mean-differences-class-domains.md) — related
- [AI-teacher diagnostic agreement was higher in the Diagnostic Review class and varied by issue type, with local language issues best diagnosed](ai-teacher-agreement-issue-type-variation.md) — related
- [Anchored judge prompts restore score discrimination and raise the reward's agreement with independent human ratings (Spearman ρ 0.672→0.741)](judge-anchoring-raises-human-agreement.md) — related
- [Sentence embedding models reach only moderate agreement and need human supervision for open-ended grading](embedding-models-moderate-agreement-need-supervision.md) — related
- [Fine-tuned PLMs outperform prompted LLMs in rubric-based teaching quality scoring accuracy, while LLMs better preserve score variability](plms-outperform-llms-qof-scoring-accuracy.md) — related
- [Finer rater discriminations make reliability harder to obtain than sharply differentiated binary states](discrimination-fineness-affects-reliability.md) — related
- [Llama2-7B fine-tuned with QLoRA scored simulated teaching sessions less accurately than the best smaller fine-tuned language models on all five metacognitive modeling components](llama2-qlora-unsatisfactory-for-teaching-quality-tasks.md) — related
- [Language models scored recorded maths lessons about as closely to human ratings from teachers' talk alone as from teacher and student talk together, though agreement was modest on most measures](teacher-utterances-alone-sufficient-for-classroom-measures.md) — related
- [Filtering teaching transcripts to relevant sentences before scoring raised language-model accuracy for self-regulation modeling but not for the other four components of metacognitive modeling](two-stage-relevance-strategy-helps-multi-sentence-variables.md) — reports the opposite
