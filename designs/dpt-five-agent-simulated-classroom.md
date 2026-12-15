---
type: design
id: dpt-five-agent-simulated-classroom
title: Five-agent DPT simulated classroom on a static-friction problem
description: "A simulated class of five AI students, each embodying a distinct point of failure in the reasoning process: Davide (Hazards A+B), Elena (Hazard C), Tommaso (Hazard D), Chiara (in transition) and Andrea (a near-expert..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: eugenio-tufino-2026
    resource: "https://huggingface.co/spaces"
    title: "Eugenio Tufino. (2026). A multi-agent AI classroom based on dual-process reasoning hazards: a pilot with prospective physics teachers. https://huggingface.co/spaces"
    author: Eugenio Tufino
---

# Five-agent DPT simulated classroom on a static-friction problem

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A simulated class of five AI students, each embodying a distinct point of failure in the reasoning process: Davide (Hazards A+B), Elena (Hazard C), Tommaso (Hazard D), Chiara (in transition) and Andrea (a near-expert peer). It runs on an LLM via a Gradio application on Hugging Face Spaces, with personas defined entirely in the system prompt, session reset and one-click export of the anonymised conversation log. Named agents respond, with roughly 30% probability a second agent intervenes, and an open question draws two to four responses.

## Design Implications

### Context
#### Requirements
- Requires a valid API key from a supported LLM provider, supplied by the user; no specialised infrastructure or model training is needed.
#### Constraints
- The hazards are reified into stable characters — a deliberate pedagogical simplification the framework itself warns against.
- Participants noted the environment's limits as a proxy for real classrooms: "real students do not ask all those questions".

### Target Learners
- prospective physics teachers in MSc programs

### Learning Goals
- responding in real time to student reasoning with differentiated questioning strategies

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the simulated classroom** (immersion): [Simulation](../elements/simulation.md). Runs as an LLM-powered Gradio app where the learner joins a simulated class on a static-friction problem.
2. **Meet the hazard personas** (misconception surfacing): no wiki element named. Encounters five AI students who each embody a distinct point of failure in the reasoning process.
3. **Respond to student reasoning** (practice): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). Practices responding in real time to the simulated students' reasoning with differentiated questioning strategies.
4. **Agents answer back** (interaction): no wiki element named. Receives replies from the named agents, with a chance a second agent intervenes.
5. **Open questions draw the class out** (elaboration): [Discussion Prompt](../elements/discussion-prompt.md). Poses open questions that draw multiple simulated students into the conversation.
6. **Reset and export the log** (closure): no wiki element named. Resets the session and exports the anonymised conversation log.

## Related Designs

- [Practice-based clinical mastery through progressively challenging simulated encounters](residencyrl-practice-based-clinical-mastery.md)
- [Dual-process reasoning hazards framework with hazard-matched questioning strategies](dpt-hazards-framework-and-matched-questioning.md)

## Examples
-

## Key Sources
- Eugenio Tufino. (2026). A multi-agent AI classroom based on dual-process reasoning hazards: a pilot with prospective physics teachers. https://huggingface.co/spaces
