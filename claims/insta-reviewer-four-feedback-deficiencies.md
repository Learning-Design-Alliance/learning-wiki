---
type: claim
title: "Feedback on 50 student project reports from an AI model trained on instructor reviews had four faults: about 15% non-factual or unclear statements, repeated stock phrases, few project-specific comments and nothing on images"
description: "Feedback on 50 student project reports from an AI model trained on instructor reviews had four faults: about 15% non-factual or unclear statements, repeated stock phrases, few project-specific comments and nothing on images"
id: insta-reviewer-four-feedback-deficiencies
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2022
recheck_by: 2025
sources:
  - id: qinjin-jia-2022
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612"
    title: "Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E. (2022). Automated Feedback Generation for Student Project Reports: A Data-Driven Approach. Journal of Educational Data Mining, 14(3). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612"
    author: "Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: qinjin-jia-2022-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612"
    title: "Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E. (2022). Automated Feedback Generation for Student Project Reports: A Data-Driven Approach. Journal of Educational Data Mining, 14(3). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612"
    author: "Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Feedback on 50 student project reports from an AI model trained on instructor reviews had four faults: about 15% non-factual or unclear statements, repeated stock phrases, few project-specific comments and nothing on images

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` About 15.2% of statements in the generated feedback were non-factual or ambiguous. The feedback also tended to raise common problems, such as a missing test plan, rather than project-specific ones, and could not comment on pictures in the reports. [→ Qinjin Jia 2022](#qinjin-jia-2022)
`q2 i?` The phrase "the writeup is very/quite readable" appeared in 66% of system-generated feedback, which the authors attribute to 14% of training expert feedback containing the same sentence. [→ Qinjin Jia 2022 (2)](#qinjin-jia-2022-2)

## Evidence

### Qinjin Jia 2022

Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E. (2022). Automated Feedback Generation for Student Project Reports: A Data-Driven Approach. Journal of Educational Data Mining, 14(3). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612

`q2 · i?` · `design · r2`

The system, Insta-Reviewer, summarises a report and generates feedback with a BART language model fine-tuned on instructor reviews from one graduate software course (484 reports in all). The authors read all the feedback generated for the 50 reports held back for testing. They say wrong or vague statements may mislead students; when they used the system in classes, they had such statements filtered out by hand first. These are descriptive percentages with no effect size, and how many people judged the statements is not reported.

> "the automated feedback system may occasionally (≈15.2% of all statements) generate some non-factual or ambiguous statements in the feedback"

### Qinjin Jia 2022 (2)

Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E. (2022). Automated Feedback Generation for Student Project Reports: A Data-Driven Approach. Journal of Educational Data Mining, 14(3). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612

`q2 · i?` · `design · r2`

In Study 2's manual inspection, frequent text pieces were counted across generated feedback: "this phrase was contained in 66% of the system-generated feedback", attributed to an imbalance in the training data. The authors note this repetition is not necessarily a drawback.

> "we found that this phrase was contained in 66% of the system-generated feedback. We speculate that this happens because 14% of the expert feedback that used for training contains the exact same sentence"

## Discussion


## Related Claims
- [AI feedback on 50 student project reports named at least one problem slightly more often than instructor feedback did, but was less readable, less often gave a suggestion and contained more factual errors](insta-reviewer-near-human-project-report-feedback.md) — related
