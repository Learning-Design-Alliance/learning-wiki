---
type: claim
title: "Image-based TMLSE items were more challenging than text-based items, with GPT-5.2 achieving the highest image-based accuracy of 73.3%"
description: "Image-based TMLSE items were more challenging than text-based items, with GPT-5.2 achieving the highest image-based accuracy of 73.3%"
id: image-based-items-challenge-llms-gpt-5-2-best
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: wang-fang-yu-2026
    resource: "https://doi.org/10.1097/JCMA.0000000000001445"
    title: "Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling. (2026). Generative AI in the Taiwan Medical Laboratory Scientist Examination: Performance and educational utility. Journal of the Chinese Medical Association. https://doi.org/10.1097/JCMA.0000000000001445"
    author: Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: wang-fang-yu-2026-2
    resource: "https://doi.org/10.1097/JCMA.0000000000001445"
    title: "Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling. (2026). Generative AI in the Taiwan Medical Laboratory Scientist Examination: Performance and educational utility. Journal of the Chinese Medical Association. https://doi.org/10.1097/JCMA.0000000000001445"
    author: Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Image-based TMLSE items were more challenging than text-based items, with GPT-5.2 achieving the highest image-based accuracy of 73.3%

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` All evaluated models showed lower accuracy on image-based items than on text-based items; GPT-5.2 achieved 73.3% (66/90), Gemini 3 Pro 64.4%, and GPT-4o 44.4% with marked session-to-session variability. [→ Wang Fang-Yu 2026](#wang-fang-yu-2026)
`q3 i?` Electrocardiograms and physiological imaging were the most challenging image categories, particularly for GPT-4o (10.5%) versus GPT-5.2 and Gemini 3 Pro (57.9% each; both p = 0.005). [→ Wang Fang-Yu 2026 (2)](#wang-fang-yu-2026-2)

## Evidence

### Wang Fang-Yu 2026

Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling. (2026). Generative AI in the Taiwan Medical Laboratory Scientist Examination: Performance and educational utility. Journal of the Chinese Medical Association. https://doi.org/10.1097/JCMA.0000000000001445

`q3 · i?` · `design · r2`

Analysis of 90 image-based items collected from the 2021–2023 TMLSE administrations (Table 1). GPT-3.5 was excluded because it could not process image- or diagram-based questions.

> "all evaluated models exhibited lower accuracy on image-based items than on text-based items. Across the study period, GPT-5.2 achieved the highest overall accuracy (73.3%, 66/90), followed by Gemini 3 Pro (64.4%, 58/90), whereas GPT-4o demonstrated the lowest performance (44.4%, 40/90)."

### Wang Fang-Yu 2026 (2)

Wang Fang-Yu, Lee Hao-Ru, Wu Chieh-Hsi, Wang Yen-Li, Ho Hsiang-Ling. (2026). Generative AI in the Taiwan Medical Laboratory Scientist Examination: Performance and educational utility. Journal of the Chinese Medical Association. https://doi.org/10.1097/JCMA.0000000000001445

`q3 · i?` · `design · r2`

Supplementary stratified analysis by image category (Supplementary Table 2) found molecular electrophoresis and sequencing traces also showed relatively lower accuracy, especially for GPT-4o (35.7%), with no significant between-model differences for remaining categories.

> "Electrocardiograms and physiological imaging were the most challenging categories, particularly for GPT-4o (10.5%), compared with GPT-5.2 and Gemini 3 Pro (57.9% each; both p = 0.005)."

## Discussion


## Related Claims
- [GPT-5.2 and Gemini 3 Pro significantly outperformed GPT-4o and GPT-3.5 on the TMLSE](gpt-5-2-gemini-outperform-earlier-llms-tmlse.md) — related
- [GPT-4o and Claude 3.5 Sonnet are significantly more accurate on text-only than image-based KMLE questions, while Gemini 1.5 Pro performs comparably across formats](text-only-beats-image-based-kmle-accuracy.md) — related
- [All four evaluated LLMs surpassed the 60% passing threshold on the TMLSE, with accuracy improving across model generations](llms-surpass-tmlse-passing-threshold.md) — related
- [On 20 image-based items o1-Pro scored 90% versus GPT-4o's 75%, a non-significant difference presented as exploratory](image-based-items-ukmla-exploratory-null.md) — related
- [Model strengths differ by question type: Gemini 1.5 Pro leads on A1 recall and image-based questions, Claude 3.5 Sonnet on A2 application, and Gemini and GPT-4o on case analysis](llm-strengths-vary-by-srtp-question-type.md) — related
