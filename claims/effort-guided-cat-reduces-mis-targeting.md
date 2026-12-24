---
type: claim
title: "In simulation, an adaptive test that ignored rapid guesses when choosing the next item gave modestly smaller standard errors than one that only left them out of the final score, and much smaller ones in the most extreme cases"
description: "In simulation, an adaptive test that ignored rapid guesses when choosing the next item gave modestly smaller standard errors than one that only left them out of the final score, and much smaller ones in the most extreme cases"
id: effort-guided-cat-reduces-mis-targeting
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2015
recheck_by: 2018
sources:
  - id: wise-2015
    resource: "https://www.nwea.org/research/publication/modeling-student-test-taking-motivation-in-the-context-of-an-adaptive-achievement-test-paper/"
    title: "Wise, S. L., & Kingsbury, G. G. (2015). Modeling Student Test-Taking Motivation in the Context of an Adaptive Achievement Test. Paper presented at the annual meeting of the National Council on Measurement in Education, Chicago. https://www.nwea.org/research/publication/modeling-student-test-taking-motivation-in-the-context-of-an-adaptive-achievement-test-paper/"
    author: "Wise, S. L., & Kingsbury, G. G."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In simulation, an adaptive test that ignored rapid guesses when choosing the next item gave modestly smaller standard errors than one that only left them out of the final score, and much smaller ones in the most extreme cases

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2018**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In simulation, an adaptive test that left its running estimate unchanged after each rapid guess (EG-CAT) had modestly lower mean standard errors than one that only excluded rapid guesses from the final score (EM-CAT): 4.90 against 5.37 RIT points for simulated test takers who rapid-guessed more than half the items, and 2.98 against 3.00 for those who guessed 10% or fewer. In three extreme cases where fewer than 20% of responses were effortful, EM-CAT standard errors of 37, 40, and 56 RIT points fell to 11, 13, and 14 under the EG-CAT. [→ Wise 2015](#wise-2015)

## Evidence

### Wise 2015

Wise, S. L., & Kingsbury, G. G. (2015). Modeling Student Test-Taking Motivation in the Context of an Adaptive Achievement Test. Paper presented at the annual meeting of the National Council on Measurement in Education, Chicago. https://www.nwea.org/research/publication/modeling-student-test-taking-motivation-in-the-context-of-an-adaptive-achievement-test-paper/

`q2 · i?` · `design · r2`

Simulation with 51,764 simulated test takers per test, half of them given rapid-guessing patterns copied from real students, comparing EM-CAT and EG-CAT, the latter keeping the provisional achievement estimate unchanged after each rapid guess and using effort-moderated scoring. Both scored without the rapid guesses, and both had negligible bias. The article reports the EG-CAT's lower standard errors reflect reduced vulnerability to mis-targeting for unmotivated students who re-engage.

> "under the EM-CAT condition three cases with RTE less than .20 were found to exhibit very large standard errors of 37, 40, and 56 RIT points, respectively—indicating severe mis-targeting. For these same cases, under the EG-CAT the respective standard errors were 11, 13, and 14 RIT points."

## Discussion


## Related Claims
- [CATs can have important advantages over conventional tests in identifying instances when examinees exhibit low effort](cats-advantage-identifying-low-effort.md) — related
- [A proposed effort-guided adaptive test alleviates item difficulty mistargeting caused by unmotivated test taking, as shown by simulation](effort-guided-adaptive-test-alleviates-mistargeting.md) — possibly the same claim (merge candidate)
- [In simulation, leaving rapid guesses out of adaptive-test scores removed nearly all the bias they caused, at the cost of larger standard errors](effort-moderated-cat-negligible-bias-simulation.md) — related
- [Effort-moderated scoring yields more accurate scores than traditional scoring on an adaptive achievement test](effort-moderated-scoring-more-accurate-than-traditional.md) — related
- [Rapid-guessing behavior on an adaptive achievement test is inconsistent with most proposed models of unmotivated test taking except the effort-moderated model](rapid-guessing-inconsistent-with-unmotivated-models-except-effort-moderated.md) — related
- [RTE provides an assessment of test-taking effort down to the level of individual item responses](rte-assesses-effort-at-item-response-level.md) — related
- [On a low-stakes adaptive maths test, scores that left out rapid guesses fitted students' answers better than traditional scores, and the two scores differed more the more a student guessed](effort-moderated-scoring-more-accurate-better-fit.md) — related
