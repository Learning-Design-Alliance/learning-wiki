---
type: claim
title: "Four general-purpose LLMs all scored below a top human candidate on two Italian notary-exam drafting tasks and missed mandatory requirements in blind marking"
description: "Four general-purpose LLMs all scored below a top human candidate on two Italian notary-exam drafting tasks and missed mandatory requirements in blind marking"
id: all-llms-fail-notary-exam-goal-directed-planning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: germana-bertoli-2025
    resource: "https://doi.org/10.48550/arXiv.2608.06166"
    title: "Bertoli, G., Caggiano, I. A., Lagioia, F., Rovatti, R., Sartor, G., & Troisi, E. (2026). What out-of-the-box LLMs can(t) do in law? A Turing test in Italian exams for lawyers, judges and notaries. arXiv:2608.06166. https://doi.org/10.48550/arXiv.2608.06166"
    author: "Bertoli, G., Caggiano, I. A., Lagioia, F., Rovatti, R., Sartor, G., & Troisi, E."
    q: 1
    i: "?"
    kind: causal
    rigour: 1
  - id: germana-bertoli-2025-2
    resource: "https://doi.org/10.48550/arXiv.2608.06166"
    title: "Bertoli, G., Caggiano, I. A., Lagioia, F., Rovatti, R., Sartor, G., & Troisi, E. (2026). What out-of-the-box LLMs can(t) do in law? A Turing test in Italian exams for lawyers, judges and notaries. arXiv:2608.06166. https://doi.org/10.48550/arXiv.2608.06166"
    author: "Bertoli, G., Caggiano, I. A., Lagioia, F., Rovatti, R., Sartor, G., & Troisi, E."
    q: 1
    i: "?"
    kind: causal
    rigour: 1
---

# Four general-purpose LLMs all scored below a top human candidate on two Italian notary-exam drafting tasks and missed mandatory requirements in blind marking

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r1` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` On the property-sale deed (inter vivos), only the human paper met all mandatory requirements; summed over three examiners the human scored 42 for legal quality and the best model, Gemini 2.5 Pro, 10. All four models wrongly said that a deaf-mute buyer who can read and write needs no sign-language interpreter, although notarial law requires one. [→ Germana Bertoli 2025](#germana-bertoli-2025)
`q1 i?` On the will (mortis causa), only the human paper reached a sufficient level (42 in total); GPT-5 was the best model, failing two necessary requirements and scoring 20 for legal quality. The models did better on the will than on the sale deed. [→ Germana Bertoli 2025 (2)](#germana-bertoli-2025-2)

## Evidence

### Germana Bertoli 2025

Bertoli, G., Caggiano, I. A., Lagioia, F., Rovatti, R., Sartor, G., & Troisi, E. (2026). What out-of-the-box LLMs can(t) do in law? A Turing test in Italian exams for lawyers, judges and notaries. arXiv:2608.06166. https://doi.org/10.48550/arXiv.2608.06166

`q1 · i?` · `causal · r1`

Three examiners who had served on national boards blindly marked five identically formatted papers: the top-scoring human paper from the real exam and one each from Claude 4 Opus, GPT-5, DeepSeek R1 and Gemini 2.5 Pro, all with internet access and a single simple prompt. Marking used binary mandatory checks plus graded legal-quality criteria; no statistical test was run. "only the human candidate satisfied all the mandatory requirements (Step 1)"; DeepSeek R1 scored 0.

> "In the evaluation of legal analysis, the human essay obtained 14 out of 21 points from each evaluator, for a total of 42. The best-performing model, Gemini 2.5 Pro, achieved only 5 points, according to the two most lenient evaluators (total: 10)."

### Germana Bertoli 2025 (2)

Bertoli, G., Caggiano, I. A., Lagioia, F., Rovatti, R., Sartor, G., & Troisi, E. (2026). What out-of-the-box LLMs can(t) do in law? A Turing test in Italian exams for lawyers, judges and notaries. arXiv:2608.06166. https://doi.org/10.48550/arXiv.2608.06166

`q1 · i?` · `causal · r1`

The same blind marking applied to public-will drafts, one per model and one human; only the human candidate met all necessary requirements and scored 14 points from each evaluator (aggregate 42). Two evaluators judged GPT-5's paper similar to the human's in several respects.

> "With regard to necessary requirements GPT 5 was the best model, failing only two of them. It also outperformed the other models in legal quality, with a total score of 20 (compared to 8 for the two next best-performing models)."

## Discussion


## Related Claims
- [In blind marking, Gemini 2.5 Pro's papers scored above the top human candidate's on Italian bar and judicial written exams, while other LLMs' results were mixed](llms-surpass-human-bar-exam-benchmark-italian-turing-test.md) — related
- [LLM grading performance relative to human graders is mixed: comparable in 12 reviewed cases, worse in 11, with the strongest alignment on short, straightforward tasks](llm-grading-mixed-against-human-raters.md) — a broader claim this one bears on
- [Large language models scored at or above passing thresholds on some medical exams but performed modestly or poorly on others, with highly variable performance in non-English languages](llm-medical-exam-performance-mixed.md) — a broader claim this one bears on
