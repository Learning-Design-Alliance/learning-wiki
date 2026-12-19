---
type: element
id: ai-use-agreement
title: "AI Use Agreement"
description: "States which AI functions are permitted or forbidden for a task and the quality criteria that apply, and has learners declare how they used AI."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# AI Use Agreement

> **Element** · [All elements](index.md)
> **Evidence** · 13 claims (10 for, 3 mixed) · 13 studies (4 design, 3 causal, 3 qualitative, 2 associational, 1 review), `q1`–`q4` · 0 of 13 report an effect size · 12 claims rest on one study

## Description

An AI Use Agreement is a short document, attached to a task, that does two jobs. Before the work starts, it states which AI functions are permitted and which are forbidden for that task, and it sets the quality criteria the work must meet. Examples of functions are explaining concepts, brainstorming, drafting, editing, checking calculations, and completing the whole assignment. After the work, learners declare how they actually used AI. A declaration might list the functions used, the tools used, where the output entered the work, and a starting point or annotated sources they produced themselves.

The element serves two pattern phases. In human-gated AI collaboration, step 1 ("Set criteria and AI role") uses it to define quality criteria and to say exactly what the AI may and may not produce. In declared-use process assessment, step 1 ("Declare terms") uses it so the assessment brief names the permitted AI functions, and students submit a declared starting point, annotated sources, and a declaration of their AI use. Those phases currently refer to the two halves as separate, not-yet-written elements (an AI role contract and an AI use declaration). This page treats them as one element: the rules and the declaration are written together so that the declaration is checked against the rules.

No claim in this wiki tests the AI Use Agreement as an intervention. The claims below bear on its parts: unclear rules, how students describe their use, and how students respond to policy. Anything about format, wording or sequence on this page is a proposal, not an evidenced result.

## Design Implications

### Context

#### Requirements

- A task-level list of AI functions marked permitted, forbidden, or permitted with conditions. The list should be specific enough that a learner can classify a given use without guessing (proposal). The claim on [unclear expectations](../claims/assessment-validity-over-detection.md) [+M] links disallowed use to unclear expectations and time pressure, which supports spelling out the rules.
- Stated quality criteria for the work product, so learners know what the AI-assisted output must achieve and who is accountable for it (proposal, from the human-gated-ai-collaboration phase).
- A declaration format that can be completed quickly and consistently. For example, it might use fixed function categories plus a free-text field. Coding of student declarations into functional categories has been done in a physics case study ([declaration coding](../claims/genai-use-functions-shift-toward-feedback-across-assessments.md) [+M]).
- A place where the agreement is published and where declarations are submitted. A [Learning Management System](../elements/learning-management-systems.md) is the obvious candidate (proposal).
- Plain-language explanation of when and why AI use is appropriate. In one story-writing study, four students prompted generative tools without a clear understanding of when or why ([unawareness of rules](../claims/unawareness-of-rules-theme.md) [+M]).

#### Constraints

- Rules differ between courses, and students and educators interpret AI use differently. A generic institution-wide statement is therefore unlikely to settle a given task, and the agreement has to be written per task ([rules vary across courses](../claims/assessment-validity-over-detection.md) [~M]).
- Self-reports can diverge from recorded use. In a randomized experiment, self-reported drafting and editing were lower than log-based rates, though the overall picture was similar. A declaration should not be treated as a complete record of use ([logs vs self-reports](../claims/genai-first-stage-usage-patterns.md) [~M]).
- Compliance with instructions is imperfect. In a randomized peer-feedback study, a few students in the self-generated condition reported using AI despite their instructions ([independent AI use](../claims/ai-group-usage-prompt-then-modify-pattern.md) [~M]).
- Surveyed students favored flexible over restrictive policies, and none supported an outright ban. A blanket prohibition may therefore meet resistance, and permissions tied to specific functions may be better received ([flexible policy preferences](../claims/student-ai-policy-preferences-flexibility.md) [~M]).
- Declarations record use but do not verify it. This page offers no evidence that agreements deter disallowed use (no claim in this wiki tests that).

### Target Learners

- Learners doing tasks where AI tools are available and the boundary between acceptable help and substituted work is not obvious.
- Learners in contexts where rules change from course to course, so they need task-specific terms stated each time.
- Learners who need guidance on purposeful AI use. Students in a co-design study named efficacy in using AI, with clear purposes, as the most frequently mentioned trait for an AI-rich future ([AI-use efficacy](../claims/new-assessment-traits-ai-adoption-pbl.md) [+M]).

### Target Learning Goals

- Judge, for a given task, which uses of AI support the learning and which replace it.
- Account for one's own AI use accurately and in specific terms (proposal).
- Take responsibility for the quality of AI-assisted work, including verification of AI output. Students in a role-rotation course reported checking AI responses against theoretical sources ([verification](../claims/ai-as-support-not-substitute-for-judgment.md) [+M]).
- Possibly: formulate one's own rules for AI use. Students who had formulated such rules performed better on assignments in both conditions of one study ([self-set rules](../claims/self-set-ai-rules-better-assignments.md) [+M]). This is associated with, not caused by, rule-setting, so treat it as a reason to invite learner input rather than a promised effect.

### Affordances

- [Scaffolding](../principles/scaffolding.md): a function-by-function list and a structured declaration give learners a concrete frame for deciding about AI use. Fading the structure over later tasks is a proposal.
- [Technology augments, not supplants, processes](../principles/technology-augments-not-supplants-processes.md): permitted and forbidden functions let the designer keep AI on the supporting side of the task, for example allowing concept explanation while forbidding whole-assignment completion.
- [Assessment for learning](../principles/assessment-for-learning.md) and [formative assessment](../principles/formative-assessment.md): declarations and declared starting points show an instructor how students are working. This supports feedback on process as well as product (proposal).
- [Productive usage guaranteed by design](../principles/productive-usage-guaranteed-by-design.md): writing the intended AI role into the task makes the productive pathway explicit rather than leaving it to individual guesswork.
- [User-centered design for learning](../principles/user-centered-design-for-learning.md): involving students in drafting the terms can make the agreement fit how they work (proposal).

### Claims

- [Unclear expectations](../claims/assessment-validity-over-detection.md) [+M]: disallowed use clustered around routine coursework with time pressure and unclear expectations, and the review frames integrity as partly a design problem. This supports stating terms in advance.
- [Rules unknown](../claims/unawareness-of-rules-theme.md) [+M]: some students prompted AI tools without understanding when or why. This supports explaining the reason for each permission.
- [Declarations are analyzable](../claims/genai-use-functions-shift-toward-feedback-across-assessments.md) [+M]: student declarations could be coded into functional categories. Use shifted from Learning and Formatting under purpose-specific use to Feedback under open use, so the declared policy appears to be associated with what students report doing.
- [Students oppose full completion](../claims/students-oppose-ai-complete-entire-assignments.md) [+M]: in a descriptive survey, most students said AI should never complete entire assignments, and they supported concept explanation and brainstorming. Forbidding full completion while permitting those uses would match these stated attitudes.
- [Flexible policy preference](../claims/student-ai-policy-preferences-flexibility.md) [~M]: students favored flexible policies and none backed a ban, so the agreement should differentiate functions rather than prohibit across the board.
- [Self-reports vs logs](../claims/genai-first-stage-usage-patterns.md) [~M]: self-reported writing uses were lower than logged uses, so declarations may undercount some functions.
- [Draft-then-modify](../claims/ai-group-usage-prompt-then-modify-pattern.md) [~M]: AI-assisted students mostly drafted with AI and then modified the output. A declaration should therefore capture what was generated and what was changed, not only whether AI was used.
- [Self-set rules](../claims/self-set-ai-rules-better-assignments.md) [+M]: students with their own rules for using AI did better on assignments, which suggests inviting learners to add their own rules.
- [Student-written rules](../claims/student-authored-instructor-ai-rules-accountability.md) [+W]: in one class, groups wrote rules for the instructor's own AI use, and the instructor found the result more usable than institutional guidance. This is a practitioner judgment from one exercise, with no learning-outcome claim, so treat it as a lead for co-authoring the agreement.
- [Envisioned purposes](../claims/envisioned-ai-usage-six-purposes-pbl.md) [+M]: students in co-design workshops described AI purposes (automating tedious tasks, supporting divergent thinking, selecting among alternatives, drafting solutions, feedback, guiding learning). These could seed the function list.
- [Transparency concerns](../claims/students-ethical-concerns-ai-publishing.md) [+M]: surveyed students named transparency and academic standards among their main concerns about AI use, which is consistent with a declaration requirement.

## Related Elements

- [Responsible and Acceptable Use Policy drafting guide organized by the six topics](../elements/rapid-aup-drafting-guide-six-topics.md): institution-level policy that a task-level agreement would sit under or refine.
- [Glossary of Artificial Intelligence Terms for Educators](../elements/glossary-ai-terms-educators.md): shared vocabulary for naming AI functions in the agreement.
- [Learning Management Systems](../elements/learning-management-systems.md): where the agreement can be posted and declarations collected.
- [GADRRS: an openly licensed data sharing agreement template](../elements/gadrrs-data-sharing-agreement-template.md): a different domain (data exchange), but an example of a reusable agreement template structure.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Kenzhebayeva Z 2026
- Kenzhebayeva Z 2026 (2)
- Zachary R. Noel, Heewoo Lee, Christina H. Sherrill, Ian B. Hollis and Jacqueline E. McLaughlin. (2025). AI-ding peer feedback: a randomized study of self-generated vs. ai-assisted peer feedback. BMC Medical Education. https://doi.org/10.1186/s12909-025-08225-0
- Qusay H. Mahmoud. (2026). Judgment-Centred Software Engineering Education: A Post-Hype Review and Framework for AI-Augmented Learning. Preprint, September 2026. https://arxiv.org/abs/2609.29473 [doi:10.48550/arxiv.2609.29473](https://doi.org/10.48550/arxiv.2609.29473)
- Qusay H. Mahmoud. (2026). Judgment-Centred Software Engineering Education: A Post-Hype Review and Framework for AI-Augmented Learning. Preprint, September 2026. https://arxiv.org/abs/2609.29473
- Chengbo Zheng, Kangyu Yuan, Bingcan Guo, Reza Hadi Mogavi, Zhenhui Peng, Shuai Ma, and Xiaojuan Ma. (2024). Charting the Future of AI in Project-Based Learning: A Co-Design Exploration with Students. [doi:10.1145/3613904.3642807](https://doi.org/10.1145/3613904.3642807)
- Zara Contractor and Germán Reyes. (2026). Experimental Evidence on the Learning Impact of Generative AI. https://arxiv.org/abs/2607.08849 [doi:10.48550/arxiv.2607.08849](https://doi.org/10.48550/arxiv.2607.08849)
- Zara Contractor and Germán Reyes. (2026). Experimental Evidence on the Learning Impact of Generative AI. https://arxiv.org/abs/2607.08849
- Zachery Quince and Emily Faulconer. (2026). Student GenAI use under changing institutional policies: a mixed-methods case study in undergraduate physics. International Journal of STEM Education. https://doi.org/10.1186/s40594-026-00651-w
- Azimi, S. (2026). AI Literacy over Tool Design: A Mixed-Methods Study of Scaffolded versus Unrestricted Generative AI in Programming Education. Delft University of Technology. https://arxiv.org/abs/2609.16784 [doi:10.48550/arxiv.2609.16784](https://doi.org/10.48550/arxiv.2609.16784)
- Sajja, R., Sermet, Y., Fodale, B., & Demir, I. (2026). Evaluating AI-Powered Learning Assistants in Engineering Higher Education: Student Engagement, Ethical Challenges, and Policy Implications. Originally published 2025. [doi:10.1038/s41598-026-39237-5](https://doi.org/10.1038/s41598-026-39237-5)
- Yusuf Pisan. (2026). Teaching Intro AI When the Tools Can Do the Homework: A Course Redesign and a Student Bill of Rights. https://arxiv.org/abs/2608.05175 [doi:10.48550/arxiv.2608.05175](https://doi.org/10.48550/arxiv.2608.05175)
