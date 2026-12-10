---
type: strategy
id: adaptive-assessment-binary-decision-knowledge-space
title: Build adaptive knowledge assessment as a deterministic sequence of binary decisions over a knowledge space, with stochastic extensions for real-life use
description: "The article envisions a computer routine providing \"an accurate initial assessment of a student knowledge state, and a constant updating of this assessment\", seen as a crucial component of future CAI systems."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-05
sources:
  - id: doignon-1985
    resource: "https://www.academia.edu/enriched-pdf-links/c33729d7-79eb-4685-bddb-8fa3f9aecd18/related_paper/34723637"
    title: "Doignon, J.-P. & Falmagne, J.-Cl. (1985). Spaces for the assessment of knowledge. International Journal of Man-Machine Studies, 23, 175-196. https://www.academia.edu/enriched-pdf-links/c33729d7-79eb-4685-bddb-8fa3f9aecd18/related_paper/34723637"
    author: "Doignon, J.-P. & Falmagne, J.-Cl"
---

# Build adaptive knowledge assessment as a deterministic sequence of binary decisions over a knowledge space, with stochastic extensions for real-life use

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article envisions a computer routine providing "an accurate initial assessment of a student knowledge state, and a constant updating of this assessment", seen as a crucial component of future CAI systems. The theory presented is deterministic, consistent with assessment by a sequence of binary decisions with no explicit provision for errors. For real-life applications the authors recommend postulating a probability distribution on the set of knowledge states and developing stochastic procedures, to be taken up in subsequent publications.

## Design Implications

### Context
#### Requirements
- A knowledge space formalization of the domain, and a procedure for choosing questions as a function of prior responses
#### Constraints
- The deterministic framework makes no explicit provisions for possible errors committed at any stage; the authors call this a limitation

### Target Learners
- individual students interacting with computer-assisted instruction systems

### Target Learning Goals
- efficient, accurate assessment and updating of a student's knowledge state

### Affordances
- [Knowledge Space Framework Doignon Falmagne](../research-methods/knowledge-space-theory-kst.md)

## Claims

- [Standard tailored testing yields a single number that poorly summarizes a student's knowledge state, motivating set-theoretic assessment](../claims/tailored-testing-single-number-poor-summary.md) [+W]
- [Union-closure may add empirically unencountered states, motivating a weakened join-semilattice axiom](../claims/union-closure-useless-states-join-semilattice.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Doignon, J.-P. & Falmagne, J.-Cl. (1985). Spaces for the assessment of knowledge. International Journal of Man-Machine Studies, 23, 175-196. https://www.academia.edu/enriched-pdf-links/c33729d7-79eb-4685-bddb-8fa3f9aecd18/related_paper/34723637
