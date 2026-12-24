---
type: claim
title: "Course-platform activity in the first eight weeks predicted, with moderate accuracy, which of 52 students would later show repeated prohibited behaviour in the final exam"
description: "Course-platform activity in the first eight weeks predicted, with moderate accuracy, which of 52 students would later show repeated prohibited behaviour in the final exam"
id: lms-traces-predict-ai-assisted-cheating-risk
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: akçapınar-2026
    resource: "https://doi.org/10.48550/arXiv.2609.37280"
    title: "Akçapınar, G. (2026). Early Prediction of AI-Assisted Cheating Risk in Online Exams Through Learning Analytics. arXiv:2609.37280. https://doi.org/10.48550/arXiv.2609.37280"
    author: Akçapınar, G.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Course-platform activity in the first eight weeks predicted, with moderate accuracy, which of 52 students would later show repeated prohibited behaviour in the final exam

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Activity logs from the first eight weeks predicted who would be labelled at risk of AI-assisted cheating from final-exam behaviour, with an AUC of 0.763 and accuracy of 73.1% for the best model, against 55.8% from always guessing the larger group. At a 0.50 threshold it caught 14 of 23 at-risk students and cleared 24 of 29 others; at 0.30 it caught 21 of 23 but wrongly flagged almost half of the others (specificity 51.7%). [→ Akçapınar 2026](#akcapnar-2026)

## Evidence

### Akçapınar 2026

Akçapınar, G. (2026). Early Prediction of AI-Assisted Cheating Risk in Online Exams Through Learning Analytics. arXiv:2609.37280. https://doi.org/10.48550/arXiv.2609.37280

`q2 · i?` · `associational · r2`

LOOCV evaluation (52 folds, fold-specific preprocessing and Mann-Whitney U feature selection) of four classifiers on 27 candidate LMS features from 52 first-year undergraduates. "Logistic Regression achieved the highest AUC and Balanced Accuracy (0.763 and 0.718, respectively)"; raw Accuracy was 0.731 versus a majority-class baseline of 0.558. The label was repeated copying, right-clicking or leaving the exam window on at least 5 of 25 questions, not confirmed cheating or AI use. No confidence intervals are printed, and the author limits use to low-stakes support with human review, not discipline.

> "Logistic Regression achieved the highest AUC and Balanced Accuracy (0.763 and 0.718, respectively). Naive Bayes produced a similar AUC of 0.760, whereas Random Forest and Gradient Boosting performed less well."

## Discussion


## Related Claims
- [In one proctored computer-based exam, students who repeatedly copied text, right-clicked or left the exam window were more often high scorers than other students](high-risk-students-high-final-scores.md) — related
- [Students who later showed repeated prohibited behaviour in an exam had viewed less course material, submitted fewer assignments and watched videos on fewer days early in the semester](stable-lms-features-lower-in-high-risk-group.md) — a narrower finding that bears on this claim
- [Predictive models trained on one semester's offering of a course identified at-risk students in the subsequent semester with high prediction accuracy](cross-semester-at-risk-prediction-high-accuracy.md) — related
- [Random-forest models trained on a prior semester showed significantly lower AUC when tested on a new semester's data without retraining](cross-semester-auc-decline-without-retraining.md) — related
- [In-class chat engagement significantly predicts higher test scores in MAIC courses](chat-engagement-predicts-test-scores.md) — related
- [Cheating tendency significantly predicts AI-assisted academic dishonesty, and the association is stronger at higher levels of AI use](cheating-tendency-predicts-ai-dishonesty-moderated-by-ai-use.md) — related
- [For activity-defined engagement prediction in DTA logs, the activity-only Baseline remained strongest, and permutation importance was dominated by activity indicators](activity-baseline-strongest-engagement-prediction.md) — related
