---
type: design
id: custom-ai-legal-knowledge-base-assistant
title: Custom AI assistants with curated legal knowledge bases, queried in de-identified form
description: "The method's operational key tool in both units was a custom AI built on free-tier platform functionality (Projects in ChatGPT and Claude, Gems in Gemini) loaded with the unit's applicable normative base."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: vinicius-santana-gomes-2026
    resource: "https://arxiv.org/abs/2606.01517"
    title: "Vinicius Santana Gomes. (2026). The Main Barrier to AI Adoption in the Public Sector Is Lack of Training: How a Structured Method Accompanied Productivity Gains in Two Brazilian Government Cases. arXiv. https://arxiv.org/abs/2606.01517"
    author: Vinicius Santana Gomes
---

# Custom AI assistants with curated legal knowledge bases, queried in de-identified form

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The method's operational key tool in both units was a custom AI built on free-tier platform functionality (Projects in ChatGPT and Claude, Gems in Gemini) loaded with the unit's applicable normative base. As the article describes it, "By loading into the custom AI the normative base and the correct documents pertinent to the unit’s subject matter, the public servant obtains answers anchored in that base, with persona and tone configured for the institutional context." At SES/CONT the base comprised ten legal instruments (decrees, normative instructions, laws, manuals); at UCI/SEDET, modular custom AIs were built per recurring subject (e.g., Public Procurement under Law No. 14.133/2021). Queries were made de-identified, under a Data Anonymization Protocol, so submitted content ceases to be personal data under Article 12 of the Brazilian Data Protection Law.

## Design Implications

### Context
#### Requirements
- A curated documentary/normative knowledge base pertinent to the unit's subject matter, loaded into the custom AI before use.
#### Constraints
- Queries must be de-identified: no names, case numbers, or identifiable data of the concrete case enter the tool; conversation-training features are deactivated and temporary conversation modes used.

### Target Learners
- Public servants producing legal and technical administrative documents in internal control units

### Learning Goals
- Drafting legally grounded documents, answering normative questions, and standardizing technical writing without exposing protected data

### Claims
- No Ai Incidents Under Human In The Loop Policy [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Load the curated base** (setup): no wiki element named. Load the unit's normative base and pertinent documents into the custom AI before use.
2. **De-identify the case** (safeguard): no wiki element named. Strip names, case numbers, and identifiable data from the concrete case before it enters the tool.
3. **Query the assistant** (support): [Provide guidance](../elements/provide-guidance.md). Put normative questions and drafting requests to the assistant and get answers anchored in the loaded base.

## Related Designs

- [Seven unit-specific custom GPT chatbots for pharmaceutical science units](seven-co-created-cgpt-chatbots-pharmaceutical-science.md)
- [Hybrid query-resolution platform routing queries across AI assistant, peer layer, curated FAQ corpus and administrator escalation](hybrid-query-resolution-platform-internship-onboarding.md)

## Examples
-

## Key Sources
- Vinicius Santana Gomes. (2026). The Main Barrier to AI Adoption in the Public Sector Is Lack of Training: How a Structured Method Accompanied Productivity Gains in Two Brazilian Government Cases. arXiv. https://arxiv.org/abs/2606.01517
