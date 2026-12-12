---
type: claim
title: "LFA parameter estimates identify over-taught and under-taught skills: Parallelogram-side is over-practiced while Trapezoid-height and CMsegment are under-practiced"
description: "LFA parameter estimates identify over-taught and under-taught skills: Parallelogram-side is over-practiced while Trapezoid-height and CMsegment are under-practiced"
id: lfa-identifies-over-and-under-taught-skills
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-12
evidence_strength: moderate
newest_evidence: 2006
recheck_by: 2009
sources:
  - id: cen-2006
    resource: "https://doi.org/10.1007/11774303_17"
    title: "Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17"
    author: Cen, H., Koedinger, K., Junker, B.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: cen-2006-2
    resource: "https://doi.org/10.1007/11774303_17"
    title: "Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17"
    author: Cen, H., Koedinger, K., Junker, B.
    q: 2
    i: "?"
    kind: associational
    rigour: 1
  - id: cen-2006-3
    resource: "https://doi.org/10.1007/11774303_17"
    title: "Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17"
    author: Cen, H., Koedinger, K., Junker, B.
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# LFA parameter estimates identify over-taught and under-taught skills: Parallelogram-side is over-practiced while Trapezoid-height and CMsegment are under-practiced

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · associational `r1`–`r2` · `q2`
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2009**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Parallelogram-side has a high intercept (2.06), a low slope (-.01), initial success probability .94 and 14.9 average practices per student, so reducing its practice should save time without compromising performance. [→ Cen 2006](#cen-2006)
`q2 i?` Trapezoid-height has a low intercept (-1.55), a positive slope (.27), initial success probability .29 and 4.2 average practices, with final success probability .69 far from mastery, so more practice is needed. [→ Cen 2006 (2)](#cen-2006-2)
`q2 i?` After the Compose-by-multiplication split, CMsegment has final probability only .60 with less than 2 average practices, so knowledge tracing under the original model may release students before they master CMsegment. [→ Cen 2006 (3)](#cen-2006-3)

## Evidence

### Cen 2006

Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17

`q2 · i?` · `associational · r2`

Section 5.4 combines the three experiments' parameter estimates to flag over-taught rules: Parallelogram-side shows 'a high intercept (2.06) and a low slope (-.01)' with 'the average number of practices per student is 14.9'.

> "Parallelogram-side has a high intercept (2.06) and a low slope (-.01). Its initial success probability is .94 and the average number of practices per student is 14.9."

### Cen 2006 (2)

Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17

`q2 · i?` · `associational · r1`

Same Section 5.4 analysis flags under-taught rules: Trapezoid-height has 'a low intercept (-1.55), and a positive slope (.27)' and 'The final success probability is .69, far away from the level of mastery'.

> "Trapezoid-height has a low intercept (-1.55), and a positive slope (.27). Its initial success probability is .29 and the average number of practices per student is 4.2. The final success probability is .69, far away from the level of mastery."

### Cen 2006 (3)

Cen, H., Koedinger, K., Junker, B. (2006). Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement. In: ITS 2006, LNCS 4053, pp. 164–175, Springer-Verlag Berlin Heidelberg. https://doi.org/10.1007/11774303_17

`q2 · i?` · `associational · r2`

Table 9 statistics of Compose-by-multiplication before and after split show 'CMsegment has final probability only .60 and an average amount of practice less than 2', so students may appear to have mastered the original rule without enough practice on the second split rule.

> "CMarea does well with final probability .96. But CMsegment has final probability only .60 and an average amount of practice less than 2."

## Discussion


## Related Claims
- [Splitting Compose-by-multiplication by geometric quantity reveals a hidden knowledge component: CMsegment starts at .32 success probability while CMarea ends at .96](cm-segment-blip-hidden-knowledge-component.md) — related
- [LFA identifies over-taught and under-taught skills, and split skills can hide under-practiced subskills such as CMsegment](lfa-identifies-overtaught-undertught-skills.md) — possibly the same claim (merge candidate)
- [LFA detects hidden knowledge components as learning-curve blips without visual inspection, as in the Compose-by-multiplication split](lfa-detects-hidden-blip-cm-split.md) — related
- [LFA analysis of 1997 Cognitive Tutor log data identified over-practiced easy KCs and under-practiced difficult KCs](lfa-identified-over-and-under-practiced-kcs.md) — related
- [Fitting the extended power-law logistic model yields per-skill initial difficulty and learning rates, with Pentagon-area hardest and Parallelogram-area easiest](lfa-skill-difficulty-learning-rates.md) — related
- [Fitting the LFA logistic model to Geometry Tutor log data estimates each skill's initial difficulty and learning rate, with Pentagon-area hardest yet fastest-learning](lfa-baseline-skill-difficulty-learning-rates.md) — related
