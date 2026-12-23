---
type: claim
title: "A tuned XGBoost model predicts adolescents' mathematics anxiety from PISA 2022 questionnaire and achievement data better than linear benchmarks, explaining about 27% of variance"
description: "A tuned XGBoost model predicts adolescents' mathematics anxiety from PISA 2022 questionnaire and achievement data better than linear benchmarks, explaining about 27% of variance"
id: xgboost-predicts-math-anxiety-mena-pisa
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: allohibi-o-2026
    title: Allohibi O 2026
    q: 2
    i: "?"
    kind: associational
    rigour: 3
  - id: allohibi-o-2026-2
    title: Allohibi O 2026 (2)
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# A tuned XGBoost model predicts adolescents' mathematics anxiety from PISA 2022 questionnaire and achievement data better than linear benchmarks, explaining about 27% of variance

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 associational `r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` XGBoost achieved the best cross-validated performance (CV R2 = 0.275; test R2 = 0.266, RMSE = 0.978) predicting mathematics anxiety. [→ Allohibi O 2026](#allohibi-o-2026)
`q2 i?` The two linear benchmarks explained roughly 24.6% of variance, about 2% points less than XGBoost, indicating meaningful non-additive structure in the predictor–anxiety mapping. [→ Allohibi O 2026 (2)](#allohibi-o-2026-2)

## Evidence

### Allohibi O 2026

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

Cross-validated model comparison of six algorithms on the pooled PISA 2022 MENA sample (N = 47,652), tuned by randomized search under 5-fold CV, with a single held-out test evaluation. The article reports XGBoost's "test R2 = 0.266, RMSE = 0.978, MAE = 0.712".

> "Under this rule XGBoost was selected (CV R2 = 0.275, SD = 0.012; test R2 = 0.266, RMSE = 0.978, MAE = 0.712, Spearman's rho = 0.492)."

### Allohibi O 2026 (2)

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

Same model comparison on the test partition: linear regression and elastic net both reached test R2 near 0.246, less than XGBoost's 0.266, which the authors read as "meaningful non-additive structure in the predictor–anxiety mapping".

> "the two linear benchmarks explained roughly 24.6% of variance, about 2% points, or roughly one-tenth of explained variance in relative terms, less than XGBoost, indicating meaningful non-additive structure in the predictor–anxiety mapping"

## Discussion
Problems in the article itself, found on checking this page against it: The text says the top three predictors carry more weight than the next twelve combined, but Table 4's mean |SHAP| values sum to 0.436 for the three and 0.557 for the twelve.

## Related Claims
- [Machine learning methods outperformed logistic regression in classification accuracy across reviewed studies](ml-outperforms-logistic-regression-aied.md) — a broader claim this one bears on
- [Non-linear ML models (RF, CatBoost, ANN) consistently outperform multiple linear regression in predicting PISA 2018 math scores across ten countries](nonlinear-ml-outperforms-mlr-pisa-math.md) — related
- [Across 37 countries, polynomial models with nonlinear or interactive effects of autonomous and controlled motivation on mathematics achievement always fit better than linear additive-only models](nonlinear-interactive-motivation-models-fit-better-than-linear.md) — related
- [In static concurrent prediction, TabPFN outperformed Random Forest, XGBoost and Linear Regression across the four emotional and proficiency targets](tabpfn-outperforms-baselines-static-concurrent-prediction.md) — related
