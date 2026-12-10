---
type: claim
title: False accusation risk varies widely across detection tools, from zero for half the tools to half of all positive classifications for GPT Zero
description: False accusation risk varies widely across detection tools, from zero for half the tools to half of all positive classifications for GPT Zero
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

# False accusation risk varies widely across detection tools, from zero for half the tools to half of all positive classifications for GPT Zero

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly
> **Design limits** · Weber-Wulff 2023: no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Half of the tools produced zero false accusations, while six of fourteen tools generated false positives, with the risk increasing for machine-translated texts. [→ Weber-Wulff 2023](#weber-wulff-2023)
`q2 i?` For GPT Zero, half of the positive classifications would be false accusations, which the authors deem to make it unsuitable for the academic environment. [→ Weber-Wulff 2023 (2)](#weber-wulff-2023-2)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `causal · r1`

False-positive ratio computed over the human-written document classes (01-Hum and 02-MT) of the 54-case test: "The risk of false accusations is zero for half of the tools"; six of fourteen tools generated false positives.

> "The risk of false accusations is zero for half of the tools, as can be also seen from Figs. 4 and 5. Six of the fourteen tools tested generated false positives, with the risk increasing dramatically for machine-translated texts."

### Weber-Wulff 2023 (2)

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `design · r2`

Tool-specific result from the false-accusation analysis: "For GPT Zero, half of the positive classifications would be false accusations", leading the authors to deem it unsuitable for the academic environment.

> "For GPT Zero, half of the positive classifications would be false accusations, which makes this tool unsuitable for the academic environment."

## Discussion


## Related Claims
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — possibly the same claim (merge candidate)
- [AI detectors are reported as linguistically biased, unreliable, and psychologically damaging in student discourse](ai-detectors-reported-unreliable-biased.md) — related
- [Unclear university guidelines create a risk that GenAI-using students fear false plagiarism accusations](unclear-guidelines-plagiarism-accusation-risk.md) — related
- [In a documented exploratory audit, one human-authored manuscript received materially different classifications from five commercial detectors, spanning 0% human to Human Generated](multi-tool-audit-cross-tool-inconsistency.md) — related
