---
type: design
id: critics-three-component-ecosystem
title: CRITICS three-component ecosystem for cross-lingual scientific knowledge transfer
description: "The CRITICS approach integrates machine translation and educational technology as a three-component system: an LLM-based scientific document translation system, a Teaching and Learning Sequence (TLS) generator, and an..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: agerri-2026
    resource: "https://www.hitz.eus/critics"
    title: "Agerri, R., Aldabe, I., Cabrio, E., Cieliebak, M., Deriu, J., Flores, M., Kapočiūtė-Dzikienė, J., Kuizinienė, D., Rico, A., Ruiz-González, A., Soroa, A., Vaškevičius, M. and Villata, S. (2026). CRITICS - Critical Science Without Borders: Language Models to Promote Critical Thinking in Science Education. SEPLN 2026. https://www.hitz.eus/critics"
    author: Agerri, R., Aldabe, I., Cabrio, E., Cieliebak, M., Deriu, J., Flores, M., Kapočiūtė-Dzikienė, J., Kuizinienė, D., Rico, A., Ruiz-González, A., Soroa, A., Vaškevičius, M. and Villata, S
---

# CRITICS three-component ecosystem for cross-lingual scientific knowledge transfer

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The CRITICS approach integrates machine translation and educational technology as a three-component system: an LLM-based scientific document translation system, a Teaching and Learning Sequence (TLS) generator, and an LLM-based automatic assessor. The components are placed in "a continuous improvement loop where assessments feed back into translation quality, teaching resource development, and assessment criteria refinement". The system aims to translate scientific content and transform it into educationally meaningful resources with built-in assessment capabilities.

## Design Implications

### Context
#### Requirements
- LLMs adapted to the translation, argumentation and assessment tasks
- machine-translated scientific knowledge as input for generating education materials in students' native languages
#### Constraints
- The project will comply with TRL 5, technology validated in relevant environments, with qualitative evaluation by domain experts
- focuses on natural sciences (biology, chemistry, physics) and Artificial Intelligence

### Target Learners
- science students in higher education reading in Basque, Lithuanian, French or German

### Learning Goals
- scientific literacy
- evidence-based argumentation
- critical thinking in science

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Native-language scientific content** (translate): no wiki element named. Reads scientific knowledge machine-translated into their native language.
2. **Structured TLS resources** (instruct): no wiki element named. Learns from structured educational resources generated from the translated scientific literature.
3. **Automatic assessment** (assess): [Assess performance](../elements/assess-performance.md). Is assessed by the LLM-based automatic assessor built into the resources.
4. **Improvement loop** (iterate): no wiki element named. Continues the cycle as assessment results feed back into translation, resources, and criteria.

## Related Designs

- [Teaching and Learning Sequence (TLS) generator transforming translated scientific literature into structured educational resources](tls-generator-translated-scientific-literature.md)

## Examples

- [CRITICS](../products/critics.md): the project's product page, describing its LLM-based scientific document translation system

## Key Sources
- Agerri, R., Aldabe, I., Cabrio, E., Cieliebak, M., Deriu, J., Flores, M., Kapočiūtė-Dzikienė, J., Kuizinienė, D., Rico, A., Ruiz-González, A., Soroa, A., Vaškevičius, M. and Villata, S. (2026). CRITICS - Critical Science Without Borders: Language Models to Promote Critical Thinking in Science Education. SEPLN 2026. https://www.hitz.eus/critics
