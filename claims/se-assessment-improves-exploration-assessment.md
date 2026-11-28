---
type: claim
title: "More accurate assessment of self-explanation significantly improves the model's assessment of student learning through exploration"
description: "More accurate assessment of self-explanation significantly improves the model's assessment of student learning through exploration"
id: se-assessment-improves-exploration-assessment
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2005
recheck_by: 2008
sources:
  - id: christina-merten-and-cristina-conati-2005
    resource: "https://doi.org/10.1145/1111449.1111465"
    title: "Christina Merten and Cristina Conati. (2005). Eye-Tracking to Model and Adapt to User Meta-cognition in Intelligent Learning Environments. https://www.cs.ubc.ca [doi:10.1145/1111449.1111465](https://doi.org/10.1145/1111449.1111465)"
    author: Christina Merten and Cristina Conati
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# More accurate assessment of self-explanation significantly improves the model's assessment of student learning through exploration

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2005 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2008**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Each successive model version (no self-explanation, time-only, time plus gaze shifts) increased accuracy of exploration-node assessment, with both ROC-area increases statistically significant at the z > 1.96 level. [→ Christina Merten and Cristina Conati 2005](#christina-merten-and-cristina-conati-2005)

## Evidence

### Christina Merten and Cristina Conati 2005

Christina Merten and Cristina Conati. (2005). Eye-Tracking to Model and Adapt to User Meta-cognition in Intelligent Learning Environments. https://www.cs.ubc.ca [doi:10.1145/1111449.1111465](https://doi.org/10.1145/1111449.1111465)

`q2 · i?` · `design · r2`

Exploration-node accuracy was evaluated by comparing final exploration-of-categories probabilities against post-test scores on the corresponding concepts. Table 4 shows combined accuracy rising from 59.0% (model 1) to 71.0% (model 2) to 75.1% (model 3).

> "the area under the curve increased with the inclusion of self-explanation to the student model. The addition of gaze shift data also caused an increase. Both of these increases were found to be statistically significant at the z > 1.96 level"

## Discussion


## Related Claims

- [In an initial eye-tracking study, time on action predicted self-explanation (16-second threshold) and gaze shifts were most reliable at detecting its absence](initial-study-time-and-gaze-predict-self-explanation.md)
- [Time and gaze-shift evidence are complementary predictors of self-explanation: time alone yields higher sensitivity, gaze shifts alone higher specificity, and the combination the best accuracy](time-and-gaze-evidence-complementary.md)
- [Adding eye-tracking evidence to ACE's student model significantly improves assessment of implicit self-explanation over a time-only model](eye-tracking-improves-implicit-se-assessment.md) — a narrower finding that bears on this claim
- [Customizing knowledge-node priors from pretest scores improves model accuracy, but tailoring SE-tendency priors yields no significant improvement](knowledge-priors-help-se-tendency-priors-do-not.md) — related
- [Leave-one-out cross-validation over 36 students confirms significant accuracy and stability gains from eye-tracking in both self-explanation and exploration assessment](cross-validation-confirms-eye-tracking-gains.md) — related
- [Eye-tracker attention patterns significantly improved a student model's ability to capture self-explanation versus a time-based predictor](eye-tracking-improves-self-explanation-modeling.md) — related
