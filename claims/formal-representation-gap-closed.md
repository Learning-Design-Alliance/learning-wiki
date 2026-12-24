---
type: claim
title: "LoRA fine-tuning chiefly closed the formal-representation gap: 84.9% versus 17.3% for the base model, against a smaller semantic-correctness gain (82.0% vs. 70.4%)"
description: "LoRA fine-tuning chiefly closed the formal-representation gap: 84.9% versus 17.3% for the base model, against a smaller semantic-correctness gain (82.0% vs."
id: formal-representation-gap-closed
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: mzwri-et-al-2026
    resource: "https://doi.org/10.48550/arXiv.2612.20965"
    title: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)"
    author: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: mzwri-et-al-2026-2
    resource: "https://doi.org/10.48550/arXiv.2612.20965"
    title: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)"
    author: "Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LoRA fine-tuning chiefly closed the formal-representation gap: 84.9% versus 17.3% for the base model, against a smaller semantic-correctness gain (82.0% vs. 70.4%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Aggregate formal-representation scores were 84.9% (fine-tuned) versus 17.3% (base), a gain of +811.5 points, while semantic correctness rose from 70.4% to 82.0% (+139.5 points). [→ Mzwri et al. 2026](#mzwri-et-al-2026)
`q2 i?` For the base model, identifying relevant task elements did not consistently translate into course-defined notation: formal scores ranged from 10.5% (Postcondition) to 25.7% (Input) despite higher semantic scores. [→ Mzwri et al. 2026 (2)](#mzwri-et-al-2026-2)

## Evidence

### Mzwri et al. 2026

Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)

`q2 · i?` · `design · r2`

Aggregate results by rubric dimension from the 200-task benchmark (Table 5). The quoted sentence reports both dimensions with their printed point differences and percentages.

> "The fine-tuned model also obtained higher aggregate scores for semantic correctness (+139.5 points; 82.0% vs. 70.4%) and formal representation (+811.5 points; 84.9% vs. 17.3%)."

### Mzwri et al. 2026 (2)

Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)

`q2 · i?` · `design · r2`

Component-level analysis of the 200-task benchmark (Section 5.1.2). The quote reports the base model's formal-representation range across the four components; the authors interpret it as a notation gap rather than a comprehension gap.

> "The base model achieved partial formal-representation credit for all components (ranging from 10.5% for Postcondition to 25.7% for Input)."

## Discussion
Problems in the article itself, found on checking this page against it: The wiki cites this paper as 2024, but its reference list includes 2026 works and web pages retrieved in November 2026; 2024 is the data-collection year, so the citation year and entry anchor are wrong.

## Related Claims
- [Fine-tuning raised combined rubric scores on all four specification components, largest for Postcondition (+258.0 points)](component-level-rubric-gains.md) — related
- [A LoRA fine-tuned Gemma 2 2B model earned 83.4% of the maximum rubric score on a 200-task held-out benchmark versus 43.8% for the base model](lora-gemma2-spec-benchmark-gain.md) — related
- [LoRA fine-tuning improves generated misconception style and raises cosine similarity with expert labels, letting small open-source models rival larger closed-source ones](lora-finetuning-improves-misconception-generation-style.md) — related
- [LoRA adaptation significantly increases closed-book accuracy on the PhysicsMate test set at all three Qwen3 scales](lora-adaptation-raises-bengali-physics-qa-accuracy-all-scales.md) — related
- [Base-model size effects persist after LoRA adaptation: the 7B model gained more on ROUGE-2 and ROUGE-L, yet 3B-r16 outperformed 7B-r4 on ROUGE-L and BERTScore-F1](model-size-and-lora-rank-joint-effects.md) — related
