---
type: claim
title: "Students perceived about 0.6% of an AI autograder's first-pass rubric decisions as wrong deductions (a mean of 2.94 per term), roughly ten times the rate the instructor confirmed"
description: "Students perceived about 0.6% of an AI autograder's first-pass rubric decisions as wrong deductions (a mean of 2.94 per term), roughly ten times the rate the instructor confirmed"
id: student-reported-grading-errors-lata
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: jesse-a-rodríguez-2026
    resource: "https://doi.org/10.48550/arxiv.2605.05410"
    title: "Jesse A. Rodríguez. (2026). LaTA: A Drop-In, FERPA-Compliant Local-LLM Autograder for Upper-Division STEM Coursework. arXiv preprint. https://arxiv.org/abs/2605.05410 [doi:10.48550/arxiv.2605.05410](https://doi.org/10.48550/arxiv.2605.05410)"
    author: Jesse A. Rodríguez
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Students perceived about 0.6% of an AI autograder's first-pass rubric decisions as wrong deductions (a mean of 2.94 per term), roughly ten times the rate the instructor confirmed

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` Students reported a mean of 2.94 (SD = 2.99, median = 2) first-pass false-positive deductions over the term, a perceived rate of approximately 0.6% per rubric item, versus ≈0.22% for missed deductions; the authors read the student figure and the much lower instructor-confirmed one as upper and lower bounds on the true error rate. [→ Jesse A. Rodríguez 2026](#jesse-a-rodriguez-2026)

## Evidence

### Jesse A. Rodríguez 2026

Jesse A. Rodríguez. (2026). LaTA: A Drop-In, FERPA-Compliant Local-LLM Autograder for Upper-Division STEM Coursework. arXiv preprint. https://arxiv.org/abs/2605.05410 [doi:10.48550/arxiv.2605.05410](https://doi.org/10.48550/arxiv.2605.05410)

`q1 · i?` · `design · r2`

Block 2 of the anonymous post-term survey asked students to count grading errors observed over the term; 159 of 200 students answered, and counts above 30 were checked against the free-text answers. The quote reports the printed first-pass false-positive statistics.

> "Across the entire term, students reported a mean of 2.94 (SD = 2.99, median = 2) first-pass false-positive deductions (instances where LaTA took points off incorrectly) with a range of[0,20] ."

## Discussion
Problems in the article itself, found on checking this page against it: The article gives the instructor-confirmed error rate as 0.02-0.04% per rubric item in the abstract and section 6.1 but as 0.04-0.08% in section 6.2 (0.04-0.08% is the contested rate in 6.1).

## Related Claims
- [Instructor-confirmed grading errors occurred at roughly 0.02–0.04% of rubric line items across the term](lata-instructor-confirmed-error-rate.md) — related
- [An on-premises LLM autograder graded a 200-student course at 1–3 minutes wall-clock time per submission across a full term](lata-onprem-autograder-throughput.md) — related
- [Student perceptions of the autograder were mixed, with the LaTeX workflow rated more positively than the grader itself](mixed-student-perception-lata.md) — related
- [GPT models showed lower accuracy with more rubric-related errors (28% vs. 13% for Gemini 3 Flash) and near parity between false positives and negatives](gpt-models-more-rubric-errors-than-gemini.md) — related
