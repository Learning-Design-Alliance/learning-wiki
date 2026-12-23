---
type: claim
title: "Log analysis showed only 42.7% of virtual patient answers were correctly allocated, with system errors dominating (75%)"
description: "Log analysis showed only 42.7% of virtual patient answers were correctly allocated, with system errors dominating (75%)"
id: vr-speech-recognition-error-analysis
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-05
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: graf-linda-2026
    resource: "https://doi.org/10.1186/s12909-026-08760-4"
    title: "Graf Linda, Golz Vera, Prehn Sophia, Masuch Maic, Gradl-Dietsch Gertraud. (2026). Virtual vs. standardized patients - a preliminary comparison of advantages and disadvantages of a VR and a conventional learning unit for medical students in child and adolescent psychiatry. BMC Medical Education. https://doi.org/10.1186/s12909-026-08760-4"
    author: Graf Linda, Golz Vera, Prehn Sophia, Masuch Maic, Gradl-Dietsch Gertraud
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: graf-linda-2026-2
    resource: "https://doi.org/10.1186/s12909-026-08760-4"
    title: "Graf Linda, Golz Vera, Prehn Sophia, Masuch Maic, Gradl-Dietsch Gertraud. (2026). Virtual vs. standardized patients - a preliminary comparison of advantages and disadvantages of a VR and a conventional learning unit for medical students in child and adolescent psychiatry. BMC Medical Education. https://doi.org/10.1186/s12909-026-08760-4"
    author: Graf Linda, Golz Vera, Prehn Sophia, Masuch Maic, Gradl-Dietsch Gertraud
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Log analysis showed only 42.7% of virtual patient answers were correctly allocated, with system errors dominating (75%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Of 1,037 answers tracked in interaction logs, 42.7% were correctly allocated and 57.3% were errors; 75% of errors were system errors and 24.6% concept errors. [→ Graf Linda 2026](#graf-linda-2026)
`q2 i?` The largest share of system errors (37.1%) came from short utterances such as acknowledgments being misinterpreted as new questions. [→ Graf Linda 2026 (2)](#graf-linda-2026-2)

## Evidence

### Graf Linda 2026

Graf Linda, Golz Vera, Prehn Sophia, Masuch Maic, Gradl-Dietsch Gertraud. (2026). Virtual vs. standardized patients - a preliminary comparison of advantages and disadvantages of a VR and a conventional learning unit for medical students in child and adolescent psychiatry. BMC Medical Education. https://doi.org/10.1186/s12909-026-08760-4

`q2 · i?` · `causal · r2`

Objective log-file analysis of VR conversations for 14 participants tracked by interaction logs, distinguishing concept errors (no predefined answer) from system errors (wrong allocation by wit.ai).

> "The analysis of the interaction logs (Table 4) resulted in a total amount of (42.7%) correct allocated answers of the virtual patients, and 57.3% errors by a total amount of 1037 answers to the participants questions."

### Graf Linda 2026 (2)

Graf Linda, Golz Vera, Prehn Sophia, Masuch Maic, Gradl-Dietsch Gertraud. (2026). Virtual vs. standardized patients - a preliminary comparison of advantages and disadvantages of a VR and a conventional learning unit for medical students in child and adolescent psychiatry. BMC Medical Education. https://doi.org/10.1186/s12909-026-08760-4

`q2 · i?` · `causal · r2`

Specification of system errors into four types in the log analysis; other causes were wording deviating from pre-formulated alternatives (24.2%), input interpreted too early (16.3%), and speech directed at the experimenter (12.5%).

> "Table 5 shows that most errors (37.1%) occurred because the system misinterpreted short utterances such as "Ehm" or "ok" - intended merely as acknowledgments - as new questions addressed to the virtual patient."

## Discussion


## Related Claims
- [Students given POED two-tier diagnostic feedback read supplementary materials after incorrect answers and then answered correctly, while POEE students tended to retry and repeat errors](poed-diagnostic-feedback-drives-supplementary-material-use.md) — related
- [The voice recognition system in the VR module was highly accurate, with incorrect NLP interpretations affecting under 2% of scoring modifications](vr-voice-recognition-high-accuracy.md) — related
- [Occupational therapy students taught with an AR-based virtual patient app had higher odds of answering diagnostic questions correctly than lecture-taught students at another university (OR 3.75)](vpar-intervention-beats-lecture-nerve-diagnosis.md) — related
