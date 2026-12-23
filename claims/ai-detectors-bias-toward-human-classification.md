---
type: claim
title: Detection tools show a main bias towards classifying output as human-written rather than detecting AI-generated content
description: Detection tools show a main bias towards classifying output as human-written rather than detecting AI-generated content
id: ai-detectors-bias-toward-human-classification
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
  - id: weber-wulff-2023-2
    resource: "https://doi.org/10.1007/s40979-023-00146-z"
    title: "Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z"
    author: "Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Detection tools show a main bias towards classifying output as human-written rather than detecting AI-generated content

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` All tested tools except GPT Zero showed higher accuracy identifying human-written text than AI-generated or machine-modified text. [→ Weber-Wulff 2023](#weber-wulff-2023)
`q2 i?` The tools' main bias is classifying output as human-written, with approximately 20% of AI-generated texts likely misattributed to humans. [→ Weber-Wulff 2023 (2)](#weber-wulff-2023-2)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `causal · r2`

Consistency analysis of per-document-type accuracy across the 54-case tool test (Fig. 3) found "higher accuracy when identifying human-written text" than AI-generated or machine-modified text for all tools except GPT Zero.

> "With the notable exception of GPT Zero, all the tested tools followed the pattern of higher accuracy when identifying human-written text than when identifying texts generated or modified by AI or machine tools, as seen in Fig. 3."

### Weber-Wulff 2023 (2)

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `design · r2`

Summary of the tool test in the discussion section: "The detection tools present a main bias towards classifying the output as human-written rather than detecting AI-generated content", with approximately 20% of AI-generated texts likely misattributed to humans.

> "The detection tools present a main bias towards classifying the output as human-written rather than detecting AI-generated content. Overall, approximately 20% of AI-generated texts would likely be misattributed to humans."

## Discussion
Problems in the article itself, found on checking this page against it: The prose says half of GPT Zero's positive classifications would be false accusations; Table 13's 50% is 9 of 18 human-written documents, and Table 12 gives 9 of 42 positives. The prose also says zero risk for half of the tools where Table 13 shows eight of 14.

## Related Claims
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — possibly the same claim (merge candidate)
- [Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions](ai-detection-unreliable-biased-high-stakes.md) — related
- [AI-text detectors are unreliable: none of 14 tested tools reached 80% accuracy, and OpenAI shut down its own classifier over a 26% true positive rate](ai-detectors-unreliable-bias-nonnative-writers.md) — related
- [Machine translation of human-written text lowers detection accuracy relative to original human-written text](machine-translation-reduces-ai-detector-accuracy.md) — related
- [The review argues written theory tests are particularly exposed to inflation from familiarity with machine-generated text, which would bias the knowledge estimate upward](written-knowledge-tests-vulnerable-to-ai-text-familiarity.md) — related
