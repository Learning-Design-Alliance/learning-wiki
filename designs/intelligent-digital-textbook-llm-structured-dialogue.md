---
type: design
id: intelligent-digital-textbook-llm-structured-dialogue
title: Intelligent digital textbook framework with LLM-powered structured dialogue for reading comprehension support
description: The learning engineer collaborators are developing a framework for intelligent digital textbooks augmented with AI capabilities.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: adam-coscia-2026
    resource: "https://arxiv.org/abs/2608.04006"
    title: "Adam Coscia, Sujata Duwal, Langdon Holmes, Scott Crossley, and Alex Endert. (2026). Calibrating Trustworthiness: Co-Designing Metrics and Visualizations for Evaluating LLMs in Education. https://arxiv.org/abs/2608.04006"
    author: Adam Coscia, Sujata Duwal, Langdon Holmes, Scott Crossley, and Alex Endert
---

# Intelligent digital textbook framework with LLM-powered structured dialogue for reading comprehension support

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The learning engineer collaborators are developing a framework for intelligent digital textbooks augmented with AI capabilities. Learners write a summary after reading each page, scored by a finetuned ModernBERT model. If below the passing threshold, a structured dialogue sequence triggers: the learner re-reads a selected passage, then the LLM agent Llama3 generates a self-explanation reading training question, followed by a follow-up question and summary revision advice grounded in the passage and dialogue.

## Design Implications

### Context
#### Requirements
- Smaller, local LLMs are used to enable lower cost, private deployments with protected student data
#### Constraints
- Smaller models often struggle to follow prompt instructions in the same way larger, proprietary models do

### Target Learners
- K-12 and higher education students reading digital textbooks

### Learning Goals
- reading comprehension through self-explanation
- summary writing and revision

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Read page** (present content): no wiki element named. The learner reads a page of the intelligent digital textbook.
2. **Write summary** (prompt synthesis): [Summarization and Synthesis](../elements/summarization-and-synthesis.md). The learner writes a summary of the page in their own words.
3. **Score summary** (assess mastery): [Assess performance](../elements/assess-performance.md). A finetuned ModernBERT model scores the summary against a passing threshold.
4. **Re-read passage** (re-engage): no wiki element named. Having fallen below threshold, the learner re-reads a selected passage from the page.
5. **Self-explanation question** (scaffold explanation): [Structured Questioning](../elements/structured-questioning.md). The LLM agent Llama3 generates a self-explanation reading training question for the learner.
6. **Follow-up and revision advice** (advise revision): [Provide Feedback](../elements/provide-feedback.md). The learner receives a follow-up question and summary revision advice grounded in the passage and dialogue.

## Principles Applied
- [Prompted Self-Explanation](../principles/prompted-self-explanation.md)

## Related Designs

- [GraphRAG textbook knowledge retrieval for grounded tutoring](graphrag-textbook-retrieval-math-tutor.md)
- [Retrieval-augmented generative AI learning platform for construction education](rag-generative-ai-platform-construction-education.md)

## Examples
-

## Key Sources
- Adam Coscia, Sujata Duwal, Langdon Holmes, Scott Crossley, and Alex Endert. (2026). Calibrating Trustworthiness: Co-Designing Metrics and Visualizations for Evaluating LLMs in Education. https://arxiv.org/abs/2608.04006
