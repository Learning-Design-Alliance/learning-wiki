---
type: strategy
id: three-question-ai-clinical-governance-strategy
title: Three-question clinical governance cycle for deployed AI tools
description: "The review frames institutional governance of a deployed AI tool around three questions: what it is permitted to do, how its output is checked against the standard of care, and what happens when it is wrong."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-17
sources:
  - id: gusdorf-j-2026
    resource: "https://doi.org/10.1016/j.clinme.2026.100675"
    title: "Gusdorf J, Brodeur P, Koshy JM. (2026). Artificial intelligence in inpatient medicine: Skills for the hospital physician. Clinical Medicine. https://doi.org/10.1016/j.clinme.2026.100675"
    author: Gusdorf J, Brodeur P, Koshy JM
---

# Three-question clinical governance cycle for deployed AI tools

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 review), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The review frames institutional governance of a deployed AI tool around three questions: what it is permitted to do, how its output is checked against the standard of care, and what happens when it is wrong. The first is answered at deployment "by a clinical safety case and a named clinical lead"; the second by audit — a sample of output drawn at intervals and after every model update, read against the source record and the relevant national guideline, with the error rate reported back to users; the third by accountability placed with the clinician who acts on the output.

## Design Implications

### Context
#### Requirements
- A clinical safety case and named clinical lead at deployment
- Periodic audit samples drawn after every model update
- A reporting route so an error found once is not found again
#### Constraints
- Performance can change with each model update, so audit must be repeated

### Target Learners
- hospital physicians
- institutional clinical governance leads

### Target Learning Goals
- safe oversight of deployed AI tools
- institutional accountability for AI-assisted care

## Claims

- [Omission is the characteristic failure mode of AI-generated hospital summaries and is invisible to page-only review](../claims/omission-characteristic-error-ai-summaries.md) [+W]
- [AI-literacy training does not fully protect physicians from automation bias when given erroneous AI suggestions](../claims/automation-bias-persists-despite-ai-literacy-training.md) [+W]
- [AI tools risk widening care-quality gaps because performance in one population does not transfer to populations under-represented in training data](../claims/ai-benefits-unevenly-distributed-population-transfer.md) [+W]

## Related Strategies

- [Institutional governance should establish practical conditions supporting AI literacy, learner agency, and critical evaluation rather than relying on prohibition and detection](governance-beyond-prohibition-detection.md)
- [Establish comprehensive institutional AI governance frameworks including task forces, roadmaps, and transparent policies](institutional-ai-governance-framework-strategy.md)
- [Deployment-anchored continuing professional development for physician AI skills](deployment-anchored-ai-cpd-strategy.md)
- [Structured LLM utilization guidelines with permitted and prohibited uses and logged supervision](llm-utilization-guidelines-permitted-prohibited-uses.md)

## Examples
-

## Key Sources
- Gusdorf J, Brodeur P, Koshy JM. (2026). Artificial intelligence in inpatient medicine: Skills for the hospital physician. Clinical Medicine. https://doi.org/10.1016/j.clinme.2026.100675
