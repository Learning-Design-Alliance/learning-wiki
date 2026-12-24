---
type: claim
title: "In one small equation-solving dataset, a knowledge-tracing model that worked out the skills from problem text predicted answers as well as one using expert-assigned skills"
description: "In one small equation-solving dataset, a knowledge-tracing model that worked out the skills from problem text predicted answers as well as one using expert-assigned skills"
id: skill-discovery-matches-expert-skills-fewer-kcs
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-27
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: khajah-2024
    resource: "https://eric.ed.gov/?id=EJ1430505"
    title: "Khajah, M. M. (2024). Supercharging BKT with Multidimensional Generalizable IRT and Skill Discovery. Journal of Educational Data Mining, 16(1). https://eric.ed.gov/?id=EJ1430505"
    author: Khajah, M. M.
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In one small equation-solving dataset, a knowledge-tracing model that worked out the skills from problem text predicted answers as well as one using expert-assigned skills

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In data from 22 students solving equations, a Bayesian knowledge tracing (BKT) model that grouped problems into skills from their text predicted answers about as well as BKT with expert-assigned skills, and used 15 skills where the experts had listed 114. [→ Khajah 2024](#khajah-2024)

## Evidence

### Khajah 2024

Khajah, M. M. (2024). Supercharging BKT with Multidimensional Generalizable IRT and Skill Discovery. Journal of Educational Data Mining, 16(1). https://eric.ed.gov/?id=EJ1430505

`q2 · i?` · `design · r2`

Existing tutor data from the control condition of a 2007 equation-solving study (22 students, 1,193 problem steps), scored by AUC-ROC in five-fold cross-validation on students new to the model; the scores appear only in a figure and no significance test is reported. Equations were first cleaned (numbers replaced by letters), and without that step accuracy dropped noticeably. Grouping problems by text similarity first and fitting the model afterwards did slightly worse. Some discovered skills were hard to name, and two of the four most used had an estimated learning rate near zero (0.004), so matching prediction does not show that the skills are ones to teach by.

> "On a real dataset where problem content is available, the skill discovery model matches BKT with expert-provided skills, despite using fewer KCs."

## Discussion


## Related Claims
- [In simulated data with skills practised in blocks, a knowledge-tracing model given problem features recovered nearly all of five skills, but only half or less of what was possible with 25 or 50](skill-discovery-partially-recovers-true-kc-assignments.md) — related
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — a broader claim this one bears on
