---
type: claim
title: Students who adopted GPT-4 showed an estimated positive exam-score benefit (LATE ∆=6.86pp, ES=0.40), not significant after correction
description: Students who adopted GPT-4 showed an estimated positive exam-score benefit (LATE ∆=6.86pp, ES=0.40), not significant after correction
id: gpt4-adopters-exam-score-late
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-20
evidence_strength: weak
newest_evidence: 2024
sources:
  - id: allen-nie-2024
    resource: "https://doi.org/10.31219/osf.io/qy8zd"
    title: "Allen Nie, Yash Chandak, Miroslav Suzara, Ali Malik, Juliette Woodrow, Matt Peng, Mehran Sahami, Emma Brunskill, and Chris Piech. (2024). The GPT Surprise: Offering Large Language Model Chat in a Massive Coding Class Reduced Engagement but Increased Adopters' Exam Performances. [doi:10.31219/osf.io/qy8zd](https://doi.org/10.31219/osf.io/qy8zd)"
    author: Allen Nie, Yash Chandak, Miroslav Suzara, Ali Malik, Juliette Woodrow, Matt Peng, Mehran Sahami, Emma Brunskill, and Chris Piech
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: allen-nie-2024-2
    resource: "https://doi.org/10.31219/osf.io/qy8zd"
    title: "Allen Nie, Yash Chandak, Miroslav Suzara, Ali Malik, Juliette Woodrow, Matt Peng, Mehran Sahami, Emma Brunskill, and Chris Piech. (2024). The GPT Surprise: Offering Large Language Model Chat in a Massive Coding Class Reduced Engagement but Increased Adopters' Exam Performances. [doi:10.31219/osf.io/qy8zd](https://doi.org/10.31219/osf.io/qy8zd)"
    author: Allen Nie, Yash Chandak, Miroslav Suzara, Ali Malik, Juliette Woodrow, Matt Peng, Mehran Sahami, Emma Brunskill, and Chris Piech
    q: 3
    i: 0
    kind: causal
    rigour: 2
---

# Students who adopted GPT-4 showed an estimated positive exam-score benefit (LATE ∆=6.86pp, ES=0.40), not significant after correction

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i0`–`i2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i2` The local average treatment effect on exam scores for adopters was +6.86 percentage points with effect size 0.40, not statistically significant after multiple-hypothesis adjustment. [→ Allen Nie 2024](#allen-nie-2024)
`q3 i0` The advertisement had little impact on exam scores for students who did not use GPT-4 (Cohen's d=0.03). [→ Allen Nie 2024 (2)](#allen-nie-2024-2)

## Evidence

### Allen Nie 2024

Allen Nie, Yash Chandak, Miroslav Suzara, Ali Malik, Juliette Woodrow, Matt Peng, Mehran Sahami, Emma Brunskill, and Chris Piech. (2024). The GPT Surprise: Offering Large Language Model Chat in a Massive Coding Class Reduced Engagement but Increased Adopters' Exam Performances. [doi:10.31219/osf.io/qy8zd](https://doi.org/10.31219/osf.io/qy8zd)

`q3 · i2` · `causal · r2`

Causal (LATE) estimation with cross-fitting and imputation for missing exam scores in the RCT, using the Bansak (2020) effect-size proposal for compliers. "The estimated LATE is positive, at∆=6.86" with ES=0.40; the ignoring-missingness estimate was smaller (∆=4.49, ES=0.23).

> "The estimated LATE is positive, at∆=6.86. Though the difference is not statistically significant after adjusting for multiple hypothesis testing (BCa 90%CI=[0.30, 14.13], ES=0.40), the estimated effect size is near medium3, at 0.40"

### Allen Nie 2024 (2)

Allen Nie, Yash Chandak, Miroslav Suzara, Ali Malik, Juliette Woodrow, Matt Peng, Mehran Sahami, Emma Brunskill, and Chris Piech. (2024). The GPT Surprise: Offering Large Language Model Chat in a Massive Coding Class Reduced Engagement but Increased Adopters' Exam Performances. [doi:10.31219/osf.io/qy8zd](https://doi.org/10.31219/osf.io/qy8zd)

`q3 · i0` · `causal · r2`

Hypothesis test comparing exam scores of control students versus experiment-group students who did not use GPT-4: "Cohen’sd=0.03", not significant, suggesting advertisement alone had little effect on scores for non-users.

> "the difference between the two groups is very small and not statistically significant when we ignore missingness (∆=0.54pp, SE=0.81, 90% CI=[-0.79, 1.87], Cohen’sd=0.03, P>.99, Unadjusted P=.504)"

## Discussion


## Related Claims
- [Among GPT-assisted students, proactive and critical engagement patterns are associated with higher exam scores while limited engagement shows little benefit relative to control](proactive-critical-ai-engagement-higher-exam-scores.md) — related
- [The instructor's own final exam showed the same direction of advantage on the intact randomized sample, with no difference on the pre-treatment midterm](instructor-final-confirms-tutor-advantage-direction.md) — related
- [Within individuals, adopting the Exam Playbook tracks better subsequent exam performance and dropping it tracks worse](exam-playbook-adopt-drop-intraindividual.md) — related
- [Only 14.2% of students offered the course GPT-4 interface chose to use it](low-gpt4-adoption-rate-14-percent.md) — related
- [GPT-4 advertisement also reduced week-6 homework completion, with section attendance showing a smaller, non-significant decrease](gpt4-advertisement-lowered-homework-completion.md) — related
- [Engagement remained a significant predictor of final exam scores after adjusting for prior performance, with an adjusted difference corresponding to Cohen's d of approximately 0.81](ancova-engagement-final-exam-adjusted.md) — related
- [Instructor-designed AI showed no statistically significant effect on student engagement measures](no-engagement-effect-instructor-ai.md) — related
