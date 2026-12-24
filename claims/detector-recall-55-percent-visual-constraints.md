---
type: claim
title: "A camera-based body-position detector found 11 of 20 teacher visits to student groups that a human coder identified in high school maths lessons, mostly missing visits where the teacher was out of the marked area, hidden or crouching"
description: "A camera-based body-position detector found 11 of 20 teacher visits to student groups that a human coder identified in high school maths lessons, mostly missing visits where the teacher was out of the marked area, hidden or crouching"
id: detector-recall-55-percent-visual-constraints
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: hur-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030"
    title: "Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D’Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030"
    author: "Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D’Angelo, C., & Bosch, N."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# A camera-based body-position detector found 11 of 20 teacher visits to student groups that a human coder identified in high school maths lessons, mostly missing visits where the teacher was out of the marked area, hidden or crouching

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Across three validation videos, the human coder identified 20 interactions and the detector found 11 (55%), and 7 of the 9 missed events involved a teacher standing outside the group's marked area, hidden from view, or crouching; the other 2 had no clear visual cause. [→ Hur 2026](#hur-2026)

## Evidence

### Hur 2026

Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D’Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030

`q1 · i?` · `design · r2`

Ground-truth validation using stratified random sampling of one full video per teacher, with one group per video and manual coding of teacher–group interactions of 10 seconds or more. This is a small check (20 interactions, three teachers) of how many real visits were found, not of how many detections were real. The authors describe the detector as a coarse proxy for the teacher being near the group. The detector performed well with clear visibility (5 of 7 events for Teacher 2) but "systematically filtered out specific types of interactions".

> "the human coder identified 20 distinct interactions for the chosen group, and the detector identified 11 (55%) of these events. We analyzed the 9 missed interactions, which revealed that the detector's performance was heavily dependent on visual constraints."

## Discussion


## Related Claims
- [Viewpoint-aware spatial reasoning is a persistent bottleneck with poor calibration of spatial uncertainty](viewpoint-aware-spatial-reasoning-bottleneck.md) — related
