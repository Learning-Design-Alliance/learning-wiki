---
type: claim
title: The PLS model shows out-of-sample predictive power, with lower RMSE than a naive linear-regression benchmark for all endogenous indicators
description: The PLS model shows out-of-sample predictive power, with lower RMSE than a naive linear-regression benchmark for all endogenous indicators
id: pls-model-predictive-power-plspredict
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xi-yang-2026
    resource: "https://doi.org/10.1371/journal.pone.0349243"
    title: "Xi Yang, Rao Muhammad Asif, Suyuhan Wang, Khoso Abdul Rasool, Sheikh Muhammad Javed. (2026). Instructional humour and student engagement: The mediation role of perceived teaching effectiveness in agricultural higher education. PLOS One. https://doi.org/10.1371/journal.pone.0349243"
    author: Xi Yang, Rao Muhammad Asif, Suyuhan Wang, Khoso Abdul Rasool, Sheikh Muhammad Javed
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# The PLS model shows out-of-sample predictive power, with lower RMSE than a naive linear-regression benchmark for all endogenous indicators

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A PLSpredict analysis with 10-fold cross-validation found the PLS model's prediction error lower than a naive linear-regression benchmark for all seven indicators of the two endogenous constructs. [→ Xi Yang 2026](#xi-yang-2026)

## Evidence

### Xi Yang 2026

Xi Yang, Rao Muhammad Asif, Suyuhan Wang, Khoso Abdul Rasool, Sheikh Muhammad Javed. (2026). Instructional humour and student engagement: The mediation role of perceived teaching effectiveness in agricultural higher education. PLOS One. https://doi.org/10.1371/journal.pone.0349243

`q2 · i?` · `associational · r2`

PLSpredict analysis with 10-fold cross-validation following [41], reported in the model justification section of the PLS-SEM study. The article reports lower RMSE than the naive benchmark for all seven indicators of PTE and engagement, indicating high predictive power.

> "The PLS model's prediction error (RMSE) was lower than that of a naive linear-regression benchmark model for all seven indicators of the two endogenous constructs (perceived teaching effectiveness and student engagement), indicating that the model possesses high predictive power."

## Discussion


## Related Claims
- [ANN analysis identifies AI learning self-efficacy and perceived usefulness as the strongest and most stable predictors of AI learning anxiety, with only modest advantage over linear benchmarks](ann-appraisals-strongest-anxiety-predictors.md) — related
- [Zero-shot GPT-4o difficulty ratings, rescaled and entered in grade-specific regressions, beat a grade-level dummy regressor and correlate strongly with true Rasch difficulties overall, for K-5 math and reading items](direct-llm-estimation-beats-dummy-regressor-k5-items.md) — related
- [Feature-based models (LLM-extracted features plus metadata in random forest and gradient boosting) outperform direct LLM estimation, dummy regressor, TF-IDF, and metadata-only benchmarks, with correlations up to r = .87](feature-based-llm-models-outperform-direct-estimation-and-benchmarks.md) — related
- [Linear regression outperformed equipercentile and mean-sigma equating for predicting ARM scores and was selected as the final linking model](linear-regression-selected-linking-model.md) — related
- [The variable-based linear regression classifier produced the best-performing student performance model, yielding the least MAE, RMSE, RAE and RRSE among the four trained models](variable-based-lrc-best-error-metrics-programming-spm.md) — related
