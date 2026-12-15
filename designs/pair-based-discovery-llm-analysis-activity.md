---
type: design
id: pair-based-discovery-llm-analysis-activity
title: Pair-based, discovery-oriented LLM analysis activity following an eight-week disciplinary module
description: "The intervention's design combined two pedagogical principles: Vygotsky's Zone of Proximal Development, realized through paired work, and Dewey's learning through experience, realized as an authentic discovery-oriente..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: nicola-brocca-2026
    resource: "https://doi.org/10.1016/j.caeo.2026.100414"
    title: "Nicola Brocca, Davide Garassino. (2026). LLMs in text linguistics teaching: an exploratory study with genAI novices in higher education. Computers and Education Open 11 (2026) 100414. https://doi.org/10.1016/j.caeo.2026.100414"
    author: Nicola Brocca, Davide Garassino
---

# Pair-based, discovery-oriented LLM analysis activity following an eight-week disciplinary module

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The intervention's design combined two pedagogical principles: Vygotsky's Zone of Proximal Development, realized through paired work, and Dewey's learning through experience, realized as an authentic discovery-oriented task without explicit prompt-engineering instruction. Students first completed an eight-week instructional module on text linguistics concepts, then manually analyzed a newspaper article, and finally used an LLM to verify their analysis, creating their own prompts and comparing AI-generated analysis with their own. The authors report that "students completed the assignment in pairs, allowing them to discuss prompting strategies, compare interpretations of LLM outputs, and jointly construct solutions". The activity was part of the course exam program and completed at home over two weeks.

## Design Implications

### Context
#### Requirements
- Prior instructional module building the disciplinary knowledge needed to evaluate LLM outputs
- access to LLMs via chatbot interfaces
#### Constraints
- Without expert scaffolding, students' prompting strategies remained limited, with little use of few-shot prompting or in-context examples

### Target Learners
- undergraduate students in multilingual communication
- genAI novices

### Learning Goals
- anaphoric relation reconstruction
- discourse connective analysis
- critical evaluation of AI-generated outputs

### Claims
- [Output Evaluation Competence Gains](../claims/output-evaluation-competence-gains.md) [+M]
- [Novice Overgeneralization Llm Incapability](../claims/novice-overgeneralization-llm-incapability.md) [~M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): students first commit to their own manual analysis of the newspaper article, then juxtapose it with the LLM-generated analysis and critically adjudicate the two in pairs

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Disciplinary module** (build foundations): no wiki element named. Complete an eight-week instructional module on text linguistics concepts to build the knowledge needed to evaluate LLM outputs.
2. **Manual analysis** (apply): [Practice](../elements/practice.md). In pairs, manually analyze a newspaper article and commit to their own analysis before seeing the LLM's.
3. **LLM verification** (verify): [Question Formulation](../elements/question-formulation.md). Create their own prompts, without prompt-engineering instruction, so an LLM verifies their manual analysis.
4. **Compare analyses** (compare): [Comparing Cases](../elements/comparing-cases.md). Set the AI-generated analysis against their own manual analysis of the article.
5. **Paired adjudication** (adjudicate): [Peer Discussion](../elements/peer-discussion.md). Discuss interpretations of LLM outputs and critically adjudicate between the two analyses with a partner.

## Related Designs

- [Eight-week MI module sequence with assignments and compact assessment rubric](eight-week-mi-module-sequence-rubric.md)
- [Ten-week two-phase LLM usage experiment in React programming education](ten-week-two-phase-llm-react-experiment.md)
- [Six-module academic integrity sequence combining values definitions, scenarios, multimodal tasks, quizzes and an integrative final test](fas-six-module-instructional-sequence.md)

## Examples
-

## Key Sources
- Nicola Brocca, Davide Garassino. (2026). LLMs in text linguistics teaching: an exploratory study with genAI novices in higher education. Computers and Education Open 11 (2026) 100414. https://doi.org/10.1016/j.caeo.2026.100414
