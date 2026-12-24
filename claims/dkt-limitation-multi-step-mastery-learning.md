---
type: claim
title: "In a simulated-student test, a tutor using Deep Knowledge Tracing to decide mastery kept treating skills in multi-step problems as unmastered and assigned nearly every problem of one type"
description: "In a simulated-student test, a tutor using Deep Knowledge Tracing to decide mastery kept treating skills in multi-step problems as unmastered and assigned nearly every problem of one type"
id: dkt-limitation-multi-step-mastery-learning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2021
source_checked: 2026-12-24
recheck_by: 2024
sources:
  - id: dkt-1
    resource: "https://eric.ed.gov/?id=ED615518"
    title: "Zhang, Q., & MacLellan, C. J. (2021). Going Online: A simulated student approach for evaluating knowledge tracing in the context of mastery learning. Proceedings of The 14th International Conference on Educational Data Mining (EDM 2021), 331-337. https://eric.ed.gov/?id=ED615518"
    author: "Zhang, Q., & MacLellan, C. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In a simulated-student test, a tutor using Deep Knowledge Tracing to decide mastery kept treating skills in multi-step problems as unmastered and assigned nearly every problem of one type

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2021 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When Deep Knowledge Tracing (DKT) predictions were read between problems, skills that cannot be applied on a problem's first step were predicted at near 0% correct, so the tutor treated them as unmastered and gave simulated students about 78 of 80 problems of one type. [→ dkt-1](#dkt-1)

## Evidence

### dkt-1

Zhang, Q., & MacLellan, C. J. (2021). Going Online: A simulated student approach for evaluating knowledge tracing in the context of mastery learning. Proceedings of The 14th International Conference on Educational Data Mining (EDM 2021), 331-337. https://eric.ed.gov/?id=ED615518

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Thirty simulated students (Apprentice agents, not people) per condition worked in a fraction arithmetic tutor. For adding fractions with different denominators (AD), DKT gave around 78 of 80 problems, against about 17 for the three-correct-in-a-row rule and 11 to 14 for Bayesian Knowledge Tracing; for the two simpler problem types DKT gave fewer than 3. Sequence analysis of DKT predictions for a single student's full sequence (Fig. 7) showed the student never masters "AD Answer Numerator" or "AD Answer Denominator", explaining why the DKT tutor gives almost all AD problems. The authors trace the erratic behavior to predictions sampled between problems, and did not test a correction.

> "Unfortunately, for multi-step problems some KCs cannot be correctly applied on the first step. DKT correctly predicts these KCs will have near 0% correctness (any attempts will be incorrect)."

## Discussion


## Related Claims
- [BKT is the most efficient knowledge tracing approach overall in simulated online mastery learning, though DKT is more efficient for AS and M problems](bkt-most-efficient-online-mastery-learning.md) — related
- [Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question](dkt-input-output-representation-affects-performance.md) — related
- [In simulated online mastery learning, BKT gave the fewest problems, Streak the second fewest, Random the most, and DKT gave almost as many as Random in one problem type and the least in the other two](problem-counts-by-knowledge-tracing-condition.md) — related
- [Students raised concerns that performance forecasts cannot capture personal circumstances affecting study](forecast-concerns-personal-circumstances.md) — related
- [Running simulated students through a fraction tutor exposed an error in a Bayesian Knowledge Tracing implementation and showed that mastery rules differed widely in how much practice they assigned](simulated-students-evaluate-online-knowledge-tracing.md) — related
