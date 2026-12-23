---
type: claim
title: "Whether students stay at a high or a low academic standing is classified well from Year-1 questionnaire responses, whereas improvement versus decline is not reliably classifiable from them"
description: "Whether students stay at a high or a low academic standing is classified well from Year-1 questionnaire responses, whereas improvement versus decline is not reliably classifiable from them"
id: baseline-profiles-classify-stable-not-shifting-standing
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: chihiro-hosoda-2026
    resource: "https://doi.org/10.1038/s41598-026-72860-w"
    title: "Chihiro Hosoda, Kenchi Hosokawa, Takuto Matsuhashi, Nanase Takahashi, Yu Hayashizaki, Yutaka Matsuzaki & Ryuta Kawashima. (2026). Shifting academic fates in early adolescence are marked by concurrent behavioural change rather than baseline profiles. Scientific Reports. https://doi.org/10.1038/s41598-026-72860-w"
    author: "Chihiro Hosoda, Kenchi Hosokawa, Takuto Matsuhashi, Nanase Takahashi, Yu Hayashizaki, Yutaka Matsuzaki & Ryuta Kawashima"
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: chihiro-hosoda-2026-2
    resource: "https://doi.org/10.1038/s41598-026-72860-w"
    title: "Chihiro Hosoda, Kenchi Hosokawa, Takuto Matsuhashi, Nanase Takahashi, Yu Hayashizaki, Yutaka Matsuzaki & Ryuta Kawashima. (2026). Shifting academic fates in early adolescence are marked by concurrent behavioural change rather than baseline profiles. Scientific Reports. https://doi.org/10.1038/s41598-026-72860-w"
    author: "Chihiro Hosoda, Kenchi Hosokawa, Takuto Matsuhashi, Nanase Takahashi, Yu Hayashizaki, Yutaka Matsuzaki & Ryuta Kawashima"
    q: 2
    i: "?"
    kind: associational
    rigour: 1
---

# Whether students stay at a high or a low academic standing is classified well from Year-1 questionnaire responses, whereas improvement versus decline is not reliably classifiable from them

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r1`–`r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Under repeated nested cross-validation, HSG vs. LSG membership was classified from Year-1 questionnaire responses alone at positive-class F1 = 0.709 ± 0.011 and ROC-AUC = 0.781 ± 0.010. [→ Chihiro Hosoda 2026](#chihiro-hosoda-2026)
`q3 i?` IG vs. DG could not be reliably classified from Year-1 responses (tree-based models F1 = 0.31–0.43; recall 0.19–0.35). [→ Chihiro Hosoda 2026 (2)](#chihiro-hosoda-2026-2)

## Evidence

### Chihiro Hosoda 2026

Chihiro Hosoda, Kenchi Hosokawa, Takuto Matsuhashi, Nanase Takahashi, Yu Hayashizaki, Yutaka Matsuzaki & Ryuta Kawashima. (2026). Shifting academic fates in early adolescence are marked by concurrent behavioural change rather than baseline profiles. Scientific Reports. https://doi.org/10.1038/s41598-026-72860-w

`q2 · i?` · `associational · r2`

Gradient-boosted decision-tree (LightGBM) classification under repeated nested cross-validation (five outer folds × ten repeats) on City A data, using baseline Year-1 questionnaire features to classify stable-high versus stable-low groups. F1 and ROC-AUC are test statistics, not effect sizes.

> "stable-group membership was classified well from baseline questionnaire responses alone (HSG vs. LSG: positive-class F1 = 0.709 ± 0.011, 95% empirical interval 0.687–0.730; ROC-AUC = 0.781 ± 0.010)"

### Chihiro Hosoda 2026 (2)

Chihiro Hosoda, Kenchi Hosokawa, Takuto Matsuhashi, Nanase Takahashi, Yu Hayashizaki, Yutaka Matsuzaki & Ryuta Kawashima. (2026). Shifting academic fates in early adolescence are marked by concurrent behavioural change rather than baseline profiles. Scientific Reports. https://doi.org/10.1038/s41598-026-72860-w

`q2 · i?` · `associational · r1`

Same nested cross-validation framework applied to baseline Year-1 features for the Improving versus Declining classification on City A data; the article reports the task "could not be reliably classified" (F1 = 0.31–0.43). No effect size printed.

> "improvement versus decline could not be reliably classified from Year-1 responses (IG vs. DG, tree-based models: F1 = 0.31–0.43; recall 0.19–0.35; Supplementary Table 6)"

## Discussion


## Related Claims
- [A minority of students (Improving n = 482; Declining n = 637 in City A) shifted relative standing by more than 1 SD, reordering group performance by the final year](minority-students-shift-relative-standing-reordering.md) — related
- [Improving relative standing is accompanied by concurrent increases in study investment (weekend cram-school and independent study time), motivation-related responses, review and preparation, and longer school-night sleep, while decline is marked by homework non-completion and rising messaging-app use](improving-versus-declining-concurrent-behavioural-changes.md) — related
- [Concurrent behavioural changes (Year 1→Year 3) discriminate improving from declining students (F1 = 0.657; ROC-AUC = 0.767) far better than baseline profiles](behavioural-change-discriminates-improving-declining.md) — related
- [Sustained high relative standing is characterized by library use, regular breakfast, family praise and encouragement, classroom engagement, homework completion and advance preparation](stable-high-standing-behavioural-profile.md) — related
