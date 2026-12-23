---
type: claim
title: "Nearly all tested tools misclassify at least some unmodified AI-generated text as human-written, and none detects all obfuscated AI-generated text"
description: "Nearly all tested tools misclassify at least some unmodified AI-generated text as human-written, and none detects all obfuscated AI-generated text"
id: ai-detector-false-negatives-undetected-cases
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

# Nearly all tested tools misclassify at least some unmodified AI-generated text as human-written, and none detects all obfuscated AI-generated text

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Thirteen of fourteen tested tools produced at least one full or partial false negative for unmodified AI-generated documents; only Turnitin classified all of these documents correctly. [→ Weber-Wulff 2023](#weber-wulff-2023)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `design · r2`

False-negative analysis over the AI-generated document classes of the 54-case test: "13 out of the 14 tested tools produced false negatives or partially false negatives for documents 03-AI and 04-AI; only Turnitin correctly classified all documents in these classes".

> "Figures 6, 7, and 8 above show that 13 out of the 14 tested tools produced false negatives or partially false negatives for documents 03-AI and 04-AI; only Turnitin correctly classified all documents in these classes."

## Discussion
Problems in the article itself, found on checking this page against it: The prose says half of GPT Zero's positive classifications would be false accusations; Table 13's 50% is 9 of 18 human-written documents, and Table 12 gives 9 of 42 positives. The prose also says zero risk for half of the tools where Table 13 shows eight of 14.

## Related Claims
- [On fully AI-generated papers produced with ChatGPT Deep Research, Pangram achieved 65% strict accuracy while Turnitin, GPTZero and Copyleaks classified essentially all papers as false negatives](pangram-outperforms-tools-fully-ai-generated-deep-research.md) — related
- [Universities disabling AI detection cite false-positive risk at scale, and detector influence persists in individual grading, journal screening, and institutions without policy revision](detector-false-positives-at-scale-institutional-retreat.md) — related
- [In a documented exploratory audit, one human-authored manuscript received materially different classifications from five commercial detectors, spanning 0% human to Human Generated](multi-tool-audit-cross-tool-inconsistency.md) — related
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — a broader claim this one bears on
- [Blinded review identified 68% of ChatGPT-generated abstracts as chatbot-produced while 14% of authentic abstracts were misclassified as chatbot-generated](chatgpt-abstract-detection-68-14-percent.md) — related
- [Among five AI-detection tools, ZeroGPT was most accurate at 98% with precision 1.00 on binary classification](zerogpt-best-ai-detector-98-accuracy.md) — related
- [Manual editing and machine paraphrasing of AI-generated text sharply reduce detection accuracy](obfuscation-worsens-ai-detection.md) — related
- [All four detection tools classified 100% of fully human-written papers as true negatives, with false positives nearly absent](all-tools-accurate-on-human-written-papers.md) — related
