---
type: claim
title: "Personalized hints raise student success at solving exercises: 60.47% success before second attempt with the discourse model versus 37.93% baseline (p = 0.03)"
description: "Personalized hints raise student success at solving exercises: 60.47% success before second attempt with the discourse model versus 37.93% baseline (p = 0.03)"
id: personalized-hints-improve-success-rate-pilot
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: moderate
newest_evidence: 2022
sources:
  - id: kochmar-2022
    resource: "https://doi.org/10.1007/s40593-021-00267-x"
    title: "Kochmar, E., Vu, D. D., Belfer, R., Gupta, V., Serban, I. V., & Pineau, J. (2022). Automated Data-Driven Generation of Personalized Pedagogical Interventions in Intelligent Tutoring Systems. International Journal of Artificial Intelligence in Education, 32, 323–349. https://doi.org/10.1007/s40593-021-00267-x"
    author: "Kochmar, E., Vu, D. D., Belfer, R., Gupta, V., Serban, I. V., & Pineau, J."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Personalized hints raise student success at solving exercises: 60.47% success before second attempt with the discourse model versus 37.93% baseline (p = 0.03)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2022 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In a pilot with 183 students, the discourse personalization model yielded higher exercise success rates than the baseline non-personalized model, with the difference before the second attempt statistically significant at 95% confidence based on a z-test (p = 0.03); no effect size is printed. [→ Kochmar 2022](#kochmar-2022)
`q2 i?` Across all attempts, success rates were 48.53% (discourse), 46.51% (shallow), and 39.47% (baseline). [→ Kochmar 2022](#kochmar-2022)

## Evidence

### Kochmar 2022

Kochmar, E., Vu, D. D., Belfer, R., Gupta, V., Serban, I. V., & Pineau, J. (2022). Automated Data-Driven Generation of Personalized Pedagogical Interventions in Intelligent Tutoring Systems. International Journal of Artificial Intelligence in Education, 32, 323–349. https://doi.org/10.1007/s40593-021-00267-x

`q2 · i?` · `causal · r1`

Remote pilot study on the Korbit platform (January–February 2020) with 796 annotated interactions from 183 students. Expert annotation agreed with the automated solution verification module in 80.53% of cases and served as gold standard. The article reports statistical significance with only a z-test p-value and no effect size: "statistically significant at 95% confidence level based on a z-test (p = 0.03)".

> "the difference between the success rate for the DISCOURSE PERSONALIZATION MODEL and BASELINE MODEL for the students before their second attempt is statistically significant at 95% confidence level based on a z-test (p = 0.03)."

## Discussion

## Related Claims

- [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](chatgpt-hints-significant-gains-versus-control.md) — the general claim this finding bears on, with the studies behind it
- [Wikipedia-based explanation success rates (17.65%) are far lower than personalized hints (60.47%), with no significant difference between extracted and generated types](wikipedia-explanations-low-success-rate.md) — related
- [K-12 learners preferred incremental hints and multiple attempts over immediately revealed solutions](learners-prefer-incremental-hints-over-solutions.md) — related
- [Unsolicited hints and meta-hints raised first-attempt correctness by d=0.682 and problem completion by d=0.727](unsolicited-meta-hints-effect-sizes.md) — a broader claim this one bears on
- [Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a pilot showed students solved more logic proofs with hints](hint-factory-mdp-hints-effective.md) — related
- [Deep personalization feedback selection yields higher student learning gains than a non-personalized baseline in a dialogue-based ITS](deep-personalization-feedback-higher-learning-gains.md) — possibly the same claim (merge candidate)
- [Automatically generated Wikipedia-based explanations produce learning gains comparable to personalized hints and are rated helpful by students](wikipedia-based-explanations-comparable-gains.md) — related
- [Expert-ranked feedback quality of the full discourse-based model substantially exceeds cluster-based and minimal feedback baselines](discourse-feedback-ranked-best-expert-comparison.md) — related
- [LLM-generated hints improve unassisted first-attempt success on the next problem for students with zero prior correctness (OR 1.07)](llm-hints-improve-next-problem-unassisted-success.md) — related
