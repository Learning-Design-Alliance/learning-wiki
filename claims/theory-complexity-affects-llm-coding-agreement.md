---
type: claim
title: "Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts"
description: "Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts"
id: theory-complexity-affects-llm-coding-agreement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: keith-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    title: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    author: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: keith-2026-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    title: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034"
    author: "Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Correlation with human codes differed across four criminological theories (partial η² = .39, p < .001), most between social control theory and deterrence theory. [→ Keith 2026](#keith-2026)
`q2 i?` Estimated error rate was 10% for social control theory (6 concepts) and 27% for self-control theory (13 concepts), with rational choice (19%) and deterrence theory (20%) between them. [→ Keith 2026 (2)](#keith-2026-2)

## Evidence

### Keith 2026

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `causal · r1`

Four models with five zero-shot prompt types coded 67 papers by 39 students in one US criminological theory course: 33 on social control and self-control theory, and 34 on deterrence and rational choice theory. The gap between social control and deterrence theory was the largest (Δz = 0.37, p < .001). Human codes were agreed by consensus and no inter-rater reliability could be calculated.

> "The largest contrast was Theory A Paper 3 versus Theory A Paper 6  (Δz = 0.37, p < .001). All remaining differences were significant (ps < .006)."

### Keith 2026 (2)

Keith, S., Pavlik, P. I., Jr., Stives, K. L., & Kerr, L. J. (2026). Comparing Zero-Shot Large Language Model Prompting with Human Coding of Theory Concepts in Student Essays. Journal of Educational Data Mining, Volume 18, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1034

`q2 · i?` · `design · r2`

All differences in error rate were significant except rational choice against deterrence theory (p = .156). The models also over-credited students most on self-control theory (bias 0.254 on a scale from -1 to 1). The authors attribute the pattern to concise, discrete concepts being easier to identify, but only four theories were compared and complexity was not varied separately from topic; rational choice theory, with only 4 concepts, did not have the lowest error.

> "Theory A Paper 3 yielded the lowest error rate (logit = -2.21, SE = 0.07, p̂  =.10), less than Theory B Paper 6 (-1.46, 0.07, .19), Theory A Paper 6 (-1.39, 0.07, .20), and Theory B Paper 3 (-1.01, 0.07, .27)."

## Discussion


## Related Claims
- [Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly](coding-dimension-listing-easier-than-correct-defining.md) — related
- [Agreement with human coding of student essays depended on the language model: Claude Sonnet 4 had the lowest error and bias, and GPT 4.1 Mini did worst on every measure](llm-choice-affects-human-ai-coding-correspondence.md) — related
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — related
- [AI-teacher diagnostic agreement was higher in the Diagnostic Review class and varied by issue type, with local language issues best diagnosed](ai-teacher-agreement-issue-type-variation.md) — related
- [The LLM evaluator score discriminates between simulated-student motivation profiles](llm-evaluator-discriminates-student-profiles.md) — related
- [Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding](prompt-type-minimal-impact-llm-coding.md) — related
