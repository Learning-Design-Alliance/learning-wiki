---
type: claim
title: "Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models"
description: "Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models"
id: cognitive-supervision-primary-gain-source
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

# Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adding pretest and posttest mastery supervision (State) yields the largest ablation jump, cutting MAE to .0527 and raising QWK to .906, while gain supervision alone is weaker; mastery and gain combined give .0453 MAE before weighting. [→ Shengran Guo 2026](#shengran-guo-2026)

## Evidence

### Shengran Guo 2026

Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215

`q2 · i?` · `design · r2`

Component ablation (Table 2) progressively adding ordinal, categorical, gain, mastery, and full cognitive supervision to the RoBERTa regression base; the article attributes the largest gains to Q-matrix-guided mastery and learning-gain supervision. Printed MAE/QWK values reported; no effect size.

> "FullScoring+State insteadaddspretestandposttest masterysupervision,reducingMAEto.0527andimproving QWK to .906. Its larger improvement indicates that mastery statesprovidemoredirectandstabletargetsthangain,which isderivedfromtheirdifference."

## Discussion


## Related Claims
- [AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase](ai-aware-weighting-semester-gains.md) — related
- [AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading](aicg-outperforms-gradeopt-math-asag.md) — related
- [Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters](cognitive-supervision-cross-semester-robustness.md) — related
- [AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression](aicg-beats-roberta-regression.md) — related
