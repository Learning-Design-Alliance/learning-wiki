---
type: design
id: ai-decision-checkpoints-framework
title: "AI-decision checkpoints framework: one explicit AI-adoption decision point per BPM lifecycle phase"
description: The framework uses the BPM lifecycle to structure explicit, phase-related decisions about AI adoption across identification, discovery, analysis, redesign, implementation, and monitoring.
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

# AI-decision checkpoints framework: one explicit AI-adoption decision point per BPM lifecycle phase

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The framework uses the BPM lifecycle to structure explicit, phase-related decisions about AI adoption across identification, discovery, analysis, redesign, implementation, and monitoring. At each checkpoint students "identify AI-candidate subprocesses, establishing the baseline, evaluating expected benefits and risks using the analytical instruments of the corresponding lifecycle phase, and documenting a reasoned decision to adopt, adapt, postpone, or reject specific AI components". It decomposes AI adoption from a monolithic yes/no judgment into locally grounded assessments producing a traceable decision trail.

## Design Implications

### Context
#### Requirements
- Each checkpoint aligns with one of the six BPM lifecycle phases and uses that phase's analytical instruments
#### Constraints
- The framework does not prescribe a correct answer at any checkpoint; it foregrounds reasoning quality
- individual checkpoints can be weighted or combined without disrupting the logic

### Target Learners
- Master-level Business Information Systems or Computer Science students
- future process developers

### Learning Goals
- reasoning about AI as a first-class design element of end-to-end processes
- justifying AI adoption decisions with phase-appropriate evidence

### Claims
- [Cp4 Evidence Driven Ai Revision](../claims/cp4-evidence-driven-ai-revision.md) [+M]
- [Cp5 Human Approval Step Added](../claims/cp5-human-approval-step-added.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Identification** (screen): [Decision-Making](../elements/decision-making.md). Open the first explicit AI-adoption checkpoint by identifying AI-candidate subprocesses and documenting a reasoned adopt, adapt, postpone, or reject decision.
2. **Discovery** (baseline): [Decision-Making](../elements/decision-making.md). Establish the baseline at the discovery checkpoint and assess AI candidates using that phase's analytical instruments.
3. **Analysis** (evaluate): [Decision-Making](../elements/decision-making.md). Evaluate expected benefits and risks of AI candidates with the analysis phase's analytical instruments.
4. **Redesign** (decide): [Decision-Making](../elements/decision-making.md). Weigh AI components for the redesigned process and document a reasoned adoption decision without a prescribed correct answer.
5. **Implementation** (adopt): [Decision-Making](../elements/decision-making.md). Make the implementation-phase adoption decision as a locally grounded assessment that extends the traceable decision trail.
6. **Monitoring** (review): [Decision-Making](../elements/decision-making.md). Make the monitoring-phase AI-adoption decision, justifying it with phase-appropriate evidence.

## Related Designs
- 

## Examples
-

## Key Sources
- Amin Jalali. (2026). AI-Decision Checkpoints for AI-Augmented Business Process Management: Framework and Educational Instantiation. https://arxiv.org/abs/2610.06207
