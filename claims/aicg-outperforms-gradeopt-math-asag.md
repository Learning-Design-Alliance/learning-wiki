---
type: claim
title: AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading
description: AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading
id: aicg-outperforms-gradeopt-math-asag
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

# AICG outperforms the strongest external baseline GradeOpt in automated mathematical short-answer grading

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across the expanding-window evaluation on post-Gen-AI semesters, AICG achieves better grading accuracy than GradeOpt, reducing MAE by 44.9% and improving QWK from .842 to .927. [→ Shengran Guo 2026](#shengran-guo-2026)

## Evidence

### Shengran Guo 2026

Shengran Guo, Min Chi, Feifei Qiao, Varad Patwardhan. (2026). Beyond Response Scoring: An AI-aware Cognitive Supervision Framework for Automated Mathematical Short Answer Grading. arXiv preprint. https://arxiv.org/abs/2610.41215

`q2 · i?` · `design · r2`

Expanding-window evaluation on the post-Gen-AI semesters (F22–F24, 13,874 responses) of a corpus of 49,402 instructor-graded mathematical responses, training only on earlier semesters and comparing AICG with five ASAG baselines; the article reports AICG "reduces MAE by 44.9%" relative to GradeOpt. Improvement percentages are reported, no effect size.

> "Compared with GradeOpt, the strongest external baseline, AICG reduces MAE by 44.9%, improves QWK from .842 to .927, and increases tolerance-based and exact accuracy by 8.7%–15.7%percentage points."

## Discussion


## Related Claims
- [AICG reduces MAE by 50.3% and improves QWK from .798 to .927 relative to RoBERTa regression](aicg-beats-roberta-regression.md) — related
- [Cognitive supervision remains effective as the historical training window grows, with a stable component ordering across semesters](cognitive-supervision-cross-semester-robustness.md) — related
- [AI-aware reliability weighting further reduces MAE over the unweighted cognitive model, with larger gains as AI-assisted responses increase](ai-aware-weighting-semester-gains.md) — related
- [Q-matrix-guided cognitive supervision is the primary source of AICG's improvement over scoring-only models](cognitive-supervision-primary-gain-source.md) — related
- [The multi-agent LLM GradeOpt achieved substantial agreement with human coders on overall PCK items (κ = .68, QWK = .79) and outperformed RoBERTa, SBERT, and naïve GPT-4o prompting](gradeopt-substantial-agreement-pck-outperforms-baselines.md) — related
