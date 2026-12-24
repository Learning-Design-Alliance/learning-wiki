---
type: claim
title: "Only about 35% of GPT-4's feedback passes a simulated-student helpfulness test, which also rejects much feedback that human coders approved"
description: "Only about 35% of GPT-4's feedback passes a simulated-student helpfulness test, which also rejects much feedback that human coders approved"
id: gpt-feedback-passes-automated-helpfulness-35-percent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: weak
newest_evidence: 2025
source_checked: 2026-10-20
recheck_by: 2028
sources:
  - id: reddig-2025
    resource: "https://doi.org/10.1007/s40593-025-00505-6"
    title: "Reddig, J. M., Arora, A., & MacLellan, C. J. (2025). Generating In-Context, Personalized Feedback for Intelligent Tutors with Large Language Models. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-025-00505-6"
    author: "Reddig, J. M., Arora, A., & MacLellan, C. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Only about 35% of GPT-4's feedback passes a simulated-student helpfulness test, which also rejects much feedback that human coders approved

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When applied to real student data, only approximately 35% of GPT-generated feedback passed simulated student helpfulness evaluations, although human coders approved of over 90% of it. [→ Reddig 2025](#reddig-2025)

## Evidence

### Reddig 2025

Reddig, J. M., Arora, A., & MacLellan, C. J. (2025). Generating In-Context, Personalized Feedback for Intelligent Tutors with Large Language Models. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-025-00505-6

`q2 · i?` · `design · r2`

GPT-3.5 played ten simulated students who tried to correct each logged College Algebra error with and without GPT-4's explanation of it; 37.6% of correct explanations and 17.9% of incorrect ones passed. In a separate test, GPT-4 could correct the answer from 40.7% of the hints. The authors conclude that neither model reliably judges whether a hint is helpful.

> "when applied to real student data, GPT-generated feedback only pass simulated student helpfulness evaluations approximately 35% of the time."

## Discussion


## Related Claims
- [Pass-rate change right after feedback was near zero on average, and the chance of improving did not differ significantly between AI hints, AI test cases and no AI feedback](baseline-post-feedback-gains-near-zero-no-condition-differences.md) — related
- [Prompting-based student simulators maintain artificially high pass rates (~80%) from the first submission step, while fine-tuned models track real students' low-start, sharp-increase trajectories](prompted-simulators-artificially-high-pass-rates.md) — related
- [Human scoring and feedback for HDR takes about 11 minutes 30 seconds per learner, while GPT-based scoring and feedback is nearly instant](hdr-human-scoring-time-burden.md) — related
- [Differences in student pass-rate distributions between test splits explain the smaller INSIDE-over-SFT improvement on test_NP](pass-rate-distribution-explains-split-gap.md) — related
- [Fine-tuning with INSIDE internal dialogue achieves the lowest Wasserstein distances to real student code distributions on test_OP across all action-fidelity metrics](inside-lowest-wasserstein-action-fidelity-test-op.md) — related
- [Given sufficient prompt context, GPT-4 describes student errors in a College Algebra ITS with 87.8% accuracy](gpt4-diagnoses-its-errors-87-8-accuracy.md) — related
- [Students whose tutors have access to Tutor CoPilot are 4 percentage points more likely to master lesson topics (pass exit tickets) in live K-12 math tutoring](tutor-copilot-raises-exit-ticket-mastery-4pp.md) — related
- [The red/green sticky-note system for in-class support requests and exit-ticket feedback was popular and coincided with a rise in the Feedback criterion score from 0.47 to 1.32](sticky-note-formative-feedback-system.md) — related
