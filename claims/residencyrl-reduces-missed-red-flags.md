---
type: claim
title: "RL training in simulated consultations lowers an AI medical agent's missed red flag rate by about a third (45.5% to 31.5%) on simulated adversarial cases"
description: "RL training in simulated consultations lowers an AI medical agent's missed red flag rate by about a third (45.5% to 31.5%) on simulated adversarial cases"
id: residencyrl-reduces-missed-red-flags
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-05
sources:
  - id: liévin-2026
    resource: "https://doi.org/10.48550/arxiv.2608.07418"
    title: "Liévin, V., Schmidgall, S., Strother, T., Bijamov, A., Goel, A., Palepu, A., Park, C., Balazadeh, V., Sun, M. W., Guerard, M., Chen, J., Steiner, D., Dhillon, V., Azar, I., Mehta, A., Spetsieris, N., Shah, S., Abdelrahim, M., Dahiya, A., Liu, Y., Chou, K., Matias, Y., Hassidim, A., Webster, D. R., Le, Q. V., Hadsell, R., Barral, J., Radebaugh, C., Faust, A., Azizi, S., Schaekermann, M., Chen, P.-H. C., Tu, T., Racz, D., & Yang, L. (2026). ResidencyRL: Reinforcement Learning in Simulated Clinical Environments. arXiv. https://arxiv.org/abs/2608.07418 [doi:10.48550/arxiv.2608.07418](https://doi.org/10.48550/arxiv.2608.07418)"
    author: "Liévin, V., Schmidgall, S., Strother, T., Bijamov, A., Goel, A., Palepu, A., Park, C., Balazadeh, V., Sun, M. W., Guerard, M., Chen, J., Steiner, D., Dhillon, V., Azar, I., Mehta, A., Spetsieris, N., Shah, S., Abdelrahim, M., Dahiya, A., Liu, Y., Chou, K., Matias, Y., Hassidim, A., Webster, D. R., Le, Q. V., Hadsell, R., Barral, J., Radebaugh, C., Faust, A., Azizi, S., Schaekermann, M., Chen, P.-H. C., Tu, T., Racz, D., & Yang, L."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# RL training in simulated consultations lowers an AI medical agent's missed red flag rate by about a third (45.5% to 31.5%) on simulated adversarial cases

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-05 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` Under adversarial conditions, the ResidencyRL-trained agent missed red flags in 31.5% of 200 simulated cases, against 45.5% for the base model, a relative reduction of 31%. [→ Liévin 2026](#lievin-2026)

## Evidence

### Liévin 2026

Liévin, V., Schmidgall, S., Strother, T., Bijamov, A., Goel, A., Palepu, A., Park, C., Balazadeh, V., Sun, M. W., Guerard, M., Chen, J., Steiner, D., Dhillon, V., Azar, I., Mehta, A., Spetsieris, N., Shah, S., Abdelrahim, M., Dahiya, A., Liu, Y., Chou, K., Matias, Y., Hassidim, A., Webster, D. R., Le, Q. V., Hadsell, R., Barral, J., Radebaugh, C., Faust, A., Azizi, S., Schaekermann, M., Chen, P.-H. C., Tu, T., Racz, D., & Yang, L. (2026). ResidencyRL: Reinforcement Learning in Simulated Clinical Environments. arXiv. https://arxiv.org/abs/2608.07418 [doi:10.48550/arxiv.2608.07418](https://doi.org/10.48550/arxiv.2608.07418)

`q2 · i?` · `causal · r1`

Held-out adversarial safety evaluation comparing the ResidencyRL-trained agent to the base model on missed safety-critical red flags. The article reports the agent "reduces missed red flag rates by approximately one third" and frames this as mitigation of premature closure, the most common source of diagnostic error. The 200 cases per arm came from the same scenario generator and automated rubric used in training, and the patients were simulated. No standardised effect size is printed.

> "Under adversarial conditions, the agent reduces missed red flag rates by approximately one third, demonstrating rigorous mitigation of premature closure."

## Discussion


## Related Claims
- [Multi-turn RL training in simulated clinical encounters improves diagnostic accuracy under adversarial conditions, raising rubric-based accuracy from 81.0% to 88.0%](residencyrl-improves-adversarial-diagnostic-accuracy.md) — related
- [Multi-strategy adversarial evaluation lowers RPLA robustness scores by 0.174–0.203 points relative to a single-strategy baseline across three personas](multi-strategy-adversarial-testing-lowers-rpla-robustness.md) — related
- [Procedural competencies from simulation-based RL training generalize to out-of-domain benchmarks including AMIE Mx, AgentClinic, and CRAFT-MD](residencyrl-generalizes-out-of-domain.md) — related
- [Blinded board-certified clinicians prefer the RL-trained agent in 87.6% of side-by-side comparisons for overall clinical impression](residencyrl-clinician-preference-side-by-side.md) — related
- [Premature closure occurred significantly more often in group W than group S, and confidence differed across groups](premature-closure-more-likely-group-w.md) — related
