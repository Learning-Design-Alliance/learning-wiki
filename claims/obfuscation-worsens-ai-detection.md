---
type: claim
title: Manual editing and machine paraphrasing of AI-generated text sharply reduce detection accuracy
description: Manual editing and machine paraphrasing of AI-generated text sharply reduce detection accuracy
id: obfuscation-worsens-ai-detection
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
    kind: causal
    rigour: 2
---

# Manual editing and machine paraphrasing of AI-generated text sharply reduce detection accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1`–`r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Manually edited AI-generated text received about 42% accuracy compared with 74% for unmodified AI-generated text. [→ Weber-Wulff 2023](#weber-wulff-2023)
`q2 i?` Machine-paraphrased AI-generated text reached only 26% accuracy, leaving most such texts undetected. [→ Weber-Wulff 2023 (2)](#weber-wulff-2023-2)

## Evidence

### Weber-Wulff 2023

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `causal · r1`

Accuracy comparison between document classes in the 54-case test: "Case 05-ManEd (machine-generated with subsequent human editing) generally received slightly over half the score (42%)" relative to unmodified AI-generated cases at 74%.

> "Case 05-ManEd (machine-generated with subsequent human editing) generally received slightly over half the score (42%) compared to cases 03-AI and 04-AI (machine-generated with no further modifications; 74%)."

### Weber-Wulff 2023 (2)

Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity, 19:26. https://doi.org/10.1007/s40979-023-00146-z

`q2 · i?` · `causal · r2`

Accuracy results for the machine-paraphrased document class (06-Para): "The overall accuracy for this case was 26%, which means that most AI-generated texts remain undetected when machine-paraphrased".

> "The use of AI to transform AI-generated text results in text that the classifiers consider human-written. The overall accuracy for this case was 26%, which means that most AI-generated texts remain undetected when machine-paraphrased."

## Discussion
Problems in the article itself, found on checking this page against it: The prose says half of GPT Zero's positive classifications would be false accusations; Table 13's 50% is 9 of 18 human-written documents, and Table 12 gives 9 of 42 positives. The prose also says zero risk for half of the tools where Table 13 shows eight of 14.

## Related Claims
- [Nearly all tested tools misclassify at least some unmodified AI-generated text as human-written, and none detects all obfuscated AI-generated text](ai-detector-false-negatives-undetected-cases.md) — related
- [Machine translation of human-written text lowers detection accuracy relative to original human-written text](machine-translation-reduces-ai-detector-accuracy.md) — related
- [Simple paraphrasing and self-editing counter-measures collapse AI detection rates to near-random levels](paraphrasing-defeats-ai-detectors.md) — related
- [After humanization with Undetectable AI, fewer than 4% of AI-labeled rewrites remain detectable (FNR > 96%) for Pangram and GPTZero](humanization-drives-detection-below-4-percent.md) — related
- [AI-generated-text detectors are reported as ineffective against current sophisticated language models, and students can alter text to evade detection](ai-text-detectors-ineffective.md) — a broader claim this one bears on
- [AI-generated text detectors can be evaded by minor edits, as one cited study found that adding a single word reduced detected fake level from 99% to 24%](ai-text-detectors-evaded-by-single-word-edit.md) — related
