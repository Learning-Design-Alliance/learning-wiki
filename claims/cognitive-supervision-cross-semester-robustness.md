---
type: claim
title: Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters
description: Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters
id: cognitive-supervision-cross-semester-robustness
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

# Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The ablation ordering remains stable across F22 and F24, with scoring-only models worst, State outperforming Gain, and Full Cognitive the strongest unweighted model; AICG performs best on every reported metric by F24. [→ Shengran Guo 2026](#shengran-guo-2026)

## Evidence

### Shengran Guo 2026

Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215

`q2 · i?` · `design · r2`

Cross-semester robustness analysis (Table 3) comparing component ablations at the beginning and end of the expanding-window evaluation on instructor-graded responses. Printed MAE and accuracy values per method and semester; no effect size printed.

> "TheirorderingremainsstableacrossF22 and F24: scoring-only models perform worst, State outper- forms Gain, and Full Cognitive provides the strongest un- weighted model."

## Discussion


## Related Claims
- [AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase](ai-aware-weighting-semester-gains.md) — a narrower finding that bears on this claim
- [AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression](aicg-beats-roberta-regression.md) — related
- [AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading](aicg-outperforms-gradeopt-math-asag.md) — related
- [Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models](cognitive-supervision-primary-gain-source.md) — related
- [Removing the cognitive load module causes the largest ablation performance drop, while state fusion has a smaller effect](cognitive-load-module-largest-ablation-drop.md) — related
