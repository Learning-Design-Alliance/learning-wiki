---
type: design
id: goodod-guideline-curriculum
title: GoodOD guideline and its implemented ontology-design curriculum
description: The GoodOD guideline is a concise report on good ontology development combining foundations from philosophical ontology and logics with the representational language OWL DL, rooted in the domain top-level ontology Bio...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: boeker-m-2013
    resource: "https://doi.org/10.1371/journal.pone.0061425"
    title: "Boeker M, Jansen L, Grewe N, Röhl J, Schober D, Seddig-Raufie D, Schulz S. (2013). Effects of Guideline-Based Training on the Quality of Formal Ontologies: A Randomized Controlled Trial. PLoS ONE. https://doi.org/10.1371/journal.pone.0061425"
    author: Boeker M, Jansen L, Grewe N, Röhl J, Schober D, Seddig-Raufie D, Schulz S
---

# GoodOD guideline and its implemented ontology-design curriculum

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The GoodOD guideline is a concise report on good ontology development combining foundations from philosophical ontology and logics with the representational language OWL DL, rooted in the domain top-level ontology BioTop; it is intended for consultation rather than as beginner training material. The authors implemented it in a curriculum following a six-step approach designed for medical education, using brief hands-on exercises done individually or in small groups, with classroom lectures minimized to short introductory talks. Each instructional unit lasted 105 minutes, with four units per day over five and a half instruction days, corresponding to 22 units, and modules ordered by inter-module dependence and increasing complexity.

## Design Implications

### Context
#### Requirements
- Targeted learners were restricted to students in life sciences with a background in computer sciences, for whom basic knowledge and skills could be taken for granted
#### Constraints
- The guideline itself is not intended as training material for beginners in the field of ontology engineering

### Target Learners
- students with a domain background in the life sciences and basic knowledge in computer sciences

### Learning Goals
- competence in formal ontology development, including use of top-level ontologies and ontology design patterns

### Claims
- [No Significant Gold Standard Similarity Effect Ontology Training](../claims/no-significant-gold-standard-similarity-effect-ontology-training.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introductory talk** (present foundations): [Direct instruction](../elements/direct-instruction.md). Opens each instructional unit with a short classroom lecture introducing the ontology content.
2. **Hands-on exercise** (apply skills): [Practice](../elements/practice.md). Works through brief ontology-development exercises alone or in a small group within the 105-minute unit.
3. **Progress through modules** (build competence): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Moves through the 22 units in an order set by module dependencies and rising complexity.

## Related Designs
- 

## Examples
-

## Key Sources
- Boeker M, Jansen L, Grewe N, Röhl J, Schober D, Seddig-Raufie D, Schulz S. (2013). Effects of Guideline-Based Training on the Quality of Formal Ontologies: A Randomized Controlled Trial. PLoS ONE. https://doi.org/10.1371/journal.pone.0061425
