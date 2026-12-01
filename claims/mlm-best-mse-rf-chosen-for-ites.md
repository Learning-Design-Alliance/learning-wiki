---
type: claim
title: In model selection on the Chess in Schools data, MLM achieved the lowest average prediction error for post-test scores (MSE 0.42) versus GLM (0.49) and RF (0.5), yet random forests were chosen for ITE prediction
description: In model selection on the Chess in Schools data, MLM achieved the lowest average prediction error for post-test scores (MSE 0.42) versus GLM (0.49) and RF (0.5), yet random forests were chosen for ITE prediction
id: mlm-best-mse-rf-chosen-for-ites
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: weak
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: xiao-et-al-2024
    resource: "https://doi.org/10.1038/s41598-024-73714-z"
    title: "ZhiMin Xiao, Oliver Hauser, Charlie Kirkwood, Daniel Z. Li, Tamsin Ford & Steve Higgins. (2024). Uncovering individualised treatment effects for educational trials. Scientific Reports 14:22606. https://doi.org/10.1038/s41598-024-73714-z"
    author: "ZhiMin Xiao, Oliver Hauser, Charlie Kirkwood, Daniel Z. Li, Tamsin Ford & Steve Higgins"
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In model selection on the Chess in Schools data, MLM achieved the lowest average prediction error for post-test scores (MSE 0.42) versus GLM (0.49) and RF (0.5), yet random forests were chosen for ITE prediction

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Among GLM, MLM and RF trained via 1000 bootstrapped resamples, MLM had the lowest average MSE (0.42) for predicting post-test scores, but RF was employed to predict ITEs because linear models made ITEs constant. [→ Xiao et al. 2024](#xiao-et-al-2024)

## Evidence

### Xiao et al. 2024

ZhiMin Xiao, Oliver Hauser, Charlie Kirkwood, Daniel Z. Li, Tamsin Ford & Steve Higgins. (2024). Uncovering individualised treatment effects for educational trials. Scientific Reports 14:22606. https://doi.org/10.1038/s41598-024-73714-z

`q2 · i?` · `causal · r2`

Model-selection procedure on the Chess in Schools data: bootstrapped train/test splits repeated 1000 times, comparing mean squared prediction error of GLM, MLM and RF. The article reports "MLM has an average MSE of 0.42" versus 0.49 for GLM and 0.5 for RF.

> "Based on the Chess in Schools data, MLM has an average MSE of 0.42 and a standard deviation ( sd) of 0.02, and those of GLM and RF are 0.49 (sd =0 .02) and 0.5 (sd =0 .02), respectively."

## Discussion


## Related Claims
- [In auxiliary Texas school data, a random forest with all predictors predicts math TAKS passing rates better than OLS with the pretest alone](rf-all-predictors-beats-pretest-auxiliary.md) — related
- [Ensemble learning models (XGB, RF, Stacking) achieve higher cross-validated accuracy than individual learners (SVM, DT, LR, LDA) in predicting primary school students' academic achievement](ensemble-outperforms-individual-learners-training-accuracy.md) — related
- [Random forest models consistently outperform neural networks for predicting math TAKS passing rates in the auxiliary data](random-forests-outperform-neural-nets-auxiliary.md) — related
- [Non-linear ML models (RF, CatBoost, ANN) consistently outperform multiple linear regression in predicting PISA 2018 math scores across ten countries](nonlinear-ml-outperforms-mlr-pisa-math.md) — related
