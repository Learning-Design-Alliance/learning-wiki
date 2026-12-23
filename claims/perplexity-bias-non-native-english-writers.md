---
type: claim
title: AI detectors using perplexity disproportionately misclassify non-native English writers, and the mechanism plausibly extends to other low-perplexity writers
description: AI detectors using perplexity disproportionately misclassify non-native English writers, and the mechanism plausibly extends to other low-perplexity writers
id: perplexity-bias-non-native-english-writers
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: craig-wright-2026
    resource: "https://doi.org/10.1007/s40979-026-00234-w"
    title: "Craig Wright. (2026). Transcription is not generation: distinguishing non-generative AI tool use from academic misconduct in higher education assessment. International Journal for Educational Integrity. https://doi.org/10.1007/s40979-026-00234-w"
    author: Craig Wright
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# AI detectors using perplexity disproportionately misclassify non-native English writers, and the mechanism plausibly extends to other low-perplexity writers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Liang et al. (2023) provide direct empirical evidence that non-native English writers tend to produce lower-perplexity text, the same statistical feature detectors use to identify AI output. [→ Craig Wright 2026](#craig-wright-2026)
`q1 i?` The paper argues, as an inference from the same mechanism, that writers whose style systematically produces lower perplexity would be expected to be misclassified at elevated rates; this is flagged as a hypothesis requiring empirical testing. [→ Craig Wright 2026](#craig-wright-2026)

## Evidence

### Craig Wright 2026

Craig Wright. (2026). Transcription is not generation: distinguishing non-generative AI tool use from academic misconduct in higher education assessment. International Journal for Educational Integrity. https://doi.org/10.1007/s40979-026-00234-w

`q2 · i?` · `theoretical · r3`

The paper reports, citing Liang et al. (2023), that detectors use perplexity as a primary signal and that non-native English writers 'tend, in the data studied by those authors, to produce text with lower perplexity'. The paper's extension of the mechanism to other populations is presented as a plausible inference, not an established finding.

> "Non-native English writers tend, in the data studied by those authors, to produce text with lower perplexity (more predictable word choices, simpler sentence constructions), which is the same statistical feature that detection tools use to identify AI output."

## Discussion


## Related Claims
- GPT detectors frequently misclassify non-native English writing as AI-generated, raising fairness concerns for AI policy — possibly the same claim (merge candidate)
- [AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a mean false-positive rate of 61.3% across seven detectors, far more often than native-speaker essays](detector-61-3-percent-false-positives-non-native-toefl.md) — possibly the same claim (merge candidate)
- [AI-detection tools produce inequitable outcomes, disadvantaging non-native English speakers through false positives](ai-detection-tools-inequitable-false-positives.md) — a broader claim this one bears on
- [The review reports that AI detection tools disproportionately flag multilingual writers, which the authors frame as digital structural violence](detection-tools-disproportionately-flag-multilingual-writers.md) — a broader claim this one bears on
- [Detection-led responses to AI in assessment face validity, fairness and trust limits](detection-limits-validity-fairness-trust.md) — a broader claim this one bears on
- [Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions](ai-detection-unreliable-biased-high-stakes.md) — related
- [AI-content detection tools achieve only marginally higher success than human reviewers, around 80% versus 78.4%](ai-detection-only-marginally-better-than-humans.md) — related
- [Blinded review identified 68% of ChatGPT-generated abstracts as chatbot-produced while 14% of authentic abstracts were misclassified as chatbot-generated](chatgpt-abstract-detection-68-14-percent.md) — related
- [A detector can achieve high aggregate accuracy while producing materially different over-detection rates across author groups](aggregate-accuracy-group-fairness-detectors.md) — related
- [ChatGPT-generated essays showed high written English and PEEL-framework structure across native and non-native speakers](chatgpt-essays-high-english-structure-peel.md) — related
- [AI-detection tools can detect raw ChatGPT output but provide a weak standard of evidence, raising false-allegation concerns](ai-detection-tools-weak-evidence-standard.md) — a narrower finding that bears on this claim
- [The AI text classifier flagged more ChatGPT-group essays as likely AI-generated, but also produced false positives in the control group](ai-classifier-flags-more-gpt-essays-false-positives.md) — a narrower finding that bears on this claim
- [ICLR 2023 papers by first authors from countries whose native language is not English showed lower text perplexity than native English-speaking counterparts](non-native-first-author-papers-lower-text-perplexity.md) — possibly the same claim (merge candidate)
- [TOEFL essays unanimously identified as AI-generated exhibited significantly lower text perplexity](unanimously-identified-toefl-essays-lower-text-perplexity.md) — a narrower finding that bears on this claim
- [TOEFL essay GPT detector misclassification fell from pre-test to post-test after ChatGPT vocabulary enhancement, while US eighth-grade essay GPT detector misclassification rose from pre-test to post-test after vocabulary simplification, in single-group pre-post studies](vocabulary-enhancement-reduces-detector-misclassification.md) — related
- [AI text detectors frequently misclassify human writing and disproportionately target non-native English speakers](ai-text-detectors-bias-against-non-native-english-writers.md) — a broader claim this one bears on
- [AI-detection tools produce false positives, particularly for non-native English speakers, and detection-only governance erodes student-teacher trust](ai-detection-tools-false-positives-erode-trust.md) — a broader claim this one bears on
