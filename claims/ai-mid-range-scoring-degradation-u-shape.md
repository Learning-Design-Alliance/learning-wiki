---
type: claim
title: "On two test items, AI graders agree well with the gold label on most of the best and worst answers and are usually more than two categories off on mid-range answers"
description: "On two test items, AI graders agree well with the gold label on most of the best and worst answers and are usually more than two categories off on mid-range answers"
id: ai-mid-range-scoring-degradation-u-shape
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-11-06
recheck_by: 2029
sources:
  - id: abigail-victoria-gurin-schleifer-2026
    resource: "https://doi.org/10.48550/arxiv.2605.07647"
    title: "Abigail Victoria Gurin Schleifer, Moriah Ariely, Beata Beigman Klebanov, Asaf Salman, Giora Alexandron. (2026). Quality-Conditioned Agreement in Automated Short Answer Scoring: Mid-Range Degradation and the Impact of Task-Specific Adaptation. arXiv. https://arxiv.org/abs/2605.07647 [doi:10.48550/arxiv.2605.07647](https://doi.org/10.48550/arxiv.2605.07647)"
    author: Abigail Victoria Gurin Schleifer, Moriah Ariely, Beata Beigman Klebanov, Asaf Salman, Giora Alexandron
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: abigail-victoria-gurin-schleifer-2026-2
    resource: "https://arxiv.org/abs/2605.07647"
    title: "Abigail Victoria Gurin Schleifer, Moriah Ariely, Beata Beigman Klebanov, Asaf Salman, Giora Alexandron. (2026). Quality-Conditioned Agreement in Automated Short Answer Scoring: Mid-Range Degradation and the Impact of Task-Specific Adaptation. arXiv. https://arxiv.org/abs/2605.07647"
    author: Abigail Victoria Gurin Schleifer, Moriah Ariely, Beata Beigman Klebanov, Asaf Salman, Giora Alexandron
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# On two test items, AI graders agree well with the gold label on most of the best and worst answers and are usually more than two categories off on mid-range answers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-11-06 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The authors summarise AI-model performance on the extremes of the quality spectrum (best and worst responses) as excellent regardless of model type and amount of task-specific data, with exceptions in their own table: two-shot GPT-4o on Item 2 at the low end, and Claude Opus 4.5 on Item 2, which the authors call erratic and "by far the worst model for Item 2" (Table 1: 5.57, 4.90 and 5.14 categories off at score levels 0–2, falling to 1.76 and 2.18 at levels 9–10). [→ Abigail Victoria Gurin Schleifer 2026](#abigail-victoria-gurin-schleifer-2026)
`q2 i?` All few-shot models suffered substantial mid-range degradation, with average distance of more than two categories from the gold label at score levels 4-7 in all but one of 48 GPT-model results. [→ Abigail Victoria Gurin Schleifer 2026 (2)](#abigail-victoria-gurin-schleifer-2026-2)

## Evidence

### Abigail Victoria Gurin Schleifer 2026

Abigail Victoria Gurin Schleifer, Moriah Ariely, Beata Beigman Klebanov, Asaf Salman, Giora Alexandron. (2026). Quality-Conditioned Agreement in Automated Short Answer Scoring: Mid-Range Degradation and the Impact of Task-Specific Adaptation. arXiv. https://arxiv.org/abs/2605.07647 [doi:10.48550/arxiv.2605.07647](https://doi.org/10.48550/arxiv.2605.07647)

`q2 · i?` · `design · r2`

Score-level analysis of test responses (Results, Table 1 and Figure 1): the authors report "excellent AI-model performance on the extremes – best and worst quality responses". Table 1 shows exceptions: on Item 2, two-shot GPT-4o averaged 1.50–2.29 categories from the gold label at score levels 1–2 (the authors name it as the exception at the low end), and Claude Opus 4.5 averaged 5.57, 4.90 and 5.14 categories at score levels 0–2, which the authors describe as erratic (best few-shot model on Item 1, by far the worst on Item 2).

> "Analyzing the results by score level (number of correct categories out of 10), we observe excellent AI-model performance on the extremes – best and worst quality responses – regardless of model-type and amount of task-specific data."

### Abigail Victoria Gurin Schleifer 2026 (2)

Abigail Victoria Gurin Schleifer, Moriah Ariely, Beata Beigman Klebanov, Asaf Salman, Giora Alexandron. (2026). Quality-Conditioned Agreement in Automated Short Answer Scoring: Mid-Range Degradation and the Impact of Task-Specific Adaptation. arXiv. https://arxiv.org/abs/2605.07647

`q2 · i?` · `design · r2`

Score-level analysis of mid-range responses (Results): "all but one of the 6×4×2 = 48 results show average distance of more than two categories from the gold label" across score levels 4-7 and both items.

> "For all six GPT models, for each of the four score levels 4-7, for both items, all but one of the 6×4×2 = 48 results show average distance of more than two categories from the gold label."

## Studies bearing on this claim

<!-- synthesis:start -->
*Is AI scoring least trustworthy on partly correct, middling answers?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **6 distinct studies** (3 design, 2 associational, 1 causal), `q2`–`q3`, 0 of 6 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Abigail Victoria Gurin Schleifer 2026](https://doi.org/10.48550/arxiv.2605.07647) | q2 · design · r2 | i? | this claim |
| [Greene Nolan 2023](https://doi.org/10.51388/20.500.12265/187) | q2 · associational · r2 | i? | [In Support & Evidence and Claim & Focus, teacher and AES scores agreed at the lowest and h](teacher-aes-agree-tails-diverge-middle.md) (qualifies) |
| [Praveen Pathak 2026](https://doi.org/10.48550/arxiv.2608.20521) | q2 · causal · r1 | i? | [Round II raised exact question-part agreement from about 63% to about 70% and cut parts di](question-part-agreement-partial-credit-limits.md) (supports) |
| [Brevik A 2026](https://doi.org/10.3389/feduc.2026.1904452) | q2 · design · r2 | i? | [LLM-based essay grading is not fully reproducible: repeated ChatGPT sessions on the same s](llm-grading-session-variability-limited-reproducibility.md) (qualifies) |
| [Gao Xiaoxing 2026](https://doi.org/10.2196/95578) | q3 · associational · r2 | i? | [Proportional bias: AI assigned relatively higher scores at the lower end of the performanc](proportional-bias-ai-higher-scores-lower-end.md) (qualifies) |
| [Jonah L. Donaldson 2026](https://doi.org/10.48550/arxiv.2605.23660) | q2 · design · r2 | i? | [When six earlier LLMs graded university physics solutions with a mark scheme, most over-ma](pb1-ai-grading-over-marking-o3-alignment.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Task Specific Adaptation Conditions Mid Range Degradation](task-specific-adaptation-conditions-mid-range-degradation.md)
- [On fully correct responses, the GPT few-shot models outperformed the fine-tuned models, averaging less than one category distance from the gold score](gpt-outperforms-finetuned-on-fully-correct-responses.md) — a narrower finding that bears on this claim
- [Claude's few-shot scoring behaved erratically across items: best few-shot model on Item 1 but by far the worst model on Item 2](claude-erratic-few-shot-performance-across-items.md) — related
- [MLS-WEPs improved the quality of written explanations, with larger gains in fully correct explanations and reduced blank and concept-irrelevant responses](mls-weps-improved-explanation-quality.md) — related
- [Stopping algorithm performance is weaker for middle placement categories (labels 4 and 5)](weaker-stopping-performance-middle-labels.md) — possibly the same claim (merge candidate)
- [Grade discrepancies span about half a grade for excellent candidates but two to three grades for weaker candidates](grade-discrepancy-half-grade-versus-two-three-grades.md) — related
- [Probabilistic surprise question accuracy collapses in the mid-range of the confidence spectrum (54.5% for 40%–60% answers) but reaches 89.9% at the extremes](probabilistic-sq-midrange-coin-flip-accuracy.md) — a narrower finding that bears on this claim
- [GPT-4 agreement with human graders on pharmacy exam answers ranges from moderate to excellent depending on the item type](gpt-4-grading-agreement-varies-by-exam-item-type.md) — related
