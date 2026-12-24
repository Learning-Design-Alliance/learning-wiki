---
type: claim
title: "Tenth graders were less often right when working back from an area to a circle's radius or a square's side, which needs a square root, than when finding the area"
description: "Tenth graders were less often right when working back from an area to a circle's radius or a square's side, which needs a square root, than when finding the area"
id: square-root-difficulty-generalizes-novel-dataset
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-02
evidence_strength: moderate
newest_evidence: 2017
sources:
  - id: liu-and-koedinger-2017
    resource: "https://eric.ed.gov/?id=EJ1155896"
    title: "Liu, R., & Koedinger, K. R. (2017). Closing the loop: Automated data-driven cognitive model discoveries lead to improved instruction and learning gains. Journal of Educational Data Mining, 9(1). https://eric.ed.gov/?id=EJ1155896"
    author: "Liu, R., & Koedinger, K. R."
    q: 1
    i: "?"
    kind: associational
    rigour: 2
---

# Tenth graders were less often right when working back from an area to a circle's radius or a square's side, which needs a square root, than when finding the area

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` First attempts were right more often when finding the area than when working back from it, for circles (0.89 against 0.72) and squares (0.86 against 0.59); except for rectangles, shapes whose backward step needs no square root did not show this gap. [→ Liu and Koedinger 2017](#liu-and-koedinger-2017)

## Evidence

### Liu and Koedinger 2017

Liu, R., & Koedinger, K. R. (2017). Closing the loop: Automated data-driven cognitive model discoveries lead to improved instruction and learning gains. Journal of Educational Data Mining, 9(1). https://eric.ed.gov/?id=EJ1155896

`q1 · i?` · `associational · r2`

Exploratory log analysis of the Motivation for Learning HS Geometry 2012 dataset (Dataset #748), from 82 tenth-grade students with 72,404 problem steps. The article reports that except for rectangle area items, forward-backward differences were "specific to cases where the backward calculations required the application of a square root" (Figure 1). No significance test is printed for these gaps. A skill model that split forward and backward items only for circles and squares also predicted answers best by BIC and cross-validation (item-stratified RMSE 0.28087, against 0.28208 with no split and 0.28104 with every shape split), though the differences were small and AIC favoured splitting every shape.

> "An exploratory analysis of the 2012 dataset reveals a substantially higher proportion of correct first attempts at forward circle (0.89) and square (0.86) area items than backward circle (0.72) and square area (0.59) items, respectively."

## Discussion


## Related Claims
- [The redesigned condition completed more backward circle and square area items while the control completed more forward items, a significant condition-by-item-type interaction](condition-item-type-practice-interaction.md) — a narrower finding that bears on this claim
- [A geometry tutor redesigned around the square-root step raised post-test scores on problems needing a square root, while no reliable difference was detected on the other problems](gains-driven-by-square-root-items.md) — related
- [LFA discovered that backward application of the circle area formula is a distinct, harder skill with no transfer from forward application](lfa-circle-area-backward-separate-skill.md) — related
- [Backward reasoning problems are significantly more difficult than forward reasoning problems on cross product direction questions](backward-reasoning-harder-than-forward-cross-product.md) — possibly the same claim (merge candidate)
- [High school students randomly assigned to a geometry tutor that tracked, hinted at and scaffolded a hidden square-root skill separately scored higher on the post-test than students using a control tutor without these changes (d = 0.47)](redesigned-tutor-significant-posttest-gains.md) — related
