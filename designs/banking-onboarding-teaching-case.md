---
type: design
id: banking-onboarding-teaching-case
title: Banking customer-onboarding teaching case with AI-constrained fraud-screening agent
description: A fictitious retail-bank customer onboarding process (registration, fraud assessment, approval) facing a scalability crisis, deliberately rich in regulatory constraints, knowledge-intensive work, and heterogeneous dat...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: amin-jalali-2026
    resource: "https://arxiv.org/abs/2610.06207"
    title: "Amin Jalali. (2026). AI-Decision Checkpoints for AI-Augmented Business Process Management: Framework and Educational Instantiation. https://arxiv.org/abs/2610.06207"
    author: Amin Jalali
---

# Banking customer-onboarding teaching case with AI-constrained fraud-screening agent

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A fictitious retail-bank customer onboarding process (registration, fraud assessment, approval) facing a scalability crisis, deliberately rich in regulatory constraints, knowledge-intensive work, and heterogeneous data sources. Document B proposes AI agents, prioritizing email-based registration extraction and RAG-based fraud screening; the fraud-screening agent is "deliberately constrained by a known class-imbalance problem (the data science team reports high recall but imperfect precision)". Case materials, module instructions, and datasets are openly available in a GitHub repository.

## Design Implications

### Context
#### Requirements
- Two main documents (Document A as-is process with seven roles; Document B redesign brief) distributed at different course points
#### Constraints
- The fraud agent's class-imbalance problem forces students to reason about when output can be trusted autonomously and when a human must remain in the loop

### Target Learners
- Master-level students with no prior BPM or AI knowledge assumed

### Learning Goals
- designing, implementing, and evaluating AI-augmented process variants across the full lifecycle
- governance concerns such as human-in-the-loop routing and fallback handling

### Claims

- [At the implementation checkpoint, several groups added an explicit human-approval step after encountering local-LLM structured-output reliability limitations](../claims/cp5-human-approval-step-added.md) [+W]
- [Checkpoint artifacts prompted Master-level student groups to revise initial AI overestimates after baseline simulation evidence accumulated](../claims/cp4-evidence-driven-ai-revision.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **As-is case engagement** (orient): [Case Study](../elements/case-study.md). Work with Document A's as-is onboarding process, a fictitious bank facing a scalability crisis.
2. **AI redesign brief** (redesign): no wiki element named. Take up Document B's redesign brief proposing AI agents for registration extraction and fraud screening.
3. **Design and implement variants** (build): no wiki element named. Design and implement AI-augmented process variants across the full lifecycle.
4. **Implementation checkpoint** (checkpoint): no wiki element named. Submit implementation artifacts, with several groups adding an explicit human-approval step after hitting LLM reliability limits.
5. **Baseline simulation** (evidence): [Simulation](../elements/simulation.md). Accumulate baseline simulation evidence on the process variants.
6. **Evidence-driven revision** (revise): [Model Revision](../elements/model-revision.md). Revise initial AI overestimates once checkpoint artifacts and simulation evidence accumulate.
7. **Trust and governance reasoning** (evaluate): no wiki element named. Reason about when agent output can be trusted autonomously and when a human must stay in the loop.

## Related Designs

- [Evolving-artifact course organization: each module's output becomes the next module's input](evolving-artifact-module-chain.md)

## Examples
-

## Key Sources
- Amin Jalali. (2026). AI-Decision Checkpoints for AI-Augmented Business Process Management: Framework and Educational Instantiation. https://arxiv.org/abs/2610.06207
