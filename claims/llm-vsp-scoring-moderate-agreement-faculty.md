---
type: claim
title: "LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-taking performance (ICC[2,1]=0.51)"
description: "LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-taking performance (ICC[2,1]=0.51)"
id: llm-vsp-scoring-moderate-agreement-faculty
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-04
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: gao-xiaoxing-2026
    resource: "https://doi.org/10.2196/95578"
    title: "Gao Xiaoxing, Huang Xiaoming, Hu Rongrong, Zhang Li, Liu Huiting, Zhang Bingqing, Wei Chong, Qiu Wei, Zhang Mengyu, Sun Xuefeng. (2026). Evaluating Large Language Model–Based Automated Scoring in a Voice-Based Virtual Standardized Patient Platform for Medical Students: Cross-Sectional Agreement Study. JMIR Medical Education. https://doi.org/10.2196/95578"
    author: Gao Xiaoxing, Huang Xiaoming, Hu Rongrong, Zhang Li, Liu Huiting, Zhang Bingqing, Wei Chong, Qiu Wei, Zhang Mengyu, Sun Xuefeng
    q: 3
    i: "?"
    kind: associational
    rigour: 2
---

# LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-taking performance (ICC[2,1]=0.51)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` AI total scores were positively associated with faculty total scores with moderate absolute agreement (β=0.37, Spearman ρ=0.50, ICC[2,1]=0.51, MAE=3.11 points). [→ Gao Xiaoxing 2026](#gao-xiaoxing-2026)

## Evidence

### Gao Xiaoxing 2026

Gao Xiaoxing, Huang Xiaoming, Hu Rongrong, Zhang Li, Liu Huiting, Zhang Bingqing, Wei Chong, Qiu Wei, Zhang Mengyu, Sun Xuefeng. (2026). Evaluating Large Language Model–Based Automated Scoring in a Voice-Based Virtual Standardized Patient Platform for Medical Students: Cross-Sectional Agreement Study. JMIR Medical Education. https://doi.org/10.2196/95578

`q3 · i?` · `associational · r2`

Cross-sectional observational study of 92 fourth-year medical students each completing one 15-minute voice-based VSP encounter, scored by one of 10 blinded faculty raters and by DeepSeek-V3 with a calibrated prompt. The primary mixed-effects model showed the AI total score was positively associated with the human total score (β=0.37, 95% CI 0.26‐0.48; P<.001), with "Spearman ρ=0.50, ICC(2,1)=0.51, and MAE=3.11 points."

> "Agreement was moderate: Spearman ρ=0.50, ICC(2,1)=0.51, and MAE=3.11 points."

## Discussion

## Related Claims

- [In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11](llm-grading-mixed-against-human-raters.md) — the general claim this finding bears on, with the studies behind it
- [AI-faculty agreement was stronger for information gathering than for communication skills](llm-agreement-stronger-information-gathering-than-communication.md) — related
- [LLM-VSP self-practice improves medical history-taking performance in matched comparison (Cohen d=0.52)](llm-vsp-improves-history-taking-matched.md) — related
- [Three instructors grading 1200 short bash exam responses independently with a shared question-specific rubric agreed almost perfectly (ICC = 0.949)](expert-triad-high-inter-rater-reliability-bash-grading.md) — related
- [LLM-based rubric scores agreed with expert ratings at the total-score level and on cognitive-process dimensions, but agreement was low for more subjective dimensions](ai-expert-agreement-cognitive-versus-subjective-dimensions.md) — related
- [An automated LLM assessor rates 3E clinical communication skills with agreement comparable to individual human raters](llm-assessor-agrees-with-human-raters-3e.md) — related
- [A sensitivity analysis in the lowest performance quartile showed attenuated but consistent AI-faculty agreement](lowest-quartile-attenuated-agreement.md) — a narrower finding that bears on this claim
- [AI-generated OPTION-12 ratings of shared decision-making in AI-simulated consultations agree strongly with one human expert's ratings but run slightly higher](ai-human-option12-agreement-feasibility.md) — related
- [More connectivity failures during VSP interviews were associated with lower student ratings](connectivity-failures-lower-vsp-ratings.md) — related
- [AI-generated scores show weak agreement with instructor grading of physics lab reports (ρ = 0.38, MAE = 1.01), with the AI assigning lower scores on average](ai-batch-grading-weak-agreement-instructor-scores.md) — related
- [Automated AI scoring shows strong agreement with independent human grading across communication, history taking, clinical reasoning, and total score](ai-consultant-scoring-strong-human-agreement.md) — reports the opposite
