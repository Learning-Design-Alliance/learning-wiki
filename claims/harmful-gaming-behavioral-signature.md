---
type: claim
title: Harmful gaming is behaviorally characterized by repeated errors on a specific problem step, rapid actions after errors, and clustered help requests on steps the student likely knows
description: Harmful gaming is behaviorally characterized by repeated errors on a specific problem step, rapid actions after errors, and clustered help requests on steps the student likely knows
id: harmful-gaming-behavioral-signature
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2007
sources:
  - id: baker-et-al-2007
    resource: "https://doi.org/10.1007/s11257-007-9045-6"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: baker-et-al-2007-2
    resource: "https://doi.org/10.1007/s11257-007-9045-6"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 3
  - id: baker-et-al-2007-3
    resource: "https://doi.org/10.1007/s11257-007-9045-6"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Harmful gaming is behaviorally characterized by repeated errors on a specific problem step, rapid actions after errors, and clustered help requests on steps the student likely knows

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · associational `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In the detector trained on all four lessons, harmful gaming is associated with consistently making many errors on a specific problem step across problems. [→ Baker et al. 2007](#baker-et-al-2007)
`q2 i?` Quick actions count as evidence of gaming only when the student has already made an error on the current step. [→ Baker et al. 2007 (2)](#baker-et-al-2007-2)
`q2 i?` Requesting help on several steps in short succession is considered gaming once the student has a high probability of knowing at least some steps. [→ Baker et al. 2007 (3)](#baker-et-al-2007-3)

## Evidence

### Baker et al. 2007

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `associational · r2`

Behavioral analysis of the detector trained on all four tutor lessons: its parameters indicate "harmful gaming is associated with consistently making many errors on a specific problem step, across problems" (Feature GH1).

> "In the detector’s characterization of harmful gaming, harmful gaming is associated with consistently making many errors on a specific problem step, across problems (Feature GH1 in Table 4)."

### Baker et al. 2007 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `design · r3`

Same behavioral analysis of the four-lesson detector parameters: the time relationship is complex, with "quick actions" counting as gaming evidence "only if the student has already made an error on the current step" (Feature GH5).

> "Quick actions are evidence of gaming, but only if the student has already made an error on the current step (Feature GH5)."

### Baker et al. 2007 (3)

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `associational · r2`

Same behavioral analysis: specific help-use patterns are associated with harmful gaming, with "requesting help on several steps in short succession" treated as gaming once probability of knowing is high (Feature GH4).

> "requesting help on several steps in short succession is considered gaming, once the student has achieved a high probability of knowing at least some steps (i.e. once the student has completed at least a couple of problems) (Feature GH4)."

## Discussion


## Related Claims
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — related
- [Automated gaming-the-system detectors built with XGBoost reliably recognize gaming in both problem-solving and self-explanation steps](xgboost-gaming-detectors-decimal-point.md) — related
