---
type: claim
title: Detection tools return inconsistent results for the same document across repeated submissions
description: Detection tools return inconsistent results for the same document across repeated submissions
id: ai-detector-result-inconsistency
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: weber-wulff-2023
    resource: "https://doi.org/10.1007/s40979-023-00146-z"
    title: "Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z"
    author: "Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Detection tools return inconsistent results for the same document across repeated submissions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On re-uploading, the researchers obtained different values and reported inconsistency in the tools rather than testing mistakes. [→ Weber-Wulff 2023](#weber-wulff-2023)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `causal · r2`

Reliability check during the 54-case tool test, after documents 03-AI and 04-AI yielded notably different results for OpenAI Text Classifier and DetectGPT: on re-uploading, the researchers "did obtain different values", attributed to tool inconsistency rather than testing error.

> "We also tried to upload some documents again. We did obtain different values, but we found out that this was due to inconsistency in the results of these tools and not due to our mistakes."

## Discussion
Problems in the article itself, found on checking this page against it: The prose says half of GPT Zero's positive classifications would be false accusations; Table 13's 50% is 9 of 18 human-written documents, and Table 12 gives 9 of 42 positives. The prose also says zero risk for half of the tools where Table 13 shows eight of 14.

## Related Claims
- [In a documented exploratory audit, one human-authored manuscript received materially different classifications from five commercial detectors, spanning 0% human to Human Generated](multi-tool-audit-cross-tool-inconsistency.md) — related
- [Individual graders were rarely self-consistent when regrading a duplicated assignment](individual-graders-self-inconsistent-duplicate.md) — related
