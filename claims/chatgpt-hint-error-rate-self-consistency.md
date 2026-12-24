---
type: claim
title: "ChatGPT 3.5 produced low-quality hints for 32% of problems, reducible to near 0% for algebra and 13% for statistics via the self-consistency technique"
description: "ChatGPT 3.5 produced low-quality hints for 32% of problems, reducible to near 0% for algebra and 13% for statistics via the self-consistency technique"
id: chatgpt-hint-error-rate-self-consistency
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: pardos-za-2024
    title: Pardos ZA 2024
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# ChatGPT 3.5 produced low-quality hints for 32% of problems, reducible to near 0% for algebra and 13% for statistics via the self-consistency technique

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Self-consistency reduced error to 0% (Elementary Algebra), 2% (Intermediate Algebra), 2% (College Algebra), and 13% (Statistics). [→ Pardos ZA 2024](#pardos-za-2024)

## Evidence

### Pardos ZA 2024

Pardos ZA, Bhandari S (2024) ChatGPT-generated help produces learning gains equivalent to human tutor-authored help on mathematics skills. PLoS ONE 19(5): e0304013. https://doi.org/10.1371/journal.pone.0304013

`q3 · i?` · `causal · r2`

Application of self-consistency (10 samples per question, modal answer kept) evaluated by the same rater procedure. The article concludes "self-consistency helps reduce ChatGPT's error rate, with algebra topics reaching close to 0% error rates"; no effect size is printed.

> "This approach, called self-consistency and detailed in the Methods section, resulted in an Elementary Algebra error of 0%, Intermediate Algebra error of 2%, College Algebra error of 2%, and Statistics error of 13%."

## Discussion

## Related Claims

- [Generative AI-generated hints can be as effective as human-generated hints for mathematics performance, but ensuring accuracy requires validation procedures that discard a substantial share of generated hints](genai-hints-effective-but-require-validation.md) — the general claim this finding bears on, with the studies behind it

- [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](chatgpt-hints-significant-gains-versus-control.md) — the general claim this finding bears on, with the studies behind it

- [In one small tutoring study contingent support taught long division better than other support, but other evidence on scaffolding that responds to the learner is mixed](contingent-scaffolding-improves-learning.md) — the general claim this finding bears on, with the studies behind it
- [Learning gains from ChatGPT-generated hints were not statistically significantly different from human tutor-authored hints, though ChatGPT gains were numerically higher in all subjects](chatgpt-gains-equivalent-human-tutor-hints.md) — related
- [Different learner contexts supplied to an AI tutor produce qualitatively different, persona-aligned explanations of the same problem](learner-context-personalizes-ai-tutor-explanations.md) — related
- [GPT-4 generates targeted corrective feedback for 66% of student errors, but 35% of hints are too general, incorrect, or give away the answer](gpt4-feedback-66-percent-targeted-35-percent-flawed.md) — related
- [About 30% of ChatGPT-generated hints failed manual quality checks, all due to incorrect answers or solution steps](chatgpt-hint-30-percent-rejection-rate.md) — related
- [Hints generated with PromptHive produced learning gains on par with hints manually authored by subject matter experts without generative AI](prompthive-hints-learning-gains-on-par-with-human.md) — related
