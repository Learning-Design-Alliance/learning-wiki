---
type: claim
title: AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase
description: AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase
id: ai-aware-weighting-semester-gains
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: shengran-guo-2026
    resource: "https://arxiv.org/abs/2610.41215"
    title: "Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215"
    author: Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Compared with the unweighted Full Cognitive model, AICG reduces MAE in every semester (0.8% in F22 up to 3.6–6.6% later) and improves QWK in four of five semesters. [→ Shengran Guo 2026](#shengran-guo-2026)

## Evidence

### Shengran Guo 2026

Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215

`q2 · i?` · `design · r2`

Semester-level comparison (Table 4) of AICG against FullCog, which treats all responses as equally reliable, across the five post-Gen-AI semesters. The article reports the percentage MAE reductions and the QWK improvement in four of five semesters; no effect size printed.

> "AICG reduces MAE in every semester, from 0.8% in F22 to 3.6–6.6% in later semesters, andimprovesQWKinfouroffivesemesters.ThesmallerF22 gain and more consistent later gains suggest that reliability weightingbecomesmorebeneficialasAI-assistedresponses increase."

## Discussion


## Related Claims
- [Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters](cognitive-supervision-cross-semester-robustness.md) — a broader claim this one bears on
- [Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models](cognitive-supervision-primary-gain-source.md) — related
- [AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression](aicg-beats-roberta-regression.md) — related
- [AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading](aicg-outperforms-gradeopt-math-asag.md) — related
