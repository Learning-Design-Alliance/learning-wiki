---
type: claim
title: Behavioral interaction metrics are weakly or inconsistently correlated with task performance in AI-assisted programming
description: Behavioral interaction metrics are weakly or inconsistently correlated with task performance in AI-assisted programming
id: interaction-metrics-weakly-correlated-task-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: jessica-hutchison-2026
    resource: "https://doi.org/10.1145/3803400.3809394"
    title: "Jessica Hutchison, Ian Tyler Applebaum, Kenneth Angelikas, Kush Rakesh Patel, Phuoc Nguyen, Antonio Lazaro, Nicholas Rucinski, Rahad Arman Nabid, and Stephen MacNeil. (2026). To Tab or Not to Tab: Measuring Critical Engagement in AI Code Completion Tools Using Behavioral Signals and Attention Checks. Proceedings of the 31st ACM Conference on Innovation and Technology in Computer Science Education (ITiCSE 2026). https://doi.org/10.1145/3803400.3809394"
    author: Jessica Hutchison, Ian Tyler Applebaum, Kenneth Angelikas, Kush Rakesh Patel, Phuoc Nguyen, Antonio Lazaro, Nicholas Rucinski, Rahad Arman Nabid, and Stephen MacNeil
    q: 2
    i: 2
    kind: associational
    rigour: 1
  - id: jessica-hutchison-2026-2
    resource: "https://doi.org/10.1145/3803400.3809394"
    title: "Jessica Hutchison, Ian Tyler Applebaum, Kenneth Angelikas, Kush Rakesh Patel, Phuoc Nguyen, Antonio Lazaro, Nicholas Rucinski, Rahad Arman Nabid, and Stephen MacNeil. (2026). To Tab or Not to Tab: Measuring Critical Engagement in AI Code Completion Tools Using Behavioral Signals and Attention Checks. Proceedings of the 31st ACM Conference on Innovation and Technology in Computer Science Education (ITiCSE 2026). https://doi.org/10.1145/3803400.3809394"
    author: Jessica Hutchison, Ian Tyler Applebaum, Kenneth Angelikas, Kush Rakesh Patel, Phuoc Nguyen, Antonio Lazaro, Nicholas Rucinski, Rahad Arman Nabid, and Stephen MacNeil
    q: 2
    i: 1
    kind: associational
    rigour: 1
---

# Behavioral interaction metrics are weakly or inconsistently correlated with task performance in AI-assisted programming

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r1` · `q2` · `i1`–`i2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i2` Number of runs showed the strongest positive correlation with task performance (rho = 0.26), though the relationship was modest. [→ Jessica Hutchison 2026](#jessica-hutchison-2026)
`q2 i1` Failed attention check rate had only a weak negative correlation with task performance (rho = -0.17), so passing attention checks did not necessarily mean better task performance. [→ Jessica Hutchison 2026 (2)](#jessica-hutchison-2026-2)

## Evidence

### Jessica Hutchison 2026

Jessica Hutchison, Ian Tyler Applebaum, Kenneth Angelikas, Kush Rakesh Patel, Phuoc Nguyen, Antonio Lazaro, Nicholas Rucinski, Rahad Arman Nabid, and Stephen MacNeil. (2026). To Tab or Not to Tab: Measuring Critical Engagement in AI Code Completion Tools Using Behavioral Signals and Attention Checks. Proceedings of the 31st ACM Conference on Innovation and Technology in Computer Science Education (ITiCSE 2026). https://doi.org/10.1145/3803400.3809394

`q2 · i2` · `associational · r1`

Spearman correlation analysis of session-level metrics from the 55-student lab study. Number of runs (mean 15.5, SD 12.6) was the strongest positive correlate of task performance (mean 10.4 of 26 tests, SD 12.9) with effect size rho = 0.26; the article notes this "aligns with previous studies" linking running code to higher performance.

> "Among the examined metrics,NRshowed the strongest positive correlation withTP (𝜌= 0.26), although the relationship was modest."

### Jessica Hutchison 2026 (2)

Jessica Hutchison, Ian Tyler Applebaum, Kenneth Angelikas, Kush Rakesh Patel, Phuoc Nguyen, Antonio Lazaro, Nicholas Rucinski, Rahad Arman Nabid, and Stephen MacNeil. (2026). To Tab or Not to Tab: Measuring Critical Engagement in AI Code Completion Tools Using Behavioral Signals and Attention Checks. Proceedings of the 31st ACM Conference on Innovation and Technology in Computer Science Education (ITiCSE 2026). https://doi.org/10.1145/3803400.3809394

`q2 · i1` · `associational · r1`

In the same correlation analysis, failed attention check rate and task performance were weakly negatively correlated with effect size rho = -0.17. The authors conclude that failed attention checks "does not represent critical engagement, but it does suggest potential misuse."

> "FCRand TPhad a weak negative correlation ( 𝜌=− 0.17). This suggests that students who passed attention checks did not necessarily perform better on the task."

## Discussion


## Related Claims

- [Longer dwell time on AI suggestions is associated with better attention check performance but slightly lower task performance](dwell-time-attention-checks-versus-task-performance.md) — related
- [AI assistance reduces subjective mental effort across all tasks even when it does not reduce completion time, dissociating time and effort](ai-effort-reduction-time-effort-dissociation.md) — related
- [Higher tab accept rates are strongly associated with failing attention checks among CS1 students using an AI code completion tool](tab-accept-rate-strongly-associated-failed-attention-checks.md) — related
- [Knowledge-aware Editing Distance correlates most strongly with human editing duration among evaluated metrics](ked-strongest-correlation-editing-duration.md) — related
- [Year of study is only weakly positively associated with reported AI usage frequency, indicating tool normalization across cohorts](weak-year-usage-frequency-association.md) — related
- [Student uptake is only weakly and inconsistently correlated with chatbot scaffolding in real-world deployments](weak-inconsistent-scaffolding-uptake-correlation-real-world.md)
- [Subjective effort ratings are affected by invalid cues and only weakly valid as cues to judged learning outcomes](effort-ratings-invalid-cues-weak-validity.md) — related
- [Use of the tool correlates positively but inconsistently with gains in metacognitive awareness](tool-use-correlates-with-metacognitive-gains.md) — related
- [Knowledge, skill and ITU changes did not correlate significantly with usage time or number of learning units completed](epa-coach-outcomes-no-usage-correlation.md) — related
- [Engagement metrics correlated with post-test performance, most strongly quiz attempts in the adaptive group](engagement-correlations-posttest-performance.md) — related
