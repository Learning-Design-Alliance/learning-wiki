---
type: claim
title: Fine-tuning raised combined rubric scores on all four specification components, largest for Postcondition (+258.0 points)
description: Fine-tuning raised combined rubric scores on all four specification components, largest for Postcondition (+258.0 points)
id: component-level-rubric-gains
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

# Fine-tuning raised combined rubric scores on all four specification components, largest for Postcondition (+258.0 points)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The largest absolute combined-score difference was Postcondition (+258.0), followed by Output (+238.5), Precondition (+229.0), and Input (+225.5). [→ Mzwri et al. 2026](#mzwri-et-al-2026)
`q2 i?` For the base model, semantic correctness was higher for Input and Output (80.2%, 83.7%) than for Precondition and Postcondition (66.7%, 51.0%); for the fine-tuned model it ranged from 71.5% (Postcondition) to 91.0% (Output). [→ Mzwri et al. 2026 (2)](#mzwri-et-al-2026-2)

## Evidence

### Mzwri et al. 2026

Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)

`q2 · i?` · `design · r2`

Component-level rubric performance across the 200 benchmark tasks (Table 6), comparing combined base and fine-tuned scores per specification component; differences are printed as quoted.

> "The largest absolute difference was observed for Postcondition (+258.0 points), followed by Output (+238.5 points), Precondition (+229.0 points), and Input (+225.5 points)."

### Mzwri et al. 2026 (2)

Mzwri, K., Turcsányi-Szabó, M., & Pluhár, Z. (2026). Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions. arXiv. [doi:10.48550/arXiv.2612.20965](https://doi.org/10.48550/arXiv.2612.20965)

`q2 · i?` · `design · r2`

Semantic-correctness component analysis from the 200-task benchmark. The quoted sentence names the base model's component ordering; percentages are as printed.

> "The base model achieved higher semantic-correctness scores for Input and Output (80.2% and 83.7%, respectively) than for Precondition and Postcondition (66.7% and 51.0%, respectively)."

## Discussion
Problems in the article itself, found on checking this page against it: The wiki cites this paper as 2024, but its reference list includes 2026 works and web pages retrieved in November 2026; 2024 is the data-collection year, so the citation year and entry anchor are wrong.

## Related Claims
- [A LoRA fine-tuned Gemma 2 2B model earned 83.4% of the maximum rubric score on a 200-task held-out benchmark versus 43.8% for the base model](lora-gemma2-spec-benchmark-gain.md) — possibly the same claim (merge candidate)
- [LoRA fine-tuning chiefly closed the formal-representation gap: 84.9% versus 17.3% for the base model, against a smaller semantic-correctness gain (82.0% vs. 70.4%)](formal-representation-gap-closed.md) — related
