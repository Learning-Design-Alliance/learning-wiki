---
type: claim
title: Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions
description: Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions
id: ai-detection-unreliable-biased-high-stakes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-05
recheck_by: 2028
sources:
  - id: sangwa-2025
    resource: "https://doi.org/10.35542/osf.io/kj4vt_v1"
    title: "Sangwa, S., Ndahayo, C., Dusengumuremyi, F., & Mutabazi, P. (2025). Faculty Readiness for AI-Supported Teaching and Scalable Online Program Delivery in Higher Education: The EPIQ-AI Framework for Epistemic Integrity. https://doi.org/10.35542/osf.io/kj4vt_v1"
    author: "Sangwa, S., Ndahayo, C., Dusengumuremyi, F., & Mutabazi, P."
    q: 2
    i: "?"
    kind: review
    rigour: 2
  - id: sangwa-2025-2
    resource: "https://doi.org/10.35542/osf.io/kj4vt_v1"
    title: "Sangwa, S., Ndahayo, C., Dusengumuremyi, F., & Mutabazi, P. (2025). Faculty Readiness for AI-Supported Teaching and Scalable Online Program Delivery in Higher Education: The EPIQ-AI Framework for Epistemic Integrity. https://doi.org/10.35542/osf.io/kj4vt_v1"
    author: "Sangwa, S., Ndahayo, C., Dusengumuremyi, F., & Mutabazi, P."
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Detection-centered academic integrity regimes are unreliable and potentially biased, making sole reliance on AI detectors unsuitable for high-stakes decisions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-05 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` OpenAI's classifier showed meaningful false positives (9% on its challenge set) and was discontinued due to low accuracy. [→ Sangwa 2025](#sangwa-2025)
`q2 i?` GPT detectors can be biased against non-native English writers, raising equity and due-process concerns for multilingual students. [→ Sangwa 2025 (2)](#sangwa-2025-2)

## Evidence

### Sangwa 2025

Sangwa, S., Ndahayo, C., Dusengumuremyi, F., & Mutabazi, P. (2025). Faculty Readiness for AI-Supported Teaching and Scalable Online Program Delivery in Higher Education: The EPIQ-AI Framework for Epistemic Integrity. https://doi.org/10.35542/osf.io/kj4vt_v1

`q2 · i?` · `review · r2`

The synthesis reports, citing OpenAI's 2023 classifier documentation, that "meaningful false positives (9% on its challenge set)" were observed and the tool "was discontinued due to low accuracy". Documented tool-evaluation evidence; no effect size printed.

> "OpenAI's own classifier documentation reported meaningful false positives (9% on its challenge set) and noted that the tool was discontinued due to low accuracy"

### Sangwa 2025 (2)

Sangwa, S., Ndahayo, C., Dusengumuremyi, F., & Mutabazi, P. (2025). Faculty Readiness for AI-Supported Teaching and Scalable Online Program Delivery in Higher Education: The EPIQ-AI Framework for Epistemic Integrity. https://doi.org/10.35542/osf.io/kj4vt_v1

`q2 · i?` · `review · r2`

The synthesis reports, citing Liang et al. (2023), that "GPT detectors can be biased against non-native English writers", an open-access analysis the article uses to ground equity and due-process concerns. Second-hand attribution; no effect size printed.

> "GPT detectors can be biased against non-native English writers, raising equity and due-process concerns for multilingual and international students"

## Studies bearing on this claim

<!-- synthesis:start -->
*Can an AI-text detector be trusted as evidence that a learner did not write the work?* This table gathers the studies behind this claim and the 12 narrower claims that bear on it: **11 distinct studies** (5 design, 2 review, 2 associational, 1 qualitative, 1 causal), `q1`–`q3`, 0 of 11 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Sangwa 2025](https://doi.org/10.35542/osf.io/kj4vt_v1) | q2 · review · r2 | i? | this claim |
| [Muhammad Sajjad Akbar 2026](https://doi.org/10.48550/arxiv.2609.27842) | q1 · qualitative · r2 | i? | [Computing instructors at an online workshop reported moving learning outcomes compromised ](conditional-ai-free-assessment-detector-false-positives.md) (supports) |
| [Victor Angelier 2026](https://doi.org/10.1007/s43681-026-01376-w) | q2 / q3 · review · r3 | i? | [In a documented exploratory audit, one human-authored manuscript received materially diffe](multi-tool-audit-cross-tool-inconsistency.md) (supports); [AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a m](detector-61-3-percent-false-positives-non-native-toefl.md) (supports); [Independent evaluation found commercial AI-text detectors neither sufficiently accurate no](detectors-insufficient-accuracy-high-stakes.md) (supports) |
| [Liang Weixin 2023](https://doi.org/10.1016/j.patter.2023.100779) | q3 · associational · r1 | i? | [AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a m](detector-61-3-percent-false-positives-non-native-toefl.md) (supports) |
| [Weber-Wulff 2023](https://doi.org/10.1007/s40979-023-00146-z) | q2 · design · r2 | i? | [Detection tools for AI-generated text are neither accurate nor reliable, with all tested t](ai-text-detectors-below-80-percent-accuracy.md) (supports); [False accusation risk varies widely across AI-text detection tools: eight of fourteen flag](ai-detector-false-accusation-risk.md) (qualifies) |
| [Selin Dik 2025](https://doi.org/10.48550/arxiv.2506.23517) | q2 · design · r2 | i? | [GPTZero misclassified 8 of 50 human-written essays as AI, a 16% false positive rate](gptzero-false-positives-human-essays-16-percent.md) (supports) |
| [Željana Bašić 2023](https://doi.org/10.35542/osf.io/n5m7s) | q2 · causal · r1 | i? | [The AI text classifier flagged more ChatGPT-group essays as likely AI-generated, but also ](ai-classifier-flags-more-gpt-essays-false-positives.md) (supports) |
| [Juho Leinonen 2026](https://doi.org/10.48550/arxiv.2607.20446) | q2 · associational · r1 | i? | [An LLM asked to detect LLM-written work separated it from student work better for programm](llm-self-detection-task-dependent.md) (qualifies) |
| [Marijke Van Vlasselaer 2026](https://doi.org/10.1007/s40979-026-00226-w) | q2 · design · r2 | i? | [All four detection tools classified 100% of fully human-written papers as true negatives, ](all-tools-accurate-on-human-written-papers.md) (counts against) |
| [Will Yeadon 2024](https://doi.org/10.1088/1361-6404/ad669d) | q2 · design · r2 | i? | [Among five AI-detection tools, ZeroGPT was most accurate at 98% with precision 1.00 on bin](zerogpt-best-ai-detector-98-accuracy.md) (qualifies) |
| Shengran Guo 2026 | q2 · design · r2 | i? | [The Gen-AI detector classifies assisted responses robustly within and across semesters and](gen-ai-detector-detection-rates.md) (counts against) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Universities disabling AI detection cite false-positive risk at scale, and detector influence persists in individual grading, journal screening, and institutions without policy revision](detector-false-positives-at-scale-institutional-retreat.md) — related
- [AI-detection tools produce inequitable outcomes, disadvantaging non-native English speakers through false positives](ai-detection-tools-inequitable-false-positives.md) — related
- [AI text detectors can return high AI-detection scores for human-written academic text, raising fairness concerns about authenticity evaluation](ai-detectors-misscore-human-written-text.md) — related
- [In Reddit discussions of AI detection in education, detectors are described as linguistically biased, unreliable, and psychologically damaging](ai-detectors-reported-unreliable-biased.md) — related
- [Independent evaluation found commercial AI-text detectors neither sufficiently accurate nor sufficiently reliable for high-stakes use](detectors-insufficient-accuracy-high-stakes.md) — possibly the same claim (merge candidate)
- [AI-content detection tools achieve only marginally higher success than human reviewers, around 80% versus 78.4%](ai-detection-only-marginally-better-than-humans.md) — related
- [AI-text detectors misclassify authentic TOEFL essays by non-native English speakers at a mean false-positive rate of 61.3% across seven detectors, far more often than native-speaker essays](detector-61-3-percent-false-positives-non-native-toefl.md) — a narrower finding that bears on this claim
- [Detection-led responses to AI in assessment face validity, fairness and trust limits](detection-limits-validity-fairness-trust.md) — a broader claim this one bears on
- [AI-generated-text detectors are reported as ineffective against current sophisticated language models, and students can alter text to evade detection](ai-text-detectors-ineffective.md) — a narrower finding that bears on this claim
- [A majority of universities with faculty guidelines discourage reliance on AI detection tools due to unreliability and bias](universities-discourage-ai-detection-tools.md) — a narrower finding that bears on this claim
- [OpenAI's GPT-2 Output Detector distinguished real student essays from ChatGPT-generated essays on the same subjects in a December 2022 trial](gpt2-output-detector-distinguishes-chatgpt-essays.md) — related
- [AI detectors using perplexity disproportionately misclassify non-native English writers, and the mechanism plausibly extends to other low-perplexity writers](perplexity-bias-non-native-english-writers.md) — related
- [The stylometric detector misclassified 4 of 18 independently authored documents as GPT-assisted (FPR 22.2%) and 2 of 18 GPT-assisted documents (FNR 11.1%), with wide confidence intervals](stylometric-detector-fpr-22-fnr-11.md) — a narrower finding that bears on this claim
- [AI in accountability-oriented policy risks automated decision-making replacing human judgment and poor-quality data driving high-stakes decisions](aied-policy-automated-accountability-risks.md) — a broader claim this one bears on
- [AI-detection tools can detect raw ChatGPT output but provide a weak standard of evidence, raising false-allegation concerns](ai-detection-tools-weak-evidence-standard.md) — a narrower finding that bears on this claim
- [AI-text detectors are unreliable: none of 14 tested tools reached 80% accuracy, and OpenAI shut down its own classifier over a 26% true positive rate](ai-detectors-unreliable-bias-nonnative-writers.md) — a broader claim this one bears on
- [The author argues false negatives are potentially more damaging than false positives in promotion decisions](false-negatives-more-damaging-promotion.md) — related
- [Detection tools show a main bias towards classifying output as human-written rather than detecting AI-generated content](ai-detectors-bias-toward-human-classification.md) — related
- [Traditional testing limitations and emerging process-oriented assessment models in AI-native classrooms](assessment-reimagining-ai-native-classrooms.md) — related
- [AI text detectors frequently misclassify human writing and disproportionately target non-native English speakers](ai-text-detectors-bias-against-non-native-english-writers.md) — related
- [AI-detection tools produce false positives, particularly for non-native English speakers, and detection-only governance erodes student-teacher trust](ai-detection-tools-false-positives-erode-trust.md) — related
