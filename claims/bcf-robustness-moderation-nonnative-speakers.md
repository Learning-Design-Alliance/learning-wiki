---
type: claim
title: A conservative Bayesian causal forest analysis supported the moderation by nonnative English speaker status
description: A conservative Bayesian causal forest analysis supported the moderation by nonnative English speaker status
id: bcf-robustness-moderation-nonnative-speakers
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2020
sources:
  - id: reeves-2020
    resource: "https://doi.org/10.1037/pspa0000246"
    title: "Reeves, S. L., Henderson, M. D., Cohen, G. L., Steingut, R. R., Hirschi, Q., & Yeager, D. S. (2020). Psychological Affordances Help Explain Where a Self-Transcendent Purpose Intervention Improves Performance. Journal of Personality and Social Psychology. https://doi.org/10.1037/pspa0000246"
    author: "Reeves, S. L., Henderson, M. D., Cohen, G. L., Steingut, R. R., Hirschi, Q., & Yeager, D. S."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: reeves-2020-2
    resource: "https://doi.org/10.1037/pspa0000246"
    title: "Reeves, S. L., Henderson, M. D., Cohen, G. L., Steingut, R. R., Hirschi, Q., & Yeager, D. S. (2020). Psychological Affordances Help Explain Where a Self-Transcendent Purpose Intervention Improves Performance. Journal of Personality and Social Psychology. https://doi.org/10.1037/pspa0000246"
    author: "Reeves, S. L., Henderson, M. D., Cohen, G. L., Steingut, R. R., Hirschi, Q., & Yeager, D. S."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# A conservative Bayesian causal forest analysis supported the moderation by nonnative English speaker status

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` BCF estimated a .99 posterior probability of a positive, nonzero interaction within nonnative English speakers. [→ Reeves 2020](#reeves-2020)
`q2 i?` BCF estimated a .48 posterior probability for the interaction within native English speakers. [→ Reeves 2020 (2)](#reeves-2020-2)

## Evidence

### Reeves 2020

Reeves, S. L., Henderson, M. D., Cohen, G. L., Steingut, R. R., Hirschi, Q., & Yeager, D. S. (2020). Psychological Affordances Help Explain Where a Self-Transcendent Purpose Intervention Improves Performance. Journal of Personality and Social Psychology. https://doi.org/10.1037/pspa0000246

`q2 · i?` · `causal · r2`

Supplementary Bayesian Causal Forest machine-learning robustness analysis of the field experiment data, using priors that shrink treatment effects and moderation toward zero. It estimated "a posterior probability of .99 of a positive, nonzero Student Purpose Intervention × Note Condition interaction within the subgroup of nonnative English speakers".

> "It estimated a posterior probability of .99 of a positive, nonzero Student Purpose Intervention × Note Condition interaction within the subgroup of nonnative English speakers"

### Reeves 2020 (2)

Reeves, S. L., Henderson, M. D., Cohen, G. L., Steingut, R. R., Hirschi, Q., & Yeager, D. S. (2020). Psychological Affordances Help Explain Where a Self-Transcendent Purpose Intervention Improves Performance. Journal of Personality and Social Psychology. https://doi.org/10.1037/pspa0000246

`q2 · i?` · `causal · r2`

Same BCF analysis for the native-speaker subgroup: it "estimated a posterior probability of .48 (or hardly any shift from a prior probability of .50)" for the interaction, indicating no evidence of moderation in that subgroup.

> "Next, BCF estimated a posterior probability of .48 (or hardly any shift from a prior probability of .50) for the Student Purpose × Note Condition interaction within the subgroup of native English speakers."

## Discussion
Problems in the article itself, found on checking this page against it: The main effect of the purpose intervention is printed as SMD = −0.050 with 95% CI [−.171, 0.271], an interval centred on +0.050; the sign of the estimate is probably a misprint. The size (negligible) is unaffected.

## Learner Variables
- [English-Learner Status](../learner-variables/english-learner-status.md) — moderator: an instructional effect differs with it

## Related Claims
- [Effects of the purpose intervention and note were concentrated among nonnative English-speaking students](purpose-intervention-effects-nonnative-english-speakers.md) — possibly the same claim (merge candidate)
- [The combined purpose intervention and note closed the writing performance gap between nonnative and native English speakers](combined-purpose-interventions-closed-nonnative-achievement-gap.md) — related
- [VIP effects did not differ between English language learners and fluent English speakers in the study authors' analyses](vip-no-treatment-language-status-interaction.md) — reports the opposite
- [Stories increase interest in law among non-native speakers but not native speakers](stories-increase-interest-non-native-only.md) — related
- [A purpose lay theory intervention improved writing performance only when paired with a purpose-affording teacher note](purpose-intervention-note-interaction-writing-scores.md) — a broader claim this one bears on
