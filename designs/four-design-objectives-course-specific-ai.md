---
type: design
id: four-design-objectives-course-specific-ai
title: "Four educational design objectives for course-specific AI support: course-specificity, independent learning, transparency and trust, and complementing existing teaching"
description: "The article organises Beacon's educational design around four objectives: providing course-specific academic support aligned with module outcomes; supporting independent learning through explanations and guidance rath..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: andy-gray-2026
    resource: "https://arxiv.org/abs/2609.21600"
    title: "Andy Gray, Jake Hobbs. (2026). Reducing Barriers to Academic Support: Evaluating a Course-Specific RAG System for Addressing Help-Seeking Disparities in Higher Education. arXiv. https://arxiv.org/abs/2609.21600"
    author: Andy Gray, Jake Hobbs
---

# Four educational design objectives for course-specific AI support: course-specificity, independent learning, transparency and trust, and complementing existing teaching

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article organises Beacon's educational design around four objectives: providing course-specific academic support aligned with module outcomes; supporting independent learning through explanations and guidance rather than complete solutions; promoting transparency and trust so students can verify where information originates; and complementing existing teaching practices by enhancing rather than replacing lecturer and tutor interaction. The authors state "RAGwasthereforeadoptednotsimplyasatechnicalsolution,butas aneducationaldesignchoicethatenablesAI‐generatedsupporttore maintransparent,contextuallyrelevant,andalignedwithinstitutional teachingpractices." These objectives informed each stage of development, from knowledge-base construction to interface design.

## Design Implications

### Context
#### Requirements
- Approved teaching materials are treated as the authoritative foundation for all responses, with the LLM functioning as the conversational interface rather than the primary source of knowledge.
#### Constraints
- 

### Target Learners
- higher education students in computing modules

### Learning Goals
- module-aligned academic guidance
- independent learning
- trust and verification of AI-generated explanations

### Claims

- Beacon Course Specific Rag Support System [+S]
- [Students hold cautious trust in the course-specific RAG system, expressing some level of trust but not treating it as an authoritative source and indicating they would verify important information](../claims/cautious-trust-in-course-specific-rag.md) [+W]
- [In an exploratory pilot, students perceived the course-specific RAG system's responses as highly aligned with course materials (89%) and helpful for assessment understanding](../claims/pilot-students-perceive-rag-responses-course-aligned.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Ask the course assistant** (request help): no wiki element named. The student brings module questions to the course-specific AI support aligned with module outcomes.
2. **Receive guidance, not solutions** (scaffold): [Provide guidance](../elements/provide-guidance.md). The system answers with explanations and guidance rather than complete solutions so the student keeps working independently.
3. **Verify where information originates** (verify): [Resource Evaluation](../elements/resource-evaluation.md). The student checks the origins of AI-generated explanations before treating them as trustworthy.
4. **Stay anchored to human teaching** (complement): no wiki element named. The student's use of the support enhances rather than replaces lecturer and tutor interaction.

## Related Designs

- [Course-specific RAG as an intermediary layer between independent study and formal academic support](course-specific-rag-intermediary-support-layer.md)

## Examples
-

## Key Sources
- Andy Gray, Jake Hobbs. (2026). Reducing Barriers to Academic Support: Evaluating a Course-Specific RAG System for Addressing Help-Seeking Disparities in Higher Education. arXiv. https://arxiv.org/abs/2609.21600
