---
type: claim
title: "In simulated data with skills practised in blocks, a knowledge-tracing model given problem features recovered nearly all of five skills, but only half or less of what was possible with 25 or 50"
description: "In simulated data with skills practised in blocks, a knowledge-tracing model given problem features recovered nearly all of five skills, but only half or less of what was possible with 25 or 50"
id: skill-discovery-partially-recovers-true-kc-assignments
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

# In simulated data with skills practised in blocks, a knowledge-tracing model given problem features recovered nearly all of five skills, but only half or less of what was possible with 25 or 50

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In simulated student data practised in blocks, a model using problem features and a setting that favours blocked skills recovered almost all of 5 true skills, about half of the possible maximum with 25, and about a third with 50; with interleaved practice, the version without that setting recovered about half of the possible maximum when there were fewer than 50 skills. [→ Khajah 2024](#khajah-2024)

## Evidence

### Khajah 2024

Khajah, M. M. (2024). Supercharging BKT with Multidimensional Generalizable IRT and Skill Discovery. Journal of Educational Data Mining, 16(1). https://eric.ed.gov/?id=EJ1430505

`q2 · i?` · `design · r2`

Simulated answers from 100 students on 5, 25 or 50 skills with 10 problems each, where the true skill of every problem was known; the model could use at most 20 skills, which limits what could be recovered. With neither problem features nor the blocking setting, its groupings of blocked data were as far from the truth as shuffling 60-70% of the assignments. The blocking setting hurt when practice was interleaved. In simulations copying the problem order of three real datasets, the feature-based model predicted answers almost as well as the true model, but simple clustering of the problem features was better at recovering the true skills on two of the three. No real students were involved.

> "In synthetic experiments, the skill discovery model can partially recover the true generating problem-KC assignment matrix while achieving high accuracy, even in some cases where the true KCs are structured unfavorably (interleaving sequences)."

## Discussion


## Related Claims
- [In one small equation-solving dataset, a knowledge-tracing model that worked out the skills from problem text predicted answers as well as one using expert-assigned skills](skill-discovery-matches-expert-skills-fewer-kcs.md) — related
- [Synthetic-data experiments validate SPARFA factor estimation and benchmark against the K-SVD+ dictionary-learning baseline](sparfa-synthetic-validation-ksvd-benchmark.md) — related
