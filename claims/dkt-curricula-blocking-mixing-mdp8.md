---
type: claim
title: In DKT-based simulated curriculum comparisons, blocking showed a notable advantage over mixing, and deeper-lookahead expectimax curricula (MDP-8) yielded higher predicted knowledge after fewer problems
description: In DKT-based simulated curriculum comparisons, blocking showed a notable advantage over mixing, and deeper-lookahead expectimax curricula (MDP-8) yielded higher predicted knowledge after fewer problems
id: dkt-curricula-blocking-mixing-mdp8
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2015
sources:
  - id: piech-et-al-2015
    resource: "https://arxiv.org/abs/1506.05908"
    title: "Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908"
    author: Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: piech-et-al-2015-2
    resource: "https://arxiv.org/abs/1506.05908"
    title: "Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908"
    author: Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In DKT-based simulated curriculum comparisons, blocking showed a notable advantage over mixing, and deeper-lookahead expectimax curricula (MDP-8) yielded higher predicted knowledge after fewer problems

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In DKT-simulated curriculum comparisons on Assistments data, blocking seemed to have a notable advantage over mixing. [→ Piech et al. 2015](#piech-et-al-2015)
`q2 i?` Expectimax curricula with deeper lookahead (MDP-8) produced higher predicted knowledge after fewer problems than one-exercise-deep planning (MDP-1). [→ Piech et al. 2015 (2)](#piech-et-al-2015-2)

## Evidence

### Piech et al. 2015

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Curriculum comparison on Assistments data evaluated by a particle filter whose probabilities come from a trained DKT model. The article reports that "blocking seemed to have a notable advantage over mixing".

> "In this context blocking seemed to have a notable advantage over mixing."

### Piech et al. 2015 (2)

Chris Piech, Jonathan Spencer, Jonathan Huang, Surya Ganguli, Mehran Sahami, Leonidas Guibas, Jascha Sohl-Dickstein (2015). Deep Knowledge Tracing. arXiv:1506.05908. https://arxiv.org/abs/1506.05908

`q2 · i?` · `design · r2`

Same particle-filter evaluation comparing expectimax planning one exercise deep (MDP-1) against deeper lookahead: deeper lookahead produced "curricula where students have higher predicted knowledge after solving fewer problems (MDP-8)".

> "While blocking performs on par with solving expectimax one exercise deep (MDP-1) if we look further into the future when choosing the next problem we come up with curricula where students have higher predicted knowledge after solving fewer problems (MDP-8)."

## Discussion


## Related Claims
- [In equation solving, SimStudent trained on interleaved-ordering curricula achieved significantly higher step scores than with blocked-ordering curricula](equation-solving-interleaved-significantly-better.md) — reports the opposite
- [A computational model of learning reproduced the direction of two tutor A/B experiments without human training data, but not students' absolute performance](computational-learner-model-predicts-tutor-experiment-direction.md) — reports the opposite
- [BKT is the most efficient knowledge tracing approach overall in simulated online mastery learning, though DKT is more efficient for AS and M problems](bkt-most-efficient-online-mastery-learning.md) — related
