---
type: design
id: ai-sp-four-module-system-architecture
title: "Four-module system architecture for AI-SPs: LLM core, affective computing, personality modulation, and safety guardrails"
description: The article describes a system architecture comprising four core modules.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: jia-chuanlin-qi-lulu-2026
    resource: "https://doi.org/10.2196/91050"
    title: "Jia Chuanlin; Qi Lulu. (2026). Digital Standardized Patients: Conceptual Framework for Generative AI–Empowered Medical Education. JMIR Medical Education. https://doi.org/10.2196/91050"
    author: Jia Chuanlin; Qi Lulu
---

# Four-module system architecture for AI-SPs: LLM core, affective computing, personality modulation, and safety guardrails

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes a system architecture comprising four core modules. The LLM core generates "natural language responses consistent with clinical scenarios and patient roles." The affective computing module identifies "emotional cues in learner input (eg, tone, keywords, and empathic expression)." The personality and communication stance modulation module integrates the Big Five personality model and Satir communication stance theory. The safety guardrail and content filtering module ensures responses "do not contain inappropriate content, do not provide medical advice beyond the SP role."

## Design Implications

### Context
#### Requirements
- Medical dialogue–specific prompt engineering to improve medical accuracy and role consistency
- Human-in-the-loop mechanism for sensitive scenarios involving patient safety or ethical boundaries
#### Constraints
- The description remains at the module level rather than complete technical specifications

### Target Learners
- Medical students

### Learning Goals
- Simulated clinical communication practice

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Patient role-play** (practice): [Role-Playing](../elements/role-playing.md). Converses with an AI standardized patient whose replies stay consistent with the clinical scenario and patient role.
2. **Emotional attunement** (sense): no wiki element named. Expresses emotion that the system reads from tone, keywords, and empathic expression.
3. **In-character response** (respond): no wiki element named. Meets a simulated patient whose personality and communication stance follow the Big Five and Satir models.
4. **Guarded dialogue** (constrain): no wiki element named. Practices within safe bounds, with no inappropriate content and no medical advice beyond the SP role.
5. **Human oversight** (escalate): no wiki element named. Encounters human-in-the-loop review when the scenario touches patient safety or ethical boundaries.

## Related Designs

- [On-premise OER-based AI knowledge-base assistant system for computer science education](on-premise-oer-knowledge-base-assistant-system.md)
- [Intelligent tutoring systems as three-model architectures operationalizing formative assessment](its-three-core-components-architecture.md)

## Examples
-

## Key Sources
- Jia Chuanlin; Qi Lulu. (2026). Digital Standardized Patients: Conceptual Framework for Generative AI–Empowered Medical Education. JMIR Medical Education. https://doi.org/10.2196/91050
