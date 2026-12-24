---
type: claim
title: "Experts judged the KITE tutor's feedback to a simulated student well scaffolded, clear and encouraging in 93% of interactions, but its handling of mistakes in 64%, mostly because the other answers were already correct"
description: "Experts judged the KITE tutor's feedback to a simulated student well scaffolded, clear and encouraging in 93% of interactions, but its handling of mistakes in 64%, mostly because the other answers were already correct"
id: kite-feedback-high-expert-rubric-ratings
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: mragisha-jain-2026
    resource: "https://doi.org/10.48550/arxiv.2605.12988"
    title: "Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram. (2026). Retrieval-Augmented Tutoring for Algorithm Tracing and Problem-Solving in AI Education. Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), co-located with ACL 2026. https://arxiv.org/abs/2605.12988 [doi:10.48550/arxiv.2605.12988](https://doi.org/10.48550/arxiv.2605.12988)"
    author: Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: mragisha-jain-2026-2
    resource: "https://arxiv.org/abs/2605.12988"
    title: "Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram. (2026). Retrieval-Augmented Tutoring for Algorithm Tracing and Problem-Solving in AI Education. Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), co-located with ACL 2026. https://arxiv.org/abs/2605.12988"
    author: Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Experts judged the KITE tutor's feedback to a simulated student well scaffolded, clear and encouraging in 93% of interactions, but its handling of mistakes in 64%, mostly because the other answers were already correct

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Expert rubric evaluation of 44 simulated student–KITE interaction triples yielded 93.18% Yes judgments on each of scaffolding, guidance, coherence, and tone, with Cohen's κ = 0.88 between annotators. [→ Mragisha Jain 2026](#mragisha-jain-2026)
`q1 i?` Mistake remediation received 63.63% Yes judgments, with 29.55% marked N/A because the initial response was already correct. [→ Mragisha Jain 2026 (2)](#mragisha-jain-2026-2)

## Evidence

### Mragisha Jain 2026

Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram. (2026). Retrieval-Augmented Tutoring for Algorithm Tracing and Problem-Solving in AI Education. Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), co-located with ACL 2026. https://arxiv.org/abs/2605.12988 [doi:10.48550/arxiv.2605.12988](https://doi.org/10.48550/arxiv.2605.12988)

`q1 · i?` · `design · r2`

Expert evaluation of 44 interaction triples (Round 1 answer, KITE feedback, Round 2 answer), in which a language model played the student and no other tutor was compared, using a three-dimension rubric adapted from prior work. The results section reports "93.18% Yes judgments on each dimension".

> "KITE receives consistently high ratings for scaffolding, guidance, coherence, and tone, with 93.18% Yes judgments on each dimension."

### Mragisha Jain 2026 (2)

Mragisha Jain, Tirth Bhatt, Griffin Pitts, Aum Pandya, Peter Brusilovsky, Narges Norouzi, Arto Hellas, Juho Leinonen, Bita Akram. (2026). Retrieval-Augmented Tutoring for Algorithm Tracing and Problem-Solving in AI Education. Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2026), co-located with ACL 2026. https://arxiv.org/abs/2605.12988

`q1 · i?` · `design · r2`

Same expert rubric evaluation; the mistake remediation dimension was not applicable in 29.55% of cases. The article reports "63.63% Yes judgments" for mistake remediation.

> "Mistake remediation receives 63.63% Yes judgments, but 29.55% of cases are marked N/A because the simulated student's initial response was already correct and no error identification was required."

## Discussion
Problems in the article itself, found on checking this page against it: The article is inconsistent on raters: the method says three experts reviewed each set, the results give agreement between two.

## Related Claims
- [KITE's feedback led simulated students to improve revised answers in 24 of 27 non-already-correct interactions (88.89%)](kite-feedback-improves-simulated-student-revisions.md) — related
- [The most common answer transition after KITE feedback was Partially Correct to Correct, occurring in 14 of 44 cases (31.82%)](kite-most-common-transition-partial-to-correct.md) — related
- [Making trustworthiness metrics and visualizations explicit increased inter-rater reliability among learning engineers evaluating LLM responses](trustworthiness-metrics-visualizations-increase-expert-agreement.md) — related
- [Three independent expert instructors reached exceptionally high inter-rater reliability when grading 1200 bash exam responses, establishing a reliable human reference standard](expert-triad-high-inter-rater-reliability-bash-grading.md) — related
- [A Gemini-based creativity autorater scores real students' complex multimedia creativity tasks on par with human experts (item Kappa 0.66; total-score Pearson r = 0.88)](gemini-autorater-creativity-real-students.md) — related
- [Faculty calibration with instructional rubrics yields high inter-rater reliability, rising after repeated calibration](faculty-calibration-icc-rises-with-repeated-calibration.md) — related
- [Interactive feedback quality remains high when deployed in classroom and exam-preparation use](refine-deployment-quality-robust.md) — related
