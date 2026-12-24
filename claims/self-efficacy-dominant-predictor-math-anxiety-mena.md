---
type: claim
title: Mathematics self-efficacy, effort and persistence, and reasoning self-efficacy are the leading conditional predictors of mathematics anxiety, outweighing structural and demographic variables
description: Mathematics self-efficacy, effort and persistence, and reasoning self-efficacy are the leading conditional predictors of mathematics anxiety, outweighing structural and demographic variables
id: self-efficacy-dominant-predictor-math-anxiety-mena
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: allohibi-o-2026
    title: Allohibi O 2026
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: allohibi-o-2026-2
    title: Allohibi O 2026 (2)
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# Mathematics self-efficacy, effort and persistence, and reasoning self-efficacy are the leading conditional predictors of mathematics anxiety, outweighing structural and demographic variables

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 associational `r2`–`r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Mathematics self-efficacy for formal and applied tasks dominated (mean |SHAP| = 0.165), followed by effort and persistence (0.142) and self-efficacy for mathematical reasoning (0.129). [→ Allohibi O 2026](#allohibi-o-2026)
`q2 i?` Structural variables were conspicuously weak: socioeconomic status ranked 18th and no country dummy, parental education, or resource index entered the top 15. [→ Allohibi O 2026 (2)](#allohibi-o-2026-2)

## Evidence

### Allohibi O 2026

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r2`

Exact TreeSHAP decomposition of the selected XGBoost model on the held-out test set (n = 9,531). The article reports self-efficacy at "mean |SHAP| = 0.165", persistence at 0.142, and reasoning self-efficacy at 0.129. It says these outweigh the next twelve predictors combined, but the values in its Table 4 sum to 0.44 for the three and 0.56 for the twelve.

> "Mathematics self-efficacy for formal and applied tasks dominated (mean |SHAP| = 0.165), followed by effort and persistence in mathematics (0.142) and self-efficacy for mathematical reasoning (0.129); together the three competence-and-engagement indices contributed more predictive weight than the next twelve predictors combined."

### Allohibi O 2026 (2)

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

Same SHAP importance ranking: the article reports socioeconomic status ranked 18th with no demographic or resource index in the top 15, so anxiety concentrates along "psychological rather than demographic lines".

> "Structural variables were conspicuously weak: socioeconomic status ranked 18th, and no country dummy, parental education, or resource index entered the top 15, indicating that within these systems anxiety concentrates along psychological rather than demographic lines."

## Discussion
Problems in the article itself, found on checking this page against it: The text says the top three predictors carry more weight than the next twelve combined, but Table 4's mean |SHAP| values sum to 0.436 for the three and 0.557 for the twelve.

## Related Claims
- [The mathematics anxiety predictor hierarchy replicated across all six Arab education systems, with mean pairwise rank correlation 0.88](predictor-hierarchy-replicates-across-arab-systems.md) — related
- [Girls had slightly higher predicted mathematics anxiety than boys; self-efficacy and persistence predicted lower anxiety about equally for both, while bullying predicted higher anxiety more steeply for girls](gender-differentiated-math-anxiety-mena.md) — related
- [SHAP analysis identifies undergraduate GPA rank as the most influential predictor, followed by gender, confidence, undergraduate score average, and CET-4 performance](shap-undergrad-gpa-rank-strongest-predictor.md) — related
- [Growth mindset predicts slightly lower mathematics anxiety once other factors are held constant (partial r = −0.06), despite a near-zero bivariate correlation](growth-mindset-conditional-association-math-anxiety.md) — related
- [Learners' task-specific self-efficacy beliefs predict whether they initiate, persist through, and recover from difficulty on academic tasks.](self-efficacy-predicts-academic-persistence.md) — a broader claim this one bears on
