---
type: claim
title: LLMKT outperforms existing knowledge tracing methods at predicting student turn correctness in the CoMTA and MathDial tutoring dialogue datasets, and generally outperforms DKT-Sem.
description: LLMKT outperforms existing knowledge tracing methods at predicting student turn correctness in the CoMTA and MathDial tutoring dialogue datasets, and generally outperforms DKT-Sem.
id: llmkt-outperforms-existing-kt-methods-on-tutoring-dialogues
status: review
generated:
  by: claude/unspecified
  at: 2026-09-24
evidence_strength: mixed
newest_evidence: 2024
source_checked: 2026-11-05
recheck_by: 2027
sources:
  - id: alexander-scarlatos-2024
    resource: "https://doi.org/10.48550/arxiv.2409.16490"
    title: "Alexander Scarlatos, Ryan S. Baker, and Andrew Lan. (2024). Exploring Knowledge Tracing in Tutor-Student Dialogues using LLMs. Published in LAK25: The 15th International Learning Analytics and Knowledge Conference. https://arxiv.org/abs/2409.16490 [doi:10.48550/arxiv.2409.16490](https://doi.org/10.48550/arxiv.2409.16490)"
    author: Alexander Scarlatos, Ryan S. Baker, and Andrew Lan
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: alexander-scarlatos-2024-2
    resource: "https://arxiv.org/abs/2409.16490"
    title: "Alexander Scarlatos, Ryan S. Baker, and Andrew Lan. (2024). Exploring Knowledge Tracing in Tutor-Student Dialogues using LLMs. Published in LAK25: The 15th International Learning Analytics and Knowledge Conference. https://arxiv.org/abs/2409.16490"
    author: Alexander Scarlatos, Ryan S. Baker, and Andrew Lan
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLMKT outperforms existing knowledge tracing methods at predicting student turn correctness in the CoMTA and MathDial tutoring dialogue datasets, and generally outperforms DKT-Sem.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2024 · checked against its sources 2026-11-05 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` LLMKT significantly outperforms all existing KT methods (BKT, DKT, DKVMN, AKT, SAINT, simpleKT) and generally outperforms DKT-Sem on both datasets. [→ Alexander Scarlatos 2024](#alexander-scarlatos-2024)
`q2 i?` On the larger MathDial dataset, LLMKT still maintains a large advantage over all other KT methods. [→ Alexander Scarlatos 2024 (2)](#alexander-scarlatos-2024-2)

## Evidence

### Alexander Scarlatos 2024

Alexander Scarlatos, Ryan S. Baker, and Andrew Lan. (2024). Exploring Knowledge Tracing in Tutor-Student Dialogues using LLMs. Published in LAK25: The 15th International Learning Analytics and Knowledge Conference. https://arxiv.org/abs/2409.16490 [doi:10.48550/arxiv.2409.16490](https://doi.org/10.48550/arxiv.2409.16490)

`q2 · i?` · `design · r2`

Benchmark comparison of KT methods on two math tutoring dialogue datasets, scored by accuracy, AUC and F1 (Table 2). The authors report that "LLMKT significantly outperforms all existing KT methods and generally outperforms DKT-Sem on both datasets"; no effect size is printed.

> "We see that LLMKT significantly outperforms all existing KT methods and generally outperforms DKT-Sem on both datasets, confirming its effectiveness in the dialogue setting."

### Alexander Scarlatos 2024 (2)

Alexander Scarlatos, Ryan S. Baker, and Andrew Lan. (2024). Exploring Knowledge Tracing in Tutor-Student Dialogues using LLMs. Published in LAK25: The 15th International Learning Analytics and Knowledge Conference. https://arxiv.org/abs/2409.16490

`q2 · i?` · `design · r2`

MathDial results from the same benchmark comparison, where existing methods improve with more data: "LLMKT still maintains a large advantage over all other KT methods". No test statistic or effect size is printed in this sentence.

> "However, LLMKT still maintains a large advantage over all other KT methods."

## Studies bearing on this claim

<!-- synthesis:start -->
*Can an LLM-based knowledge tracing model estimate what a student knows from a tutoring dialogue more accurately than standard knowledge tracing, and how accurate is it in absolute terms?* This table gathers the studies behind this claim and the 10 narrower claims that bear on it: **4 distinct studies** (3 design, 1 theoretical), `q1`–`q2`, 0 of 4 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Alexander Scarlatos 2024](https://doi.org/10.48550/arxiv.2409.16490) | q1 / q2 · design · r2 | i? | this claim; [DKT-Sem, a DKT variant using semantic text embeddings, performs better than existing KT me](dkt-sem-outperforms-existing-kt-methods-most-with-little-training-data.md) (qualifies); [Existing KT methods fail to beat a majority-class baseline on the small CoMTA dialogue dat](existing-kt-methods-fail-on-small-comta-but-improve-with-more-data-on-mathdial.md) (supports); [Knowledge tracing performance on tutoring dialogues is relatively low, with a maximum of a](dialogue-kt-performance-is-relatively-low-compared-to-standard-kt.md) (qualifies); [LLMKT's predicted knowledge change curves on CoMTA are mixed across the 15 most frequent K](llmkt-knowledge-change-curves-show-mixed-trends-resembling-power-law-of-practice.md) (qualifies) |
| [Shuyan Huang 2026](https://doi.org/10.48550/arxiv.2605.01097) | q2 · design · r2 | i? | [An IRT-based difficulty-aware conversational KT framework improves AUC over the LLMKT base](irt-difficulty-aware-kt-beats-llmkt-auc.md) (counts against); [Among deep learning KT models, simpler DKT performs comparably to complex architectures un](dkt-comparable-to-complex-kt-architectures.md) (qualifies) |
| [Eamon Worden 2026](https://doi.org/10.48550/arxiv.2602.00070) | q2 · design · r2 | i? | [Frontier LLMs barely exceed a trivial baseline on knowledge tracing, with the best model s](llms-barely-exceed-trivial-baseline-kt.md) (qualifies); [LLMs show a systematic optimism bias in knowledge tracing, predicting far more accurately ](llm-optimism-bias-knowledge-tracing.md) (qualifies); [Longer student histories do not improve LLM knowledge tracing: FKT AUC-ROC stays near 0.5-](context-length-no-effect-fkt.md) (qualifies) |
| [Khosravi 2026](https://doi.org/10.48550/arxiv.2605.04816) | q2 · theoretical · r3 | i? | [Hybrid approaches combining LLMs with traditional knowledge-tracing algorithms outperform ](hybrid-llm-knowledge-tracing-outperforms-either-alone.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Dkt Sem Outperforms Existing Kt Methods Most With Little Training Data](dkt-sem-outperforms-existing-kt-methods-most-with-little-training-data.md)
- [Dialogue Kt Performance Is Relatively Low Compared To Standard Kt](dialogue-kt-performance-is-relatively-low-compared-to-standard-kt.md)
- [Existing KT methods fail to beat a majority-class baseline on the small CoMTA dialogue dataset but perform significantly better on the larger MathDial dataset.](existing-kt-methods-fail-on-small-comta-but-improve-with-more-data-on-mathdial.md) — related
- [In a qualitative case study, LLMKT adjusts KC mastery estimates using the dialogue's textual content, such as the difficulty of the tutor's question, rather than only prior correctness labels.](llmkt-uses-dialogue-text-to-adjust-kc-mastery-estimates.md) — related
- [LLMKT's predicted knowledge change curves on CoMTA are mixed across the 15 most frequent KCs, though overall they mostly resemble the power law of practice when dialogues have sufficient turns.](llmkt-knowledge-change-curves-show-mixed-trends-resembling-power-law-of-practice.md) — related
- [Standardized benchmarks are often too generic to reflect the needs of innovative educational applications](standardized-benchmarks-too-generic-for-education.md) — related
- Representing exercises by KC name descriptions outperformed ID-based representation when aligning an LLM to knowledge tracing — related
- [Among deep learning KT models, simpler DKT performs comparably to complex architectures under limited dialogue data](dkt-comparable-to-complex-kt-architectures.md) — related
- [An IRT-based difficulty-aware conversational KT framework improves AUC over the LLMKT baseline on both QATD2k and MathDial](irt-difficulty-aware-kt-beats-llmkt-auc.md) — related
- Deep Knowledge Tracing substantially outperforms Bayesian Knowledge Tracing on knowledge tracing benchmarks — related
- [LLMs show a systematic optimism bias in knowledge tracing, predicting far more accurately for students who answer correctly than for those who answer incorrectly](llm-optimism-bias-knowledge-tracing.md) — related
- [Hybrid approaches combining LLMs with traditional knowledge-tracing algorithms outperform either method alone for learner modelling](hybrid-llm-knowledge-tracing-outperforms-either-alone.md) — related
- [Frontier LLMs barely exceed a trivial baseline on knowledge tracing, with the best model surpassing always-predict-correct by only about five percentage points](llms-barely-exceed-trivial-baseline-kt.md) — related
- [DPO training significantly increases the likelihood of correct next-turn student responses predicted by LLMKT, outperforming prompting, SFT, distillation, GPT-4o and human tutor utterances on the MathDial test set](dpo-tutor-training-raises-predicted-student-correctness.md) — related
- [Rule-based simulated cognitive structures alone nearly match or slightly surpass classical KT and CD baselines](rule-based-simulation-matches-classical-baselines.md) — related
- [ParLD (GPT-4.1) outperforms traditional knowledge-tracing baselines on final-turn performance prediction on MathDial and CoMTA](parld-outperforms-kt-baselines-performance-prediction.md) — related
- [In the full-data setting, no validation-selected semantic configuration exceeds baseline DKT test AUC on any evaluated dataset](semantic-initialization-no-fulldata-auc-gain.md) — related
- [SPARFA-Trace outperforms knowledge tracing in predicting responses for new learners in an OpenStax Tutor computer engineering course](sparfa-trace-beats-kt-new-learners.md) — related
