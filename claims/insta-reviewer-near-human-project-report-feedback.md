---
type: claim
title: "AI feedback on 50 student project reports named at least one problem slightly more often than instructor feedback did, but was less readable, less often gave a suggestion and contained more factual errors"
description: "AI feedback on 50 student project reports named at least one problem slightly more often than instructor feedback did, but was less readable, less often gave a suggestion and contained more factual errors"
id: insta-reviewer-near-human-project-report-feedback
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

# AI feedback on 50 student project reports named at least one problem slightly more often than instructor feedback did, but was less readable, less often gave a suggestion and contained more factual errors

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2025**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On 50 test reports, 96% of generated feedback named at least one problem, against 90% of instructor feedback, and positive tone was similar (95 against 93 out of 100). Instructor feedback scored higher on readability (100 against 94), on giving at least one valid suggestion (82 against 66) and on factual accuracy (100 against 84.8). No significance tests of these gaps are reported. [→ Qinjin Jia 2022](#qinjin-jia-2022)
`q2 i?` Automatic similarity scores between generated and instructor feedback were ROUGE-1 28.54, ROUGE-2 6.39, ROUGE-Lsum 18.21 and BERTScore 59.18, which the authors read as broad agreement in meaning with some overlap in wording. [→ Qinjin Jia 2022 (2)](#qinjin-jia-2022-2)

## Evidence

### Qinjin Jia 2022

Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E. (2022). Automated Feedback Generation for Student Project Reports: A Data-Driven Approach. Journal of Educational Data Mining, 14(3). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612

`q2 · i?` · `design · r2`

Insta-Reviewer, a BART language model fine-tuned on instructor reviews from one graduate software course, was tested on 50 reports it had not seen, and its feedback and the instructors' were rated by hand on five dimensions. The problems score counts only whether any problem is mentioned, not how useful it is; the authors note that the system tended to name generic problems and that the score may therefore overestimate its quality. Whether students learned from or used the feedback was not tested. No effect size is printed.

> "compared to the expert feedback, we surprisingly find that in terms of “Problems” and “Positive Tone,” our method can outperform human experts by 6% and 2%"

### Qinjin Jia 2022 (2)

Jia, Q., Young, M., Xiao, Y., Cui, J., Liu, C., Rashid, P., & Gehringer, E. (2022). Automated Feedback Generation for Student Project Reports: A Data-Driven Approach. Journal of Educational Data Mining, 14(3). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/612

`q2 · i?` · `design · r2`

Automatic scores on the same 50 test reports, with instructor feedback as the reference. The authors caution that ROUGE and BERTScore cannot accurately reflect the quality of feedback. These are similarity scores, not effect sizes.

> "the ROUGE-1 (R1), ROUGE-2 (R2), ROUGE-Lsum (RLsum), and BERTScore (BRTS) for our Insta-Reviewer (“CE + BART” method) are 28.54, 6.39, 18.21, and 59.18, respectively"

## Discussion


## Related Claims
- [Feedback on 50 student project reports from an AI model trained on instructor reviews had four faults: about 15% non-factual or unclear statements, repeated stock phrases, few project-specific comments and nothing on images](insta-reviewer-four-feedback-deficiencies.md) — related
- [LLM feedback receives higher expert ratings on six of seven quality dimensions, with tone the exception](llm-feedback-higher-expert-ratings.md) — related
- [GPT-4 grading feedback sounds plausible but frequently contains incorrect or misleading statements](gpt4-feedback-plausible-but-misleading.md) — related
- [LLMs perform worse on complex, open-ended, or subjective assignments than on short, clearly formulated answers](llm-struggle-open-ended-subjective-tasks.md) — a broader claim this one bears on
