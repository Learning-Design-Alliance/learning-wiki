---
type: claim
title: "A fine-tuned, RAG-enhanced IPE Q&A system answered 89.4% of test questions correctly, ahead of the unaugmented base LLM and a keyword-matching FAQ baseline"
description: "A fine-tuned, RAG-enhanced IPE Q&A system answered 89.4% of test questions correctly, ahead of the unaugmented base LLM and a keyword-matching FAQ baseline"
id: rag-ipe-qa-outperforms-base-and-faq
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiaohua-xu-2026
    resource: "https://doi.org/10.1038/s41598-026-66721-9"
    title: "Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9"
    author: Xiaohua Xu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: xiaohua-xu-2026-2
    resource: "https://doi.org/10.1038/s41598-026-66721-9"
    title: "Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9"
    author: Xiaohua Xu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# A fine-tuned, RAG-enhanced IPE Q&A system answered 89.4% of test questions correctly, ahead of the unaugmented base LLM and a keyword-matching FAQ baseline

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The RAG-enhanced system achieved 89.4% overall answer accuracy versus 71.2% for the unaugmented base model and 62.8% for the keyword FAQ system; retrieval without fine-tuning reached 82.6%. [→ Xiaohua Xu 2026](#xiaohua-xu-2026)
`q2 i?` The accuracy gap was widest on employment policy questions, where the RAG system reached 93.6% versus 64.8% for the base model, which the authors attribute to hallucination without grounding documents. [→ Xiaohua Xu 2026 (2)](#xiaohua-xu-2026-2)

## Evidence

### Xiaohua Xu 2026

Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9

`q2 · i?` · `causal · r2`

Benchmarks of the RAG-enhanced, LoRA-fine-tuned system (System A), the same ChatGLM3-6B base model without retrieval (System B), and a keyword-matching FAQ engine (System C) on a 500-question test set labeled correct, partially correct, or incorrect by three IPE instructors with majority vote; "System A achieved an overall accuracy of 89.4%".

> "As Fig. 7 shows, System A achieved an overall accuracy of 89.4%, outperforming System B (71.2%) and System C (62.8%) by wide margins."

### Xiaohua Xu 2026 (2)

Xiaohua Xu. (2026). RAG-enhanced large language model for ideological and political education: an intelligent Q&A system and its impact on college students' employment cognition. Scientific Reports. https://doi.org/10.1038/s41598-026-66721-9

`q2 · i?` · `causal · r2`

Category-level accuracy on the same 500-item benchmark, from the system performance and comparative analysis section; "The gap was most pronounced on employment policy questions", which the authors read as evidence that ungrounded models hallucinate on policy content.

> "The gap was most pronounced on employment policy questions, where System A reached 93.6% accuracy while System B dropped to 64.8%—a pattern that aligns with our earlier observation that policy-related content is especially prone to hallucination"

## Discussion


## Related Claims
- [The RAG-enhanced system got the highest user ratings on helpfulness, fluency and ideological appropriateness, and fewer of its answers contained unsupported assertions than the unaugmented model's](rag-system-satisfaction-and-faithfulness.md) — related
- [Retrieval-augmented generation grounding achieves near-perfect correctness compared to untuned LLM baseline](rag-grounding-near-perfect-correctness.md) — related
- [After eight weeks with a RAG Q&A system, students rated their own employment cognition higher than a lecture-only group on all four dimensions, most on employment policy and least on vocational values](rag-qa-raises-employment-cognition-dimensions.md) — related
