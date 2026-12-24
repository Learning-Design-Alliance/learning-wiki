---
type: claim
title: "A hint model that averages similar past students' work predicted capable students' next step better than using the single closest solution, but its hints did not reliably match tutors' hints better"
description: "A hint model that averages similar past students' work predicted capable students' next step better than using the single closest solution, but its hints did not reliably match tutors' hints better"
id: chf-predicts-capable-student-edits-more-accurately
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: benjamin-paaßen-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/158"
    title: "Paaßen, B., Hammer, B., Price, T. W., Barnes, T., Gross, S., & Pinkwart, N. (2018). The Continuous Hint Factory - Providing Hints in Vast and Sparsely Populated Edit Distance Spaces. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/158"
    author: "Paaßen, B., Hammer, B., Price, T. W., Barnes, T., Gross, S., & Pinkwart, N."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A hint model that averages similar past students' work predicted capable students' next step better than using the single closest solution, but its hints did not reliably match tutors' hints better

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In a programming task and a UML diagram task, the Continuous Hint Factory's (CHF) prediction model had lower next-step error than all three baselines (p < .01); on the UML task the closest correct solution predicted students' final state better, and the CHF's hints were not reliably better than two existing hint policies. [→ Benjamin Paaßen 2018](#benjamin-paaen-2018)

## Evidence

### Benjamin Paaßen 2018

Paaßen, B., Hammer, B., Price, T. W., Barnes, T., Gross, S., & Pinkwart, N. (2018). The Continuous Hint Factory - Providing Hints in Vast and Sparsely Populated Edit Distance Spaces. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/158

`q2 · i?` · `design · r2`

The model was tested by leave-one-out cross-validation on 47 traces from students who met at least eight of nine objectives in a Snap guessing-game task (US non-computer-science undergraduates) and on correct solution traces for a UML binary-adder diagram (German computer science students). Next-step error (RMSE, lower is better) was 16.6 for the model on Snap, against 17.5 for predicting no change, 23.7 for the successor of the closest past state and 26.7 for the closest correct solution; on UML it was 3.18 against 5.27, 7.89 and 25.50 (all p < .01, Bonferroni-corrected Wilcoxon tests). For the student's final state the model was best on Snap (37.8), but on UML the closest correct solution was better (19.9 against 27.8, p < .001). Hints were compared with those of three human tutors on the UML task only: mean rated quality was 0.590 for the CHF, 0.569 and 0.557 for two existing policies (no significant difference), 0.360 for a random policy (p < .01) and 0.994 for the best tutor hint (p < .001). Effects of the hints on learning were not tested.

> "In our experimental evaluation, we demonstrate that the Continuous Hint Factory can predict more accurately what capable students would do compared to existing prediction schemes on two learning tasks, especially in an open-ended programming task"

## Discussion


## Related Claims
- [In two computing tasks, more than 80% of the distinct states students' work passed through were visited only once, leaving too little data for hints based on how often past students took a step](programming-state-sparsity-states-visited-once.md) — related
- [Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a pilot showed students solved more logic proofs with hints](hint-factory-mdp-hints-effective.md) — related
