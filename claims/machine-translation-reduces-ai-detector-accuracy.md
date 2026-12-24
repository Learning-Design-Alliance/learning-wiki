---
type: claim
title: Machine translation of human-written text lowers detection accuracy relative to original human-written text
description: Machine translation of human-written text lowers detection accuracy relative to original human-written text
id: machine-translation-reduces-ai-detector-accuracy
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
    kind: design
    rigour: 2
---

# Machine translation of human-written text lowers detection accuracy relative to original human-written text

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Overall accuracy was 96% for original human-written documents but dropped by 20% for human-written documents machine-translated into English. [→ Weber-Wulff 2023](#weber-wulff-2023)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `design · r2`

Accuracy comparison across document classes in the 54-document test: case 01-Hum reached 96% overall accuracy while for machine-translated documents "the accuracy dropped by 20%".

> "The overall accuracy for case 01-Hum (human-written) was 96%. However, in the case of the documents written by humans in languages other than English that were machine-translated to English (case 02-MT), the accuracy dropped by 20%."

## Discussion
Problems in the article itself, found on checking this page against it: The prose says half of GPT Zero's positive classifications would be false accusations; Table 13's 50% is 9 of 18 human-written documents, and Table 12 gives 9 of 42 positives. The prose also says zero risk for half of the tools where Table 13 shows eight of 14.

## Related Claims
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — related
- [In a documented exploratory audit, one human-authored manuscript received materially different classifications from five commercial detectors, spanning 0% human to Human Generated](multi-tool-audit-cross-tool-inconsistency.md) — related
- [Detection tools show a main bias towards classifying output as human-written rather than detecting AI-generated content](ai-detectors-bias-toward-human-classification.md) — related
- [Manual editing and machine paraphrasing of AI-generated text sharply reduce detection accuracy](obfuscation-worsens-ai-detection.md) — related
- [AI text detectors can return high AI-detection scores for human-written academic text, raising fairness concerns about authenticity evaluation](ai-detectors-misscore-human-written-text.md) — related
- [Machine translation of training and test data does not degrade monolingual content scoring performance and can normalize learner errors](mt-normalizes-learner-errors-scoring.md) — related
- [In a paired exploratory comparison, extensive machine rewriting by a commercial humanizer materially degraded the manuscript while changing the detection score only slightly](humanizer-rewriting-small-score-change.md) — related
