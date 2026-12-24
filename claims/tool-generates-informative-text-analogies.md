---
type: claim
title: "In its developers' own trials, a GPT-4 tool wrote informative text analogies for STEM concepts, but its image versions often left out parts of the analogy"
description: "In its developers' own trials, a GPT-4 tool wrote informative text analogies for STEM concepts, but its image versions often left out parts of the analogy"
id: tool-generates-informative-text-analogies
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-19
evidence_strength: weak
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: cao-2023
    resource: "https://doi.org/10.48550/arXiv.2308.10454"
    title: "Cao, C., Ding, Z., Lee, G.-G., Jiao, J., Lin, J., & Zhai, X. (2023). Elucidating STEM Concepts through Generative AI: A Multi-modal Exploration of Analogical Reasoning. arXiv preprint. [doi:10.48550/arXiv.2308.10454](https://doi.org/10.48550/arXiv.2308.10454)"
    author: "Cao, C., Ding, Z., Lee, G.-G., Jiao, J., Lin, J., & Zhai, X."
    q: 1
    i: "?"
    kind: design
    rigour: 1
---

# In its developers' own trials, a GPT-4 tool wrote informative text analogies for STEM concepts, but its image versions often left out parts of the analogy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r1` · `q1`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q1 i?` The developers judged the tool proficient at writing text analogies, such as objects in object-oriented programming as Lego bricks, but the generated images frequently failed to show every component of the analogy. [→ Cao 2023](#cao-2023)

## Evidence

### Cao 2023

Cao, C., Ding, Z., Lee, G.-G., Jiao, J., Lin, J., & Zhai, X. (2023). Elucidating STEM Concepts through Generative AI: A Multi-modal Exploration of Analogical Reasoning. arXiv preprint. [doi:10.48550/arXiv.2308.10454](https://doi.org/10.48550/arXiv.2308.10454)

`q1 · i?` · `design · r1`

Preliminary look at the prototype's output by its developers, reported as specific cases with no learners, raters or comparison. The authors state the tool was "proficient in generating informative text-based analogies from STEM concepts", citing the OOP Lego-brick example. Images were weaker: a water-tank analogy for electric current lacked the connecting tube, and moving versions were hard to make convey the flow.

> "In the initial phase, our trials revealed that our tool was proficient in generating informative text-based analogies from STEM concepts."

## Discussion
Problems in the article itself, found on checking this page against it: The abstract says the system is examined through a randomised A/B/C test of learning gains, but the article reports no such test and names a learner study as future work.

## Related Claims
- [CS/SE educators rate ANVIL analogies highly and animations as generally faithful, with disagreement concentrated in borderline and visual-clarity judgments](anvil-educator-ratings-analogy-animation-quality.md) — related
- [Educators view ANVIL as a creative collaborator requiring instructor control and editability, not an autonomous content creator](anvil-educators-instructor-control-editability.md) — related
- [Image generation frequently failed to represent all components of multi-component STEM analogies](image-generation-misses-analogy-components.md) — related
- [Creating dynamic visual analogies posed challenges in devising suitable transitions or motions](dynamic-analogy-motion-challenges.md) — related
