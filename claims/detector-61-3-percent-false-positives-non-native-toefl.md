---
type: claim
title: "AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a mean false-positive rate of 61.3% across seven detectors, far more often than native-speaker essays"
description: "AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a mean false-positive rate of 61.3% across seven detectors, far more often than native-speaker essays"
id: detector-61-3-percent-false-positives-non-native-toefl
aliases: [gpt-detectors-mislabel-toefl-essays-as-ai-generated]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-10
recheck_by: 2029
sources:
  - id: victor-angelier-2026
    resource: "https://doi.org/10.1007/s43681-026-01376-w"
    title: "Victor Angelier. (2026). The pitfalls of AI detection in academic writing: bias, false positives, and the need for inclusive assessment. AI and Ethics. https://doi.org/10.1007/s43681-026-01376-w"
    author: Victor Angelier
    q: 3
    i: "?"
    kind: review
    rigour: 3
  - id: liang-weixin-2023
    resource: "https://doi.org/10.1016/j.patter.2023.100779"
    title: "Liang Weixin, Yuksekgonul Mert, Mao Yining, Wu Eric, Zou James. (2023). GPT detectors are biased against non-native English writers. Patterns. https://doi.org/10.1016/j.patter.2023.100779"
    author: Liang Weixin, Yuksekgonul Mert, Mao Yining, Wu Eric, Zou James
    q: 3
    i: "?"
    kind: associational
    rigour: 1
---

# AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a mean false-positive rate of 61.3% across seven detectors, far more often than native-speaker essays

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 review `r3`, 1 associational `r1` · `q3`
> **Currency** · newest study 2026 · checked against its sources 2026-12-10 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims

`q3 i?` Across seven detectors, authentic TOEFL essays by non-native English speakers were misclassified as AI-generated at a mean false-positive rate of 61.3%, while native-speaker comparator essays were recognised far more reliably. [→ Victor Angelier 2026](#victor-angelier-2026)

`q3 i?` GPT detectors incorrectly labeled more than half of TOEFL essays by non-native English speakers as AI-generated, at an average false-positive rate of 61.3%, while accurately classifying US student essays. [→ Liang Weixin 2023](#liang-weixin-2023)

`q3 i?` All detectors unanimously identified 19.8% of human-written TOEFL essays as AI authored, and at least one detector flagged 97.8% of TOEFL essays as AI generated. [→ Liang Weixin 2023 (2)](#liang-weixin-2023)

## Evidence

### Victor Angelier 2026

Victor Angelier. (2026). The pitfalls of AI detection in academic writing: bias, false positives, and the need for inclusive assessment. AI and Ethics. https://doi.org/10.1007/s43681-026-01376-w

`q3 · i?` · `review · r3`

The review reports Liang et al.'s controlled benchmark of seven detectors on authentic TOEFL essays, finding a "mean false-positive rate of 61.3%" for non-native-authored essays against far better recognition of native-speaker comparators. No effect size is printed.

> "Across seven detectors, authentic TOEFL essays written by non-native English speakers were misclassified at a mean false-positive rate of 61.3%, whereas native-speaker comparator essays were recognised far more reliably."

### Liang Weixin 2023

Liang Weixin, Yuksekgonul Mert, Mao Yining, Wu Eric, Zou James. (2023). GPT detectors are biased against non-native English writers. Patterns. https://doi.org/10.1016/j.patter.2023.100779

`q3 · i?` · `associational · r1`

Evaluation of GPT detectors on essays by non-native and native English writers: detectors "incorrectly labeled more than half of the TOEFL essays" as AI-generated, at an "average false-positive rate: 61.3%", while accurately classifying US student essays.

> "While the detectors accurately classified the US student essays, they incorrectly labeled more than half of the TOEFL essays as "AI-generated" (average false-positive rate: 61.3%)."

## Discussion



## Related Claims

- [A detector can achieve high aggregate accuracy while producing materially different over-detection rates across author groups](aggregate-accuracy-group-fairness-detectors.md) — a broader claim this one bears on
- [Applicants who submitted AI-written essays were admitted at lower rates than comparable non-users, with an estimated penalty of about 1.5 percentage points per AI-written essay](ai-essay-use-penalized-in-admissions.md) — related
- GPT detectors frequently misclassify non-native English writing as AI-generated, raising fairness concerns for AI policy — a broader claim this one bears on
- [AI-detection tools produce inequitable outcomes, disadvantaging non-native English speakers through false positives](ai-detection-tools-inequitable-false-positives.md) — a broader claim this one bears on
- [Universities disabling AI detection cite false-positive risk at scale, and detector influence persists in individual grading, journal screening, and institutions without policy revision](detector-false-positives-at-scale-institutional-retreat.md) — related
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — a broader claim this one bears on
- [AI access raises unaided essay quality in both sessions, while AI-generated text detectable in Session One essays disappears by Session Two](genai-raises-unaided-essay-quality.md) — related
- [AI text detectors can return high AI-detection scores for human-written academic text, raising fairness concerns about authenticity evaluation](ai-detectors-misscore-human-written-text.md) — related
- [AI-content detection tools achieve only marginally higher success than human reviewers, around 80% versus 78.4%](ai-detection-only-marginally-better-than-humans.md) — related
- [Pre-deep-learning speech recognition was markedly less accurate on non-native speech, undermining automated oral feedback for learners, as the article reports citing prior studies](asr-accuracy-drop-non-native-learner-speech.md) — related
- [AI detectors are reported as linguistically biased, unreliable, and psychologically damaging in student discourse](ai-detectors-reported-unreliable-biased.md) — related
- [AI detectors using perplexity disproportionately misclassify non-native English writers, and the mechanism plausibly extends to other low-perplexity writers](perplexity-bias-non-native-english-writers.md) — possibly the same claim (merge candidate)
- [Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions](ai-detection-unreliable-biased-high-stakes.md) — a broader claim this one bears on
- [Detection-led responses to AI in assessment face validity, fairness and trust limits](detection-limits-validity-fairness-trust.md) — a broader claim this one bears on
- [AI-generated-text detectors are reported as ineffective against current sophisticated language models, and students can alter text to evade detection](ai-text-detectors-ineffective.md) — related
- [Blinded review identified 68% of ChatGPT-generated abstracts as chatbot-produced while 14% of authentic abstracts were misclassified as chatbot-generated](chatgpt-abstract-detection-68-14-percent.md) — related
- [The review reports that AI detection tools disproportionately flag multilingual writers, which the authors frame as digital structural violence](detection-tools-disproportionately-flag-multilingual-writers.md) — a broader claim this one bears on
- Humanizer sites frame AI humanization as a rational, ethically defensible response to flawed surveillance and false positives — a broader claim this one bears on
- [Educators run more proctored AI-free assessments conditionally on compromised outcomes, and reject AI detectors based on classroom experience of false positives](conditional-ai-free-assessment-detector-false-positives.md) — related
- [ChatGPT-generated essays showed high written English and PEEL-framework structure across native and non-native speakers](chatgpt-essays-high-english-structure-peel.md) — related
- [Lower-performing groups gain relative advantage because the scorer detects incorrect responses better for them, producing more false positives](lower-performers-more-false-positives-advantage.md) — related
- [Plagiarism detection software does not detect AI-generated essays because the text is original, not copied](plagiarism-software-fails-on-generated-text.md) — related
- [Remote exam proctoring software based on automated facial detection tends to disproportionately flag already-marginalized student groups as suspicious](remote-proctoring-facial-ai-disproportionate-flagging.md) — related
- [ChatGPT writes essays of comparable quality to human authors, which markers rarely flag as AI-generated](chatgpt-essay-quality-equivalent-human.md) — related
- [The AI text classifier flagged more ChatGPT-group essays as likely AI-generated, but also produced false positives in the control group](ai-classifier-flags-more-gpt-essays-false-positives.md) — a narrower finding that bears on this claim
- [GPTZero misclassified 8 of 50 human-written essays as AI, a 16% false positive rate](gptzero-false-positives-human-essays-16-percent.md) — related
- [Markers cannot reliably distinguish AI-produced student work from student-authored work, even with authentic assessment formats](markers-cannot-detect-genai-assessments.md) — related
- [ICLR 2023 papers by first authors from countries whose native language is not English showed lower text perplexity than native English-speaking counterparts](non-native-first-author-papers-lower-text-perplexity.md) — related
- [TOEFL essays unanimously identified as AI-generated exhibited significantly lower text perplexity](unanimously-identified-toefl-essays-lower-text-perplexity.md) — related
- [TOEFL essay GPT detector misclassification fell from pre-test to post-test after ChatGPT vocabulary enhancement, while US eighth-grade essay GPT detector misclassification rose from pre-test to post-test after vocabulary simplification, in single-group pre-post studies](vocabulary-enhancement-reduces-detector-misclassification.md) — related
- [AI text detectors frequently misclassify human writing and disproportionately target non-native English speakers](ai-text-detectors-bias-against-non-native-english-writers.md) — a broader claim this one bears on
- [Video-based authentication of written assignments assesses ownership of thinking more equitably than detector-led judgment, per the author's practice](video-authentication-assesses-ownership-not-conformity.md) — related
- [AI-detection tools produce false positives, particularly for non-native English speakers, and detection-only governance erodes student-teacher trust](ai-detection-tools-false-positives-erode-trust.md) — a broader claim this one bears on
