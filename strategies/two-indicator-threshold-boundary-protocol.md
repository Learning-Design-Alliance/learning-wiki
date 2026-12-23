---
type: strategy
id: two-indicator-threshold-boundary-protocol
title: Two-indicator threshold protocol with stricter-signal conflict rule for boundary adjustment
description: "A governance protocol uses two monitored indicators: hallucination rate (proportion of sampled AI-generated claims requiring factual correction, double-coded) and student discrimination competence (proportion of seede..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: tang-l-2026
    resource: "https://doi.org/10.3389/feduc.2026.2004758"
    title: "Tang L, Wang LB, Chen YD and Han G (2026) Dynamic boundary management of generative AI applications in urban planning education: a knowledge-uncertainty framework and an exploratory quasi-experimental study. Front. Educ. 11:2004758. https://doi.org/10.3389/feduc.2026.2004758"
    author: Tang L, Wang LB, Chen YD and Han G
---

# Two-indicator threshold protocol with stricter-signal conflict rule for boundary adjustment

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 1 claim rests on one study

## Description
A governance protocol uses two monitored indicators: hallucination rate (proportion of sampled AI-generated claims requiring factual correction, double-coded) and student discrimination competence (proportion of seeded errors identified against a preset key). Contraction follows the risk indicator alone; expansion requires discrimination competence at the mastery standard 'in two consecutive periods'. When indicators conflict, the stricter signal governs, and missing or unlabeled records are treated as a contracted state with every decision recorded.

## Design Implications

### Context
#### Requirements
- Fixed-interval claim sampling from interaction logs
- two independent reviewers for hallucination checks
- a locally established baseline and an existing mastery standard to recalibrate thresholds
#### Constraints
- Thresholds are operational governance parameters, not estimated effects; the considerable operational overhead (dual-rater panels, knowledge-base curation, verification hours) is non-transferable and must be appraised locally

### Target Learners
- undergraduate students in GenAI-supported professional coursework

### Target Learning Goals
- error-triggered risk control
- capability-gated expansion of GenAI access

## Claims

- [Boundary contraction followed the 15% hallucination trigger and selective expansion followed discrimination competence crossing 0.7, while the hallucination rate followed an inverted-U trajectory](../claims/hallucination-peak-triggered-contraction-and-discrimination-gated-expansion.md) [+M]
- [Restricted-zone value-judgment tasks showed a 31.4% GenAI output error rate versus 7.2% for similar cautious-zone tasks, consistent with but not proving the need for boundary setting](../claims/reverse-boundary-check-error-rate-contrast.md) [+W]

## Related Strategies

- [Mitigation strategies for GenAI challenges in PBL (validation, AI-free periods, equity monitoring)](genai-pbl-challenge-mitigation-strategies.md)
- [Stratified human oversight and verification safeguards for clinical LLM deployment, scaled to task risk](stratified-human-oversight-clinical-llm-deployment.md)
- [Adopt a ≤50% AI-generated content boundary as a practical guideline for classifying work as human-authored](fifty-percent-ai-content-human-authored-boundary.md)

## Examples
-

## Key Sources
- Tang L, Wang LB, Chen YD and Han G (2026) Dynamic boundary management of generative AI applications in urban planning education: a knowledge-uncertainty framework and an exploratory quasi-experimental study. Front. Educ. 11:2004758. https://doi.org/10.3389/feduc.2026.2004758
