---
type: claim
title: "AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression"
description: "AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression"
id: aicg-beats-roberta-regression
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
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

# AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Relative to the strongest fully trained answer-only baseline (RoBERTa regression), AICG reduces MAE by 50.3% and raises QWK from .798 to .927. [→ Shengran Guo 2026](#shengran-guo-2026)

## Evidence

### Shengran Guo 2026

Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215

`q2 · i?` · `design · r2`

Results section of the expanding-window evaluation on the post-Gen-AI semesters (F22–F24, 13,874 responses) of a 49,402-response instructor-graded corpus; RoBERTa uses the same backbone and regression objective as AICG. The article reports "reduces MAE by 50.3%" and the QWK change .798 to .927; no effect size is printed.

> "RelativetoRoBERTa,thestrongest fully trained answer-only baseline, AICG reduces MAE by 50.3%, improves QWK from .798 to .927, and increases tolerance-based and exact accuracy by 11.6%–19.6%."

## Discussion


## Related Claims
- [AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading](aicg-outperforms-gradeopt-math-asag.md) — related
- [AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase](ai-aware-weighting-semester-gains.md) — related
- [Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters](cognitive-supervision-cross-semester-robustness.md) — related
- [Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models](cognitive-supervision-primary-gain-source.md) — related
