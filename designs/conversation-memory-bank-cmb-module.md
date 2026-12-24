---
type: design
id: conversation-memory-bank-cmb-module
title: Conversation Memory Bank (CMB) module for context-coherent dialogue
description: The CMB module addresses context disruption and terminology isolation in instructional chatbots via dynamic context embedding and terminology disambiguation.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: ziqi-liu-and-qian-wang-2026
    resource: "https://doi.org/10.3390/app16031633"
    title: "Ziqi Liu and Qian Wang. (2026). The Application of AI Chatbot System Based on CLIL Concept in the Teaching of Artificial Intelligence Courses. Appl. Sci. https://doi.org/10.3390/app16031633"
    author: Ziqi Liu and Qian Wang
---

# Conversation Memory Bank (CMB) module for context-coherent dialogue

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The CMB module addresses context disruption and terminology isolation in instructional chatbots via dynamic context embedding and terminology disambiguation. It uses OpenAI's text embedding model to convert dialogue text into 768-dimensional vectors; the article states: "Utilize Pinecone technology to construct a database for the storage of dialog history vectors and facilitate similarity retrieval." SQLite serves as a metadata repository logging conversation duration, user identification, and term significance, allowing the model to maintain conversational memory across multiple dialogue rounds. At runtime, retrieved prior conversation segments are prepended to the current question as "dialogue memory" to ensure response coherence.

## Design Implications

### Context
#### Requirements
- OpenAI text embedding model, Pinecone vector database (top_k = 5 similarity search), and SQLite session metadata storage
#### Constraints
- Memory retrieval is limited to the most similar prior conversation segments via a fixed top_k setting

### Target Learners
- students in multi-session, multi-round chatbot terminology learning

### Learning Goals
- maintaining contextual coherence so terms are re-encountered and reinforced across dialogue rounds

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Dialogue round** (converse): no wiki element named. The learner carries on multi-session, multi-round chatbot dialogue to learn terminology.
2. **Memory write** (store): no wiki element named. Dialogue text is embedded into 768-dimensional vectors and stored in the dialog history database.
3. **Memory retrieval** (retrieve): no wiki element named. The most similar prior conversation segments are pulled back for the current turn.
4. **Memory-grounded reply** (respond): no wiki element named. Retrieved segments are prepended to the current question as dialogue memory so the response stays coherent.
5. **Term reinforcement** (reinforce): [Continuous Review](../elements/continuous-review.md). Terms from earlier rounds are re-encountered and reinforced in later dialogue.

## Related Designs
- Clil Tc Ai Chatbot System

## Examples
-

## Key Sources
- Ziqi Liu and Qian Wang. (2026). The Application of AI Chatbot System Based on CLIL Concept in the Teaching of Artificial Intelligence Courses. Appl. Sci. https://doi.org/10.3390/app16031633
