---
type: claim
title: AI total scores correlate strongly with official human scores on handwritten physics assessments (r = 0.91–0.97 in Round I; 0.93–0.96 in Round II)
description: AI total scores correlate strongly with official human scores on handwritten physics assessments (r = 0.91–0.97 in Round I; 0.93–0.96 in Round II)
id: ai-human-total-score-correlation-handwritten-physics
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: praveen-pathak-2026
    resource: "https://doi.org/10.48550/arxiv.2608.20521"
    title: "Praveen Pathak, Siddharth Tiwary, Charudatt Kadolkar, Vijay Singh, David Rakestraw, Shirish Pathare, and Anwesh Mazumdar. (2026). Large-scale AI grading of handwritten physics assessments: Score agreement and Olympiad team selection outcomes. https://arxiv.org/abs/2608.20521 [doi:10.48550/arxiv.2608.20521](https://doi.org/10.48550/arxiv.2608.20521)"
    author: Praveen Pathak, Siddharth Tiwary, Charudatt Kadolkar, Vijay Singh, David Rakestraw, Shirish Pathare, and Anwesh Mazumdar
    q: 2
    i: 3
    kind: design
    rigour: 3
---

# AI total scores correlate strongly with official human scores on handwritten physics assessments (r = 0.91–0.97 in Round I; 0.93–0.96 in Round II)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r3` · `q2` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i3` Across three assessments (OE1, OE2, QM), AI total scores tracked official human scores with Pearson correlations of 0.91–0.97 in Round I and 0.93–0.96 in Round II. [→ Praveen Pathak 2026](#praveen-pathak-2026)

## Evidence

### Praveen Pathak 2026

Praveen Pathak, Siddharth Tiwary, Charudatt Kadolkar, Vijay Singh, David Rakestraw, Shirish Pathare, and Anwesh Mazumdar. (2026). Large-scale AI grading of handwritten physics assessments: Score agreement and Olympiad team selection outcomes. https://arxiv.org/abs/2608.20521 [doi:10.48550/arxiv.2608.20521](https://doi.org/10.48550/arxiv.2608.20521)

`q2 · i3` · `design · r3`

Retrospective AI grading of 10,364 scanned pages from 520 handwritten submissions across OE1, OE2, and QM, each graded twice with official rubrics and no access to human marks. The article reports "The Pearson correlations are high in RI (r= 0.91–0.97) and remain high in RII (r= 0.93–0.96)."

> "The Pearson correlations are high in RI (r= 0.91–0.97) and remain high in RII (r= 0.93–0.96)."

## Discussion


## Related Claims
- [Round II raised exact question-part agreement from about 63% to about 70% and cut parts differing by more than one point from about 13% to 7%, while exact partial-credit scoring remained hardest](question-part-agreement-partial-credit-limits.md) — related
- [The revised Round II grading workflow reduced AI over-awarding and total-score MAD, most clearly for OE1 (7.1% to 4.8%) and QM (9.4% to 3.8%)](revised-workflow-reduces-overawarding-mad.md) — related
- [AI self-reported confidence flags identify parts with smaller grading differences, but some high-confidence parts still differ from official scores by more than one point](confidence-flags-triage-human-review.md) — related
- [Focused rubric refinement that made required physics and scoring conditions explicit reduced AI–official disagreements on targeted questions (e.g., Grover item MAD 1.1 to 0.4 marks, r 0.70 to 0.82)](explicit-rubric-conditions-reduce-ai-disagreement.md) — related
- [AI grading recovered the same five-student International Physics Olympiad team as official human grading in both rounds, though with a different internal ranking](ai-recovers-same-olympiad-team.md) — related
- [AI-assigned total scores on a handwritten chemistry exam align strongly with TA-assigned totals (R2 = 0.91), while per-problem agreement is lower (R2 = 0.61–0.85)](ai-total-scores-align-with-ta-grades-chemistry-exam.md) — related
- [Round two NAF scores correlated very strongly (r = 0.97) with the final round-three KOL consensus rankings](strong-correlation-naf-scores-final-consensus.md) — a narrower finding that bears on this claim
- [GPT-4 rubric grades of 25 AI-generated solutions to a physics problem correlate positively with manual grading, with R² ≈ 0.83 for total scores](gpt4-total-score-correlation-manual-grading.md) — related
- [On one thermodynamics exam, AI grades accepted only when the AI marked an item correct within set thresholds agreed with human grades at R² ≈ 0.91 for half of the items and R² ≈ 0.96 for one-fifth](ai-grading-accuracy-workload-tradeoff.md) — related
- [The 2026 direct-PDF scoring workflow showed substantially stronger agreement with TA scores for the analytical and numerical selected parts, with R2 rising to 0.888 and 0.743](ai-scoring-agreement-2026-analytical-numerical-parts.md) — related
