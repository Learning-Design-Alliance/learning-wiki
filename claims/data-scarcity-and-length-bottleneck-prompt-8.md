---
type: claim
title: "On the essay prompt with the least training data and longest essays, the best prompted model outperformed fine-tuned and GRPO-trained models at matching target proficiency"
description: "On the essay prompt with the least training data and longest essays, the best prompted model outperformed fine-tuned and GRPO-trained models at matching target proficiency"
id: data-scarcity-and-length-bottleneck-prompt-8
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: weak
newest_evidence: 2026
source_checked: 2026-10-20
recheck_by: 2029
sources:
  - id: heejin-do-2026
    resource: "https://doi.org/10.48550/arxiv.2609.03215"
    title: "Heejin Do, Jakub Kontak, Mrinmaya Sachan. (2026). SWIM: Student Writing Simulation via Proficiency-Conditioned Generation. arXiv preprint arXiv:2609.03215. https://arxiv.org/abs/2609.03215 [doi:10.48550/arxiv.2609.03215](https://doi.org/10.48550/arxiv.2609.03215)"
    author: Heejin Do, Jakub Kontak, Mrinmaya Sachan
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# On the essay prompt with the least training data and longest essays, the best prompted model outperformed fine-tuned and GRPO-trained models at matching target proficiency

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On Prompt 8, which has only 723 training essays and requires substantially longer responses (average length ≈650), Claude Sonnet with score-level rubric prompting reached a QWK of 0.634, against at most 0.261 for SFT and 0.372 for GRPO; the authors suggest data scarcity and length as one possible explanation. [→ Heejin Do 2026](#heejin-do-2026)

## Evidence

### Heejin Do 2026

Heejin Do, Jakub Kontak, Mrinmaya Sachan. (2026). SWIM: Student Writing Simulation via Proficiency-Conditioned Generation. arXiv preprint arXiv:2609.03215. https://arxiv.org/abs/2609.03215 [doi:10.48550/arxiv.2609.03215](https://doi.org/10.48550/arxiv.2609.03215)

`q2 · i?` · `causal · r2`

Discussion-section analysis of the clearest failure case, Prompt 8 in Table 5. Three of the four Claude Sonnet prompting configurations (QWK 0.474 to 0.634) outperform both SFT (0.177 and 0.261) and GRPO (0.333 and 0.372); zero-shot Claude contrastive prompting (0.157) and all GPT-5.4 configurations (0.061 to 0.177) do not outperform GRPO. The paper reports Prompt 8 "contains only 723 training essays (less than half the size of most other prompts)" with average length ≈650.

> "Prompt 8 contains only 723 training essays (less than half the size of most other prompts) while requiring substantially longer responses (average length ≈650 )."

## Discussion


## Related Claims
- [Zero-shot prompting collapses proficiency variation toward an idealized high-scoring student population, while SFT and GRPO match the human score and length distributions](prompting-collapses-proficiency-variation-toward-idealized-students.md) — related
- [GRPO with the Proficiency Alignment Reward improves alignment over SFT across every writing trait and essay prompt](grpo-par-improves-alignment-across-all-traits.md) — reports the opposite
- [Supervised fine-tuning on real score–essay pairs substantially outperforms prompting for proficiency-conditioned writing simulation](sft-improves-proficiency-alignment-over-prompting.md) — reports the opposite
- [SFT and GRPO alignment gains reflect learned proficiency-conditioned generation rather than memorization or output collapse](no-memorization-or-generation-collapse-in-trained-simulators.md) — related
- [GRPO-with-PAR gains over SFT transfer to independent evaluators never used during policy optimization](par-gains-transfer-to-independent-evaluators.md) — reports the opposite
- [Models reproduce high-proficiency writing more faithfully than authentic low-proficiency linguistic form, with distinct failure modes by method](low-proficiency-linguistic-form-bottleneck.md) — related
- [Rubric-grounded prompting alone provides limited proficiency control, aligning far better on content-oriented traits than on form-oriented traits](prompting-limited-uneven-proficiency-control-writing-simulation.md) — related
