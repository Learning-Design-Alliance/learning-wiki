---
type: claim
title: "False accusation risk varies widely across AI-text detection tools: eight of fourteen flagged no human-written documents, while GPT Zero flagged half of them"
description: "False accusation risk varies widely across AI-text detection tools: eight of fourteen flagged no human-written documents, while GPT Zero flagged half of them"
id: ai-detector-false-accusation-risk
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
    rigour: 1
  - id: weber-wulff-2023-2
    resource: "https://doi.org/10.1007/s40979-023-00146-z"
    title: "Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z"
    author: "Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# False accusation risk varies widely across AI-text detection tools: eight of fourteen flagged no human-written documents, while GPT Zero flagged half of them

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly
> **Design limits** · Weber-Wulff 2023: no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Eight of the fourteen tools produced no false accusations, while six generated false positives, with the risk increasing for machine-translated texts. [→ Weber-Wulff 2023](#weber-wulff-2023)
`q2 i?` GPT Zero flagged half of the human-written documents (9 of 18, counting partial positives) as AI-generated, which the authors deem to make it unsuitable for the academic environment. [→ Weber-Wulff 2023 (2)](#weber-wulff-2023-2)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `causal · r1`

False-positive ratio computed over the human-written document classes (01-Hum and 02-MT) of the 54-case test (Table 13): eight of the fourteen tools made no false accusations and six generated false positives.

> "The risk of false accusations is zero for half of the tools, as can be also seen from Figs. 4 and 5. Six of the fourteen tools tested generated false positives, with the risk increasing dramatically for machine-translated texts."

### Weber-Wulff 2023 (2)

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `design · r2`

Tool-specific result from the false-accusation analysis (Table 13): GPT Zero flagged 9 of 18 human-written documents, a 50.0% false-positive rate, leading the authors to deem it unsuitable for the academic environment. The article's sentence calls this half of the positive classifications, but the rate is calculated over human-written documents.

> "For GPT Zero, half of the positive classifications would be false accusations, which makes this tool unsuitable for the academic environment."

## Discussion
Problems in the article itself, found on checking this page against it: The prose says half of GPT Zero's positive classifications would be false accusations; Table 13's 50% is 9 of 18 human-written documents, and Table 12 gives 9 of 42 positives. The prose also says zero risk for half of the tools where Table 13 shows eight of 14.

## Related Claims

- [Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions](ai-detection-unreliable-biased-high-stakes.md) — the general claim this finding bears on, with the studies behind it
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — possibly the same claim (merge candidate)
- [In Reddit discussions of AI detection in education, detectors are described as linguistically biased, unreliable, and psychologically damaging](ai-detectors-reported-unreliable-biased.md) — related
- [Unclear university guidelines create a risk that GenAI-using students fear false plagiarism accusations](unclear-guidelines-plagiarism-accusation-risk.md) — related
- [In a documented exploratory audit, one human-authored manuscript received materially different classifications from five commercial detectors, spanning 0% human to Human Generated](multi-tool-audit-cross-tool-inconsistency.md) — related
