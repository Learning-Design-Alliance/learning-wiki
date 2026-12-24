---
type: claim
title: "In one ASSISTments video-versus-text hint experiment, choosing each student's hint with a model of individual effects had lower estimated policy risk than giving every student the same hint type"
description: "In one ASSISTments video-versus-text hint experiment, choosing each student's hint with a model of individual effects had lower estimated policy risk than giving every student the same hint type"
id: rcn-outperforms-ta-nt-cfr-assistments
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-01
evidence_strength: moderate
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: siyuan-zhao-and-neil-heffernan-2016
    resource: "https://eric.ed.gov/?id=ED596589"
    title: "Zhao, S., & Heffernan, N. (2017). Estimating Individual Treatment Effect from Educational Studies with Residual Counterfactual Networks. Proceedings of the 10th International Conference on Educational Data Mining. https://eric.ed.gov/?id=ED596589"
    author: "Zhao, S., & Heffernan, N."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In one ASSISTments video-versus-text hint experiment, choosing each student's hint with a model of individual effects had lower estimated policy risk than giving every student the same hint type

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Assigning hints by the Residual Counterfactual Network (RCN), a neural network that predicts each student's own treatment effect, had an estimated policy risk of 0.08, against 0.14 for treating every student, 0.27 for treating none and 0.14 for an earlier model, Counterfactual Regression (CFR); lower is better, and no intervals or tests are printed. [→ Siyuan Zhao and Neil Heffernan 2016](#siyuan-zhao-and-neil-heffernan-2016)

## Evidence

### Siyuan Zhao and Neil Heffernan 2016

Zhao, S., & Heffernan, N. (2017). Estimating Individual Treatment Effect from Educational Studies with Residual Counterfactual Networks. Proceedings of the 10th International Conference on Educational Data Mining. https://eric.ed.gov/?id=ED596589

`q2 · i?` · `design · r2`

A reanalysis of one randomised experiment in ASSISTments, an online homework platform, in which students who answered a problem wrongly got a video hint (147 students) or a text hint (237 students). The models used 15 covariates, such as past performance, to predict whether each student completed the assignment. Policy risk is one minus the completion rate expected under a policy, estimated from the students whose random assignment matched the model's recommendation; no new students were assigned by the model. Results (Table 3, lambda = 0): RCN RPOL 0.08 and epsilon ATT 0.03 versus CFR RPOL 0.14 and epsilon ATT 0.08; treating all students (TA) RPOL 0.14 and treating none (NT) RPOL 0.27 (no ATT error is reported for TA or NT, so the ATT comparison is with CFR only). The article reports "the RCN performs better than the CFR does in terms of risk policy and ATT". It prints no confidence intervals or significance tests and does not say whether the comparison used students held out from training, so the advantage is suggestive.

> "The comparison between the CFR and the RCN suggests that the RCN performs better than the CFR does in terms of risk policy and ATT."

## Discussion


## Related Claims
- [No single assistance type is best: actions that help reattempting the current question are not always best for future-question performance](no-single-best-assistance-type-tradeoff.md) — a broader claim this one bears on
