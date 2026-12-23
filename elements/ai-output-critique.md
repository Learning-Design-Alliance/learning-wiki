---
type: element
id: ai-output-critique
title: "AI Output Critique"
description: "Learners evaluate AI-generated output against criteria and decide what to adopt, adapt, regenerate or reject."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# AI Output Critique

> **Element** · [All elements](index.md)
> **Evidence** · 16 claims (7 for, 5 mixed, 4 against) · 19 studies (5 qualitative, 5 design, 4 theoretical, 3 causal, 2 review), `q1`–`q3` · 0 of 19 report an effect size · 13 claims rest on one study

## Description

AI Output Critique is a step in which learners examine an AI-generated output (an answer, draft, explanation, feedback or worked example) against stated criteria. They then decide what to do with it: **adopt** it as is, **adapt** it by editing or correcting, **regenerate** it with a changed prompt or instruction, or **reject** it. The output is treated as a draft to be judged, not an answer to be accepted. Learners write down their judgment, giving the criterion used, the evidence for it and the decision taken.

The element sits between getting AI output and committing to a final product. It usually follows a prompting or generation step and precedes [Revision](../elements/revision.md) or [Submission](../elements/submission.md). In assessed settings the critique can be a visible, gradable artefact. It can be done individually, in discussion or as a written annotation. No claim in this wiki tests the four-way adopt/adapt/regenerate/reject decision format as such. The claims below bear on critique, rejection and verification of AI output more generally.

## Design Implications

### Context

#### Requirements

- Criteria are stated before critique begins, ideally from [Criteria Development](../elements/criteria-development.md), so judgments rest on shared standards and not on impressions. Educator review in one study addressed a set of criteria and caught a self-contradictory worked example before delivery ([educator review caught a contradiction](../claims/educator-review-seven-criteria-caught-contradiction.md) [+M]).
- Learners have the AI output in front of them, plus their own view of the task (a self-assessment, a draft or an expected answer) to compare against. Comparing AI feedback with their own observations led participants to disagree with some suggestions ([comparative evaluation](../claims/ai-comparative-evaluation-critical-reading.md) [+M]).
- Learners record a decision and a reason for each output or part of an output. In one assessment design, the required source trace, interaction evidence, revised answer and justification made AI use visible and assessable ([X1-X2-X3 structure](../claims/x123-made-ai-use-visible-assessable.md) [+W]).
- Learners have a way to act on the decision: re-prompt, edit by hand, or discard. This links to [Revision](../elements/revision.md).
- Proposal, untested here: give learners a route to an independent check, such as course materials, a peer or the instructor, rather than asking the same AI to verify itself.

#### Constraints

- AI output may be imprecise, distorted or fabricated, which is why it needs verification. The support is a normative argument, not a tested result ([AI outputs require verification](../claims/ai-outputs-require-teacher-verification.md) [-W]).
- Using an AI model as the critic is risky. One report found AI models acted as "yes people" and humans struggled to agree on rubrics for automated evaluation ([AI evaluating AI is challenging](../claims/ai-evaluating-ai-outputs-challenging.md) [-M]). A second-hand report found ChatGPT as an evaluator summarised well, identified weaknesses poorly and preferred its own writing ([ChatGPT as evaluator](../claims/chatgpt-adjusted-proposals-lower-grades.md) [-W]).
- Quality varies, so learners cannot assume the AI is wrong or right. In an autoethnographic account, ChatGPT 3.5's corrections of a learner's summary were wrong or misleading ([ChatGPT 3.5 corrections](../claims/chatgpt-35-corrections-wrong-or-misleading.md) [-W]). Human raters beat ChatGPT on four of five feedback components, while ChatGPT did better on criteria-based feedback ([human vs ChatGPT feedback](../claims/chatgpt-feedback-quality-versus-human-raters.md) [~M]). Teachers judged generated scaffolds relevant and of similar quality to their own, though some needed editing for wording ([scaffold quality](../claims/concept-catalyst-scaffold-quality-relevant-but-needs-editing.md) [~M]).
- Critical engagement is uneven. Examination of AI output grew over learning cycles, but some participants kept seeking confirmation from AI ([uneven critical evaluation](../claims/critical-evaluation-of-ai-outputs-increased-unevenly.md) [~M]). Depth of engagement is also reported to depend on prior knowledge ([engagement and prior knowledge](../claims/active-ai-engagement-depends-on-prior-knowledge.md) [~M]).
- Generated assessment items frequently needed faculty correction, so critique time must be budgeted ([AI items need correction](../claims/genai-assessment-items-draft-generator-quality-assurance.md) [~M]).

### Target Learners

- Learners who use AI tools for drafting, answering or feedback and who have enough domain knowledge to judge the output. Those with less knowledge will need more scaffolding, given the dependence on prior knowledge noted above.
- Learners who defer to AI and need practice challenging it. The uneven-growth finding suggests confidence matters.
- Teachers and educators reviewing AI-generated materials. Teachers in one study treated AI as a provisional thinking partner whose outputs needed adaptation ([provisional thinking partner](../claims/ai-provisional-thinking-partner-iterative-design.md) [+M]).

### Target Learning Goals

- Judge AI output against explicit criteria and give reasons for the judgment.
- Spot errors, contradictions and unsupported claims in AI output.
- Decide selectively what to adopt, adapt, regenerate or reject, while keeping ownership of the work.
- Recognise that AI is fallible and build a habit of critical reading.
- Explain and justify AI use as part of assessed work.

### Affordances

- Supports [Reflection](../principles/reflection.md): in coded responses to LLM feedback, evidence of reflection was found in most responses ([deep engagement with LLM feedback](../claims/deep-engagement-llm-feedback-reflection-rebuttal-acceptance.md) [+M]).
- Serves [Technology Augments, Not Supplants, Processes](../principles/technology-augments-not-supplants-processes.md): learners filtered and selectively adopted AI feedback while keeping pedagogical agency ([selective filtering of AI feedback](../claims/learners-selectively-filter-ai-feedback-agency.md) [+M]).
- Supports [Assessment for Learning](../principles/assessment-for-learning.md) and [Formative Assessment](../principles/formative-assessment.md): critique records show what learners understand. In a descriptive audit of complete response triads, most contained an explicit technical critique or correction of the sourced answer ([X1-X2-X3 structure](../claims/x123-made-ai-use-visible-assessable.md) [+W]).
- Works with [Scaffolding](../principles/scaffolding.md): criteria lists, prompts to compare against one's own view, and decision labels can structure the critique. This is a design proposal and is not tested directly here.
- Shifts assessment emphasis from the quality of AI text towards articulating tasks, justifying choices and evaluating AI behaviour. This is a design recommendation only ([assessment shift](../claims/assessment-shift-task-articulation-over-text-quality.md) [+W]).

### Claims

- [Comparative evaluation of AI output](../claims/ai-comparative-evaluation-critical-reading.md) [+M]: comparing AI output with one's own judgment taught students that AI is not infallible and reinforced critical reading.
- [Deep engagement with LLM feedback](../claims/deep-engagement-llm-feedback-reflection-rebuttal-acceptance.md) [+M]: coded student responses showed reflection, rebuttal and acceptance in the large majority, so students made active decisions about what to accept or rebut.
- [Selective filtering](../claims/learners-selectively-filter-ai-feedback-agency.md) [+M]: learners did not adopt AI feedback passively but filtered it and incorporated suggestions selectively.
- [Provisional thinking partner](../claims/ai-provisional-thinking-partner-iterative-design.md) [+M]: teachers adapted AI outputs iteratively and did not simply copy them.
- [Educator review caught a contradiction](../claims/educator-review-seven-criteria-caught-contradiction.md) [+M]: review against criteria caught a self-contradictory worked example before delivery.
- [X1-X2-X3 structure](../claims/x123-made-ai-use-visible-assessable.md) [+W]: a response format requiring source trace, revised answer and justification made AI use visible and assessable.
- [Assessment shift](../claims/assessment-shift-task-articulation-over-text-quality.md) [+W]: a proposed move to assess task articulation and reflexive evaluation of AI behaviour; not a tested result.
- [Uneven critical evaluation](../claims/critical-evaluation-of-ai-outputs-increased-unevenly.md) [~M]: critical examination grew across cycles, but unevenly, and some learners kept seeking AI confirmation.
- [Engagement and prior knowledge](../claims/active-ai-engagement-depends-on-prior-knowledge.md) [~M]: active engagement with AI output is linked to prior knowledge; the evidence is second-hand.
- [Human vs ChatGPT feedback](../claims/chatgpt-feedback-quality-versus-human-raters.md) [~M]: AI feedback quality is mixed relative to trained humans, so each output needs judging.
- [Scaffold quality](../claims/concept-catalyst-scaffold-quality-relevant-but-needs-editing.md) [~M]: generated scaffolds were judged relevant but some needed editing.
- [AI items need correction](../claims/genai-assessment-items-draft-generator-quality-assurance.md) [~M]: generated assessment items frequently needed faculty correction.
- [AI evaluating AI is challenging](../claims/ai-evaluating-ai-outputs-challenging.md) [-M]: using AI to judge AI output was often challenging.
- [ChatGPT 3.5 corrections](../claims/chatgpt-35-corrections-wrong-or-misleading.md) [-W]: corrections of a learner's text were wrong or misleading in one autoethnographic account.
- [ChatGPT as evaluator](../claims/chatgpt-adjusted-proposals-lower-grades.md) [-W]: second-hand report that ChatGPT identifies weaknesses poorly and prefers its own writing.
- [AI outputs require verification](../claims/ai-outputs-require-teacher-verification.md) [-W]: AI content may be imprecise or fabricated and should be treated as a preliminary draft.

## Related Elements

- [Criteria Development](../elements/criteria-development.md): supplies the criteria the critique applies.
- [Review](../elements/review.md): a general review step that critique of AI output can be an instance of or feed into.
- [Revision](../elements/revision.md): the usual follow-on for outputs learners decide to adapt or regenerate.
- [Self-Assessment](../elements/self-assessment.md): a learner's own judgment to compare against AI output.
- [Submission](../elements/submission.md): the point at which the critique record and final work can be handed in.
- [AI-powered MTSS intervention plan generator](../elements/ai-mtss-plan-generator-reviewable-recommendations.md): an example of AI output that educators review and edit.
- [ChatGPT as a lesson-adaptation and brainstorming tool](../elements/chatgpt-teacher-lesson-planning-tool-element.md): a source of AI output teachers must evaluate and adapt.

## Examples

- Patterns that use this element are listed in the reverse index.
- [Structured ChatGPT use sequence: generate ideas with AI, develop ideas without AI, then compare own writing with ChatGPT output](../strategies/generate-develop-compare-chatgpt-sequence-strategy.md)

## Key Sources
- Rummel, N., Nachtigall, V., & Panadero, E. (2026). “With a Thermomix You Lose the Ability to Cook”: A Kitchen Machine Analogy for Applications of Generative AI in Education. https://arxiv.org/abs/2609.09856 [doi:10.48550/arxiv.2609.09856](https://doi.org/10.48550/arxiv.2609.09856)
- Jessica L. Parker, Veronica M. Richard, Alexandra Acabá, Sierra Escoffier, Stephen Flaherty, Shannon Jablonka, Kimberly P. Becker. (2025). Negotiating Meaning with Machines: AI's Role in Doctoral Writing Pedagogy. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00425-x
- ai-eval
- Landa-Blanco M 2026
- Landa-Blanco M 2026 (2)
- Hochberg N and Waitzman R (2026). From information providers to learning designers: heutagogical teaching practices in AI-enhanced education. Front. Educ. 11:1905833. https://doi.org/10.3389/feduc.2026.1905833
- Laurence Dierickx, Fredrik Bjerknes, Andreas L. Opdahl, Carl-Gustav Lindén. (2026). A Taxonomy of LLM-Supported Tasks for Critical AI Literacy in Journalism. Postdigital Science and Education. https://doi.org/10.1007/s42438-026-00690-0
- Ana Stojanov. (2023). Learning with ChatGPT 3.5 as a more knowledgeable other: an autoethnographic study. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-023-00404-7
- Knapen, J. H., Boffin, H. M. J., Chamba, N., Chamba, N. (2025). How to write competitive proposals and job applications. [doi:10.1038/s41550-025-02593-9](https://doi.org/10.1038/s41550-025-02593-9)
- Steiss, Jacob; Tate, Tamara; Graham, Steve; Cruz, Jazmin; Hebert, Michael; Wang, Jiali; Moon, Youngsun; Tseng, Waverly; Warschauer, Mark. (2023). Comparing the Quality of Human and ChatGPT Feedback on Students' Writing. https://eric.ed.gov/?q=Comparing+the+Quality+of+Human+and+ChatGPT+Feedback+on+Students+Writing [doi:10.35542/osf.io/ty3em](https://doi.org/10.35542/osf.io/ty3em)
- Mark Feng Teng. (2024). A Systematic Review of ChatGPT for English as a Foreign Language Writing: Opportunities, Challenges, and Recommendations. International Journal of TESOL Studies, 6(3), 36-57. https://doi.org/10.58304/ijts.20240304
- Gennie Mansi, Sunni Newton, Roxanne Moore, Meltem Alemdar, Mark Riedl. (2026). Concept Catalyst: Exploring Scrutable Interfaces to Structure K-12 Teacher Interactions with Generative AI. https://arxiv.org/abs/2606.30590 [doi:10.48550/arxiv.2606.30590](https://doi.org/10.48550/arxiv.2606.30590)
