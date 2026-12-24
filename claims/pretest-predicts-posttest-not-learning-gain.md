---
type: claim
title: "Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained"
description: "Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained"
id: pretest-predicts-posttest-not-learning-gain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: ye-mao-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    title: "Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318"
    author: Ye Mao, Chen Lin, Min Chi
    q: 1
    i: "?"
    kind: associational
    rigour: 1
---

# Students' pre-test scores correlated strongly with their post-test scores in two tutoring systems but showed no reliable correlation with how much they gained

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q1`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` In a physics tutor (169 students) and a probability tutor (475 students), pre-test and post-test scores were strongly correlated (r = 0.76 and r = 0.673), while no reliable correlation was detected between pre-test score and normalized learning gain (r = −0.04, p = 0.607; r = −0.02, p = 0.683). [→ Ye Mao 2018](#ye-mao-2018)

## Evidence

### Ye Mao 2018

Ye Mao, Chen Lin, Min Chi (2018). Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions. Journal of Educational Data Mining, Volume 10, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/318

`q1 · i?` · `associational · r1`

Correlational analysis over both datasets (Section 4.2) motivating learning-gain prediction: correlations of r = 0.76 and r = 0.673 for pre-post scores versus r = −0.04 and r = −0.02 for pretest and NLG, so students who scored high at the start did not detectably gain more or less from the tutor. The authors note that normalized gain behaves oddly for students with high pre-test scores, where a small drop gives a large negative value.

> "we found a signiﬁcant strong positive correlation between students’ pre- and post-test scores: r = 0.76 and p = 4.60 × 10−33 for Cordillera, and r = 0.673 and p = 6.04 × 10−46 for Pyrenees respectively; however, no strong correlation was found between students’ pretest and Normalized Learning Gain: r = −0.04 and p = 0.607 for Cordillera, and r = −0.02 and p = 0.683 for Pyrenees."

## Discussion

## Related Claims

- [Prior Knowledge Determines New Learning](prior-knowledge-determines-new-learning.md) — the general claim this finding bears on, with the studies behind it
- [Random measurement noise in pretest scores produces a negative contribution to the correlation between normalized gain and pretest score](measurement-noise-negative-gain-pretest-correlation.md) — related
- [Pre-instruction LCTSR scores correlate with normalized learning gains, most strongly for theoretical content (TUG-K r=0.59) and more weakly for descriptive content (DIRECT r=0.50)](lctsr-prescore-correlates-content-gains-theoretical-strongest.md) — reports the opposite
- [When the γ-process (associative interaction of correct and incorrect knowledge) is considered, the normalized gain correlates positively with pretest score](gamma-process-positive-gain-pretest-correlation.md) — reports the opposite
- [High-ability students' learning behaves as a dominant α-process even at low pretest scores, while average-ability students show more γ-process behavior](high-ability-alpha-dominant-low-pretest.md) — related
- [Hake's survey found interactive-engagement courses achieved average normalized gains about two standard deviations greater than traditional courses, with overall gain–pretest correlation of +0.02](hake-ie-gains-two-sd-greater.md) — related
- [Under a dominant α-process, the normalized gain contains no pretest-score term and is uncorrelated with pretest score if α is uncorrelated with pretest score](normalized-gain-pretest-uncorrelated-alpha-process.md) — related
- [All training policies narrowed the prior-knowledge achievement gap from pretest to posttest, with BKT achieving the largest reduction (77.1%)](bkt-largest-achievement-gap-reduction.md) — related
- [Procedural prior knowledge predicted conceptual post-test skill, but conceptual prior knowledge did not predict procedural post-test skill](procedural-prior-predicts-conceptual-post.md) — related
- [Writing proficiency and digital critical thinking were strongly associated, and the association strengthened from pretest to posttest](writing-dcts-co-development-correlations.md) — related
- [AI-PBL students achieve high normalized learning gains (g = 0.73) in computational thinking and academic achievement while control students record low gains (g ≤ 0.20)](ai-pbl-high-ngain-versus-control-low.md) — related
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](bkt-best-post-test-prediction-intervention-tutors.md) — related
- [Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them](bkt-sk-early-posttest-prediction-50-percent.md) — related
- [A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did](lstm-best-learning-gain-prediction.md) — related
- [An LSTM model identified low-gain students from the first 70% of their tutoring steps about as well as from all of them](lstm-early-qlg-prediction-70-percent.md) — related
