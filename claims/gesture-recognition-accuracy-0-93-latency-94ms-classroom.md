---
type: claim
title: "A gesture recognition model for controlling presentations was reported at 0.93 accuracy and about 94 ms latency in classroom use, though its printed accuracy figures are inconsistent"
description: "A gesture recognition model for controlling presentations was reported at 0.93 accuracy and about 94 ms latency in classroom use, though its printed accuracy figures are inconsistent"
id: gesture-recognition-accuracy-0-93-latency-94ms-classroom
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: samash-g-2026
    resource: "https://doi.org/10.3389/feduc.2026.1866375"
    title: "Samash G, Azimbayeva Z, Kurymbay S, Ubaydova V and Torakulova B (2026). Gesture-controlled presentation systems in STEM education: associations with student participation and classroom interaction. Front. Educ. 11:1866375. https://doi.org/10.3389/feduc.2026.1866375"
    author: Samash G, Azimbayeva Z, Kurymbay S, Ubaydova V and Torakulova B
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# A gesture recognition model for controlling presentations was reported at 0.93 accuracy and about 94 ms latency in classroom use, though its printed accuracy figures are inconsistent

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The gesture recognition model reached overall classification accuracy of 0.93 with macro-averaged and weighted F1-scores of 0.93, precision and recall of 0.99, and average recognition latency of approximately 94 ms enabling real-time presentation control. [→ Samash G 2026](#samash-g-2026)

## Evidence

### Samash G 2026

Samash G, Azimbayeva Z, Kurymbay S, Ubaydova V and Torakulova B (2026). Gesture-controlled presentation systems in STEM education: associations with student participation and classroom interaction. Front. Educ. 11:1866375. https://doi.org/10.3389/feduc.2026.1866375

`q2 · i?` · `causal · r1`

Technical evaluation of the gesture recognition model during classroom implementation using standard classification metrics and a confusion matrix (Table 5). "Recognition errors occurred primarily between visually similar gestures and did not interrupt classroom presentations. The average gesture recognition latency was approximately 94 ms". Per-class metrics ranged 0.97 to 1.00 (Figure 2), which does not fit an overall accuracy of 0.93, so the accuracy figure is uncertain.

> "The overall classification accuracy reached 0.93, with both macro-averaged and weighted F1-scores of 0.93."

## Discussion
Problems in the article itself, found on checking this page against it: Printed statistics are inconsistent: overall accuracy 0.93 cannot hold with precision and recall of 0.99 and per-class values of 0.97-1.00; the text's 30-37 point rise is 32-34 in Table 3; and the chi-square values do not follow from the printed percentages with n = 42 (for example 45% to 48% gives about 0.08, printed 0.32).

## Related Claims
- [Gesture-controlled presentation control was associated with statistically significant increases in students' high-participation levels in STEM lessons, while control-group participation showed no significant change](gesture-presentation-control-higher-student-participation-stem.md) — related
- [Gesture-based presentation control was associated with more continuous interaction with presentation materials, more student-initiated actions, and smoother instructional flow than conventional input-device control](gesture-control-continuous-interaction-smoother-presentation-flow.md) — related
