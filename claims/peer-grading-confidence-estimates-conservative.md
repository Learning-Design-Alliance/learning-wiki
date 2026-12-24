---
type: claim
title: "A statistical model of MOOC peer grading gave trustworthy confidence estimates: when it was 90–95% confident of a grade, it was right more than 95% of the time"
description: "A statistical model of MOOC peer grading gave trustworthy confidence estimates: when it was 90–95% confident of a grade, it was right more than 95% of the time"
id: peer-grading-confidence-estimates-conservative
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: chris-piech-2013
    resource: "https://arxiv.org/abs/1307.2579"
    title: "Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579"
    author: "Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A statistical model of MOOC peer grading gave trustworthy confidence estimates: when it was 90–95% confident of a grade, it was right more than 95% of the time

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Binned confidence estimates were validated against actual pass rates; when the model claims 90–95% confidence, its estimate is correct over 95% of the time, indicating conservative rather than overconfident calibration. Such estimates could be used to send extra graders to the submissions whose grade is still uncertain, which the study proposed but did not try with students. [→ Chris Piech 2013](#chris-piech-2013)

## Evidence

### Chris Piech 2013

Piech, C., Huang, J., Chen, Z., Do, C., Ng, A., & Koller, D. (2013). Tuned Models of Peer Assessment in MOOCs. arXiv:1307.2579. https://arxiv.org/abs/1307.2579

`q2 · i?` · `design · r2`

Simulation experiment on ground-truth submissions, where the true score is the mean grade from the many students who graded them and not the staff grade: over 5000 predictions per confidence range, the article binned estimated confidences and tested pass rates, comparing model confidence to actual success rate (Figure 3c). The model was found "on the conservative side" rather than overconfident.

> "the results, shown in Figure 3(c), demonstrate that our conﬁdence estimates are on the conservative side — for example over 95% of the time that our model claims it is between 90 and 95% conﬁdent of a prediction, the model's estimate is correct."

## Discussion


## Related Claims
- [Explainable models including logistic regression, kNN and a Bernoulli Mixture Model all reach around 78% accuracy in predicting question-level pass/fail, with well-calibrated probabilities](explainable-models-78-percent-accuracy-calibrated.md) — related
- [The hybrid confidence measure with aleatoric uncertainty yields the best calibration (Brier 0.138, ECE 0.044, MCE 0.100) among compared methods](hybrid-aleatoric-best-calibration-asag.md) — related
- [Latent (token-probability) confidence is the weakest single-source confidence signal for LLM-based ASAG, with the lowest AUROC and worst calibration](latent-confidence-weakest-asag.md) — related
- [Stated confidence discriminates correct from incorrect responses (GPT-5.2 AUROC approximately 0.87 to 0.90), though most configurations are net underconfident](llm-confidence-discriminates-correctness.md) — related
- [Statistical uncertainty of machine-coded code frequencies follows a Bernoulli-based estimate that conservatively over-predicts variability](bernoulli-statistical-uncertainty-machine-coding.md) — related
