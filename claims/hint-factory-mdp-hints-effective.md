---
type: claim
title: "Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a pilot showed students solved more logic proofs with hints"
description: "Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a pilot showed students solved more logic proofs with hints"
id: hint-factory-mdp-hints-effective
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2013
source_checked: 2026-10-20
sources:
  - id: kenneth-r-koedinger-2013
    resource: "https://doi.org/10.1609/aimag.v34i3.2484"
    title: "Koedinger, K. R., Brunskill, E., Baker, R. S. J. d., McLaughlin, E. A., & Stamper, J. (2013). New potentials for data-driven intelligent tutoring system development and optimization. *AI Magazine, 34*(3), 27–41. [doi:10.1609/aimag.v34i3.2484](https://doi.org/10.1609/aimag.v34i3.2484)"
    author: "Koedinger, K. R., Brunskill, E., Baker, R. S. J. d., McLaughlin, E. A., & Stamper, J."
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Hint Factory MDP-generated hints gave correct next-step hints over 80% of the time and a pilot showed students solved more logic proofs with hints

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r2` · `q2`
> **Currency** · newest study 2013 · checked against its sources 2026-10-20 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` As reported in this review of Barnes and Stamper (2008), extracted MDPs from historical student data provided correct next-step hints over 80% of the time, and augmenting a propositional logic tutor with the Hint Factory increased the number of proof problems students solved. [→ Kenneth R. Koedinger 2013](#kenneth-r-koedinger-2013)

## Evidence

### Kenneth R. Koedinger 2013

Koedinger, K. R., Brunskill, E., Baker, R. S. J. d., McLaughlin, E. A., & Stamper, J. (2013). New potentials for data-driven intelligent tutoring system development and optimization. *AI Magazine, 34*(3), 27–41. [doi:10.1609/aimag.v34i3.2484](https://doi.org/10.1609/aimag.v34i3.2484)

`q2 · i?` · `review · r2`

Secondary report: this review article describes Barnes and Stamper (2008), whose feasibility demonstration on historical student attempt data found that extracted MDPs "could provide correct next-step hints towards the problem solution over 80% of the time". In a pilot study, also by Barnes and Stamper, augmenting a logic tutor with the Hint Factory let students solve more proof problems when hints were included. This article gives no figures for the pilot.

> "Barnes and Stamper (2008) demonstrated the feasibility of this approach on historical data, showing that extracted MDPs with the proposed hint-generating functions could provide correct next-step hints towards the problem solution over 80% of the time."

## Discussion

## Related Claims

- [Learners receiving ChatGPT-generated hints showed statistically significant learning gains compared to a no-hint control in an online mathematics tutoring experiment](chatgpt-hints-significant-gains-versus-control.md) — the general claim this finding bears on, with the studies behind it
- [Mindful-condition students completed fewer problem-solving steps and requested fewer hints per step than Cognitive-condition students](mindful-condition-fewer-steps-hints.md) — related
- [Error rates per completed problem-solving step did not significantly differ between conditions](no-difference-error-rate-log.md) — related
- [In peg-solitaire simulations with known true abilities, the RLMM attains lower RMSE of log βj than the MDP-MM on all four original boards](rlmm-lower-rmse-than-mdp-mm-peg-solitaire.md) — related
- [The RLMM recovers ability parameters on peg-solitaire boards with up to more than 23 million states, where tabular MDP-MM estimation is impractical](rlmm-scales-to-millions-of-states.md) — related
- [RLMM runtime stays within approximately 15–20 seconds across the four peg-solitaire boards while MDP-MM runtime grows with task complexity, reaching a 19.1× speedup on the diamond board](rlmm-stable-runtime-speedup-growing-complexity.md) — related
- [Influence-function diagnostics identify steps 3–8 of the Big-L peg-solitaire board as the most consequential region, with the lowest-β participants showing substantially larger absolute influence values there](rlmm-influence-diagnostics-big-l-steps-3-8.md) — related
- [K-12 learners preferred incremental hints and multiple attempts over immediately revealed solutions](learners-prefer-incremental-hints-over-solutions.md) — related
- [Personalized hints raise student success at solving exercises: 60.47% success before second attempt with the discourse model versus 37.93% baseline (p = 0.03)](personalized-hints-improve-success-rate-pilot.md) — related
- [Dynamically generated proof graphs let LOGAX recognize all correct student solutions and give hints on them](dynamic-dams-recognize-all-student-solutions.md) — related
- [Canonicalization reduces solution space size, with a 60% reduction for correct states versus 26% for incorrect states](canonicalization-reduces-solution-space-size.md) — related
- [LLM-generated hints improve unassisted first-attempt success on the next problem for students with zero prior correctness (OR 1.07)](llm-hints-improve-next-problem-unassisted-success.md) — related
- [A hint model that averages similar past students' work predicted capable students' next step better than using the single closest solution, but its hints did not reliably match tutors' hints better](chf-predicts-capable-student-edits-more-accurately.md) — related
