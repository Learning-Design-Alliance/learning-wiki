---
type: claim
title: An automated LLM assessor rates 3E clinical communication skills with agreement comparable to individual human raters
description: An automated LLM assessor rates 3E clinical communication skills with agreement comparable to individual human raters
id: llm-assessor-agrees-with-human-raters-3e
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-05
recheck_by: 2029
sources:
  - id: masum-hasan-2026
    resource: "https://doi.org/10.48550/arxiv.2609.22517"
    title: "Masum Hasan, Ron Epstein, Thomas Carroll, Ehsan Hoque. (2026). Scalable AI-based clinical communication training and automated assessment. https://arxiv.org/abs/2609.22517 [doi:10.48550/arxiv.2609.22517](https://doi.org/10.48550/arxiv.2609.22517)"
    author: Masum Hasan, Ron Epstein, Thomas Carroll, Ehsan Hoque
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# An automated LLM assessor rates 3E clinical communication skills with agreement comparable to individual human raters

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The selected LLM judge achieved a Pearson correlation of 0.759 and an ICC(A,1) of 0.746 with the consensus of human raters, ranking within the upper range of the six human rating sources. [→ Masum Hasan 2026](#masum-hasan-2026)

## Evidence

### Masum Hasan 2026

Masum Hasan, Ron Epstein, Thomas Carroll, Ehsan Hoque. (2026). Scalable AI-based clinical communication training and automated assessment. https://arxiv.org/abs/2609.22517 [doi:10.48550/arxiv.2609.22517](https://doi.org/10.48550/arxiv.2609.22517)

`q2 · i?` · `design · r2`

Leave-one-rater-out validation analysis comparing the selected LLM judge (GPT-5.4 low reasoning) against human rating sources. The judge "achieved a Pearson correlation of 0.759" and ICC(A,1) of 0.746; it ranked third of six sources for correlations and had the lowest MAE (0.106).

> "Relative to the consensus of all human rating sources, the LLM achieved a Pearson correlation of 0.759, a Spearman correlation of 0.720, an MAE of 0.106, and an ICC(A,1) of 0.746 (95% CI, 0.640–0.830)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Can an AI model score a learner's clinical conversation as a trained examiner would?* This table gathers the studies behind this claim and the 8 narrower claims that bear on it: **8 distinct studies** (6 design, 1 associational, 1 review), `q2`–`q3`, 0 of 8 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Masum Hasan 2026](https://doi.org/10.48550/arxiv.2609.22517) | q2 · design · r2 | i? | this claim |
| [Noof Abdullah Saad Shaif 2026](https://doi.org/10.2196/103891) | q3 · design · r2 | i? | [Automated AI scoring shows strong agreement with independent human grading across communic](ai-consultant-scoring-strong-human-agreement.md) (supports) |
| [Gao Xiaoxing 2026](https://doi.org/10.2196/95578) | q3 · associational · r2 | i? | [LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-t](llm-vsp-scoring-moderate-agreement-faculty.md) (qualifies); [AI-faculty agreement was stronger for information gathering than for communication skills](llm-agreement-stronger-information-gathering-than-communication.md) (qualifies) |
| [Kamaleddin Mohammad Amin 2026](https://doi.org/10.2196/92964) | q2 · design · r2 | i? | [Evaluator-agent scores agreed closely with a 16-rater human consensus benchmark for both M](evaluator-agrees-with-human-rater-consensus.md) (supports) |
| [Herschbach L 2026](https://doi.org/10.2196/100467) | q2 · design · r2 | i? | [AI-generated OPTION-12 ratings of shared decision-making in AI-simulated consultations agr](ai-human-option12-agreement-feasibility.md) (supports) |
| [Dhillon IK 2026](https://doi.org/10.2196/83376) | q2 · design · r2 | i? | [ChatGPT LLM scores showed only moderate agreement with human transcript scores.](llm-moderate-agreement-human-scores.md) (qualifies) |
| [Zhang Hui 2026](https://doi.org/10.2196/96819) | q2 · design · r2 | i? | [LLM-based rubric scores agreed with expert ratings at the total-score level and on cogniti](ai-expert-agreement-cognitive-versus-subjective-dimensions.md) (qualifies) |
| [Zhang Wenjia (Stella) 2026](https://doi.org/10.2196/92826) | q2 · review · r3 | i? | [Agreement between AI-generated competency scores and human ratings was mixed across studie](ai-ssp-score-agreement-with-human-ratings-mixed.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [HAL's text-based human-likeness advantage did not transfer to embodied audiovisual interaction, and measured 3E performance was virtually identical between models](hal-human-likeness-did-not-transfer-embodied.md) — related
- [Participants with prior communication-training experience achieved higher overall 3E scores than those without](prior-training-higher-3e-scores.md) — related
- [AI assessors show emerging reliability: acceptable AI-human rater agreement (Cohen's 0.78) in a 12-educator case study and human-comparable feedback helpfulness ratings with 45 learners](agentic-assessment-rater-agreement-and-helpfulness.md) — related
- [The LLM judge agrees with human annotators at 87.7% (κ = 0.842) on consensus pairs, but severity-rating agreement is uneven and medium-tier boundaries are uncertain](judge-calibration-labels-strong-severity-uneven.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — related
- [Human raters' preferences align with the LLM judge on TutorBench (Pearson r = 0.82 across metric-level win rates)](human-llm-judge-preference-alignment-deeptutor.md) — related
- [The cross-family LLM judge panel agrees with human domain experts on every judged axis, reaching the expert ceiling on answer-holding](educlaw-bench-judge-panel-human-validation.md) — related
- [In blind verification, model selection matters more than source type: Bradley-Terry ranking interleaves human coders and LLMs, with per-model win rates spanning significant human advantage to numerical LLM advantage](bradley-terry-model-selection-matters-more-than-source-type.md) — related
- [Inter-assessor agreement on OSCE scores is substantial, with a pooled intraclass correlation coefficient of 0.77](pt-osce-icc-assessors-substantial.md) — related
- [LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-taking performance (ICC(2,1)=0.51)](llm-vsp-scoring-moderate-agreement-faculty.md) — related
- [Automated formative scores showed strong rank-order agreement with blinded expert ratings for participation, reflection, and reasoning dimensions](maple-cr-formative-expert-convergence.md) — related
- [Evaluator-agent scores agreed closely with a 16-rater human consensus benchmark for both MI (ICC(2,1)=0.959) and CBT (ICC(2,1)=0.934)](evaluator-agrees-with-human-rater-consensus.md) — related
- [AI-generated OPTION-12 ratings of shared decision-making in AI-simulated consultations agree strongly with one human expert's ratings but run slightly higher](ai-human-option12-agreement-feasibility.md) — a narrower finding that bears on this claim
- [Raters agreed strongly with each other (r = 0.725–0.838) but correlated only moderately with actual difficulty (r = 0.455–0.545)](ugmle-interrater-strong-actual-moderate-correlations.md) — related
- [Automated AI scoring shows strong agreement with independent human grading across communication, history taking, clinical reasoning, and total score](ai-consultant-scoring-strong-human-agreement.md) — related
