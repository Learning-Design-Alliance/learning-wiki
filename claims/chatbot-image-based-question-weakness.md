---
type: claim
title: "Chatbot performance on image-based questions is inconsistent, with most models at 50–75% accuracy"
description: "Chatbot performance on image-based questions is inconsistent, with most models at 50–75% accuracy"
id: chatbot-image-based-question-weakness
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-05
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: haberal-merve-2026
    resource: "https://doi.org/10.1186/s12903-025-07612-9"
    title: "Haberal Merve, Hançerlioğulları Dilek. (2026). Can artificial intelligence chatbots think like dentists? A comparative analysis based on dental specialty examination questions in restorative dentistry. BMC Oral Health. https://doi.org/10.1186/s12903-025-07612-9"
    author: Haberal Merve, Hançerlioğulları Dilek
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Chatbot performance on image-based questions is inconsistent, with most models at 50–75% accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the four image-based questions, only ChatGPT-3.5 and Gemini Advanced reached 100% accuracy while most other models ranged between 50% and 75%, indicating limited visual reasoning. [→ Haberal Merve 2026](#haberal-merve-2026)

## Evidence

### Haberal Merve 2026

Haberal Merve, Hançerlioğulları Dilek. (2026). Can artificial intelligence chatbots think like dentists? A comparative analysis based on dental specialty examination questions in restorative dentistry. BMC Oral Health. https://doi.org/10.1186/s12903-025-07612-9

`q2 · i?` · `associational · r2`

Format-type subgroup analysis (Table 5) of the DUS benchmark: four image-based items versus 184 text-based items. DeepSeek was excluded from visual evaluation for lacking image analysis. The authors conclude "the visual analytic capacity of currently available chatbots remains limited."

> "Although the number of image-based questions was relatively small (n = 4), a notable decline in overall accuracy was observed. Most models remained within the 50–75% accuracy range, whereas only Gemini Advanced and ChatGPT-3.5 achieved 100% accuracy in image-based questions."

## Discussion


## Related Claims
- [All seven LLMs showed markedly lower accuracy on image-based than text-based DUS questions, with significant text-image gaps for five models but not Gemini or Claude](llms-lower-accuracy-image-based-dus-questions.md) — a broader claim this one bears on
- [A sensitivity analysis excluding not-applicable answers (e.g., image-based items) yielded results similar to the main accuracy comparison](cineca-accuracy-sensitivity-analysis-similar-results.md) — related
- [Accuracy on DUS questions is strongly sensitive to question format, highest for standard items (89.61%), lower for K-type items (75.71%), and lowest for visual items (55.56%)](dus-llm-accuracy-by-question-format.md) — related
