---
type: pattern
id: use-modify-create-progression
title: "Use-Modify-Create Progression"
description: "Sequence learning so learners first use a complete working artifact such as a program or simulation, then modify it to change its behavior, and finally create their own artifact from scratch."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: unit
---

# Use-Modify-Create Progression

> **Pattern** · [All patterns](index.md)
> **Evidence** · 21 claims (11 for, 9 mixed, 1 against) · 19 studies (9 design, 4 causal, 3 qualitative, 2 review, 1 theoretical), `q1`–`q2` · 1 of 19 report an effect size · 21 claims rest on one study

## Description and scope

A reusable sequence for a unit in which learners work with a computational artifact (a program, a simulation or a model) in three stages: **use a complete working artifact → modify it to change its behavior → create their own artifact for a new problem**. It is a form of [simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md) in which the unit of increase is learner authorship rather than model complexity. The reasoning follows the [Sequencing](../principles/sequencing.md) and [Procedural Learning](../principles/procedural-learning.md) principles. It differs from [Worked Examples](worked-examples.md) in that learners run and change the example, and it ends with a product built for a new problem.

The wiki's designs that use it include a seven-day module on breadth-first search (BFS). That module sequences simulation activities, unplugged practice and science applications, with phased scaffolding. Another design pairs minimal working programs with pre-class code-reading homework in introductory computational modeling.

**No claim in this wiki tests Use-Modify-Create as a whole, or the order use → modify → create against other orders.** No claim in this wiki tests the modify phase as a distinct step. The evidence below bears on parts: running a simulation, adapting existing material, building from a partially constructed start, and what a create stage shows. The dose and support-fading policy are an **untested design proposal**. Use it to gather observations of what learners do at each stage, not to certify that a progression worked because the final artifact exists.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners can already do with this kind of artifact: run it, read its code or parameters, change it, build one. A short task done alone before Use is the cheapest observation. Prior programming or modeling experience, and the domain knowledge the artifact assumes. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`), tools and artifact type, sessions available, whether learners work alone or in pairs, and what help is available during Modify and Create. |
| Learner-valued goal | Ask what learners want from the unit: to understand the phenomenon, to learn to program, to make something of their own. Record disagreement with the designer's objective. |
| Designer objective | A `concept` the artifact models, a `procedure` or `skill` of building and changing artifacts, or both. These need different instruments and different Create tasks. |
| Outcome | The observation that will show it: a new problem solved alone, a rubric on the created artifact, a trace or explanation written without tool support, and the horizon (`immediate` or `delayed`). |

A request to "have students build their own simulation" does not specify these inputs. Ask for them before fixing session counts, the size of the changes in Modify, or how far the Create problem may stray from the Use artifact. Check that the Create problem is new in structure, not a relabelled copy of the artifact used in step 1.

## Sequence and conditional policy

1. **Use (orient), [Simulation](../elements/simulation.md).** Give learners a complete working artifact. They run it, vary inputs, predict results before running and, for a program, read the code. Add questions that tie behavior to the idea modeled, not only to how to operate it. This stage has the most support: directed tasks, questions and a demonstration where useful. Proposed dose, an untested proposal: one session, or roughly the first fifth of the unit, and longer if learners cannot yet say what the artifact does.
2. **Modify (adapt), no element in the wiki yet.** Learners change the artifact to pursue a changed goal. Order the changes from small to large: first a parameter or setting, then a change to behavior, then a structural change such as deleting, replacing or adding a part. Give each change a stated goal ("make it do X"), not a free-form request. Support is partial: hints, step-through or debugging aids, a partially constructed version, and peer or instructor help on request. Proposed dose, an untested proposal: the middle of the unit, with at least one change of each size. Cut or lengthen the stage according to whether learners can state what a change will do before making it.
3. **Create (produce), [Product](../elements/product.md).** Learners design and build their own artifact for a new problem, with the least support: the problem, a rubric and a way to ask for help, but not the steps. Keep one deliverable individual so each learner's own work is observable. Ask for a short account of the design choices and for a trace or explanation without the tool where understanding is the aim. Proposed dose, an untested proposal: the last third of the unit, with time for at least one build-test-revise round.

Across the unit, support falls from directed tasks (Use) through goal-driven changes with hints (Modify) to a stated problem and a rubric (Create). Where the unit has several tasks, the proposal is to reduce support task by task rather than all at once.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Learners run the artifact but cannot say what it does or why | Ask for a prediction before a run and an explanation after it; ask what each main part is for | Add structured questions and predict-then-run to Use before moving on. Whether longer Use improves later Modify or Create is an untested proposal. |
| Modify tasks produce only parameter changes | Ask learners to make a change that needs new or removed code, and check which parts they changed | Set modification goals that require structural change. In one game-construction tool, most learners went beyond setting options ([adaptation beyond settings](../claims/pattern-adaptation-skill-percentages.md) [+M]); this shows it can happen, not what drives it. |
| Modifications break the artifact and learners stall | Ask a learner to trace what the changed part does, step by step | Offer step-through or delay aids and a prompt to debug a small change. [Speed and delay controls with step-through](../claims/vimap-acceleration-spirals-continuous-change.md) [+M] were used by a learner in one study to debug his program; whether this holds more widely is untested. |
| Learners talk about code mechanics, not the domain | Ask what the artifact says about the phenomenon, not how to operate it | Make the inquiry and modeling questions explicit in Use and Modify. See [explicit inquiry and modeling](../claims/explicit-inquiry-modeling-shifts-focus-to-science.md) [~M]. |
| Created artifacts copy the original with changed labels | Compare the product with the Use artifact; ask what is different in how it works | Change the Create problem so it needs a different structure. This is an untested proposal. |
| Learners finish with visual tool support but their written trace is incomplete | Give a paper task without the tool and compare the written steps with the correct procedure | Add a trace task before or during Create and treat a correct answer as weaker evidence than a correct trace. See [incomplete traces on an unplugged worksheet](../claims/worksheet-correct-path-incomplete-traces.md) [~M]. |
| Learners can build only with heavy help | Note which supports they use; ask which step they could not take alone | Return to Modify with a partially constructed start for the same kind of problem. Whether this beats pressing on is untested. |

## Choosing configurations from evidence

- For the Use and Modify stages, [explicit inquiry and modeling](../claims/explicit-inquiry-modeling-shifts-focus-to-science.md) [~M] reports a directed content analysis of recorded lessons with pre-service teachers. They still focused on technology knowledge while coding, but the use and modify stages showed more content knowledge for all groups. This is a teacher-education setting; the claim does not show it for other learners.
- For the Create stage, [the create stage as the only evidence of TPACK](../claims/create-stage-only-evidence-of-tpack.md) [+M] reports that in a qualitative analysis the create stage was the only stage where evidence of pre-service teachers' TPACK was found, and the authors link this to learning by design. It supports keeping Create as an observation point. It was not shown for learners other than pre-service teachers, nor for outcomes other than TPACK.
- For building from a partial start, [computational homework and a new situation](../claims/computational-homework-novel-situation-modeling.md) [+M] records that, after a suite of computational homework problems, many introductory mechanics students could model a new physical situation. A final proctored lab gave them a partially constructed program. The thesis characterizes the result itself, and the claim does not separate the homework's parts. For authoring by non-experts, [non-programmers authoring tutors](../claims/web-xpst-nonprogrammers-author-successfully.md) [+M] records ten non-programmer graduate students in a course assignment who, given a worked example and brief videos, authored three tutors each, mostly scoring 4 or 5 on a 5-point rubric. Average authoring time fell from 5.1 h to 2.5 h to 1.7 h. Likewise, [novice designers with a method and support](../claims/novices-produce-acceptable-designs-with-tpd-support.md) [+M] reports that novices working seriously with a method and its support made a reasonably good draft training program.
- For learner response to adapted simulations, [an elementary class's reaction to a remixed energy simulation](../claims/elementary-positive-learning-experience-energy-simulation.md) [+M] reports a perception survey that 27 of 35 students completed, with mean enjoyment 4.15 (SD 1.06) and ease of use 3.89 (SD 1.19). This is perception, not learning. [A practitioner account of student inquiry with teacher-built simulations, including students creating and remixing their own](../claims/ejs-simulations-support-inquiry-learning.md) [+W] gives no data.
- For the unit as a whole, [pre-post gains in the BFS curriculum](../claims/bfs-curriculum-significant-pre-post-gains.md) [+M] records matched pre and post scores from 41 middle school students on a five-item assessment (0.683 to 0.790, within-subject effect size 0.453). The claim concerns the whole module and does not separate the progression from its other parts. [Open-ended VBA learning](../claims/post-learning-creation-gains-vba-open-ended.md) [~M] is an uncontrolled pre-post study of 68 students' media products; 31.43% created new ideas without following examples afterwards, against 8.69% before. It does not show the progression caused this.
- For fading support, [a review of a staged course design](../claims/4cid-case-support-fading-to-independent-execution.md) [+M] describes support decreasing across five literature-review writing tasks, with the fifth task assessing. [The simulator-training progression](../claims/simulator-task-progression-low-to-high-fidelity.md) [+M] records an easier task leading to a more complex one in a forwarder simulator. Both are from other tasks and settings, and neither tested the sequence against another order.
- For limits, [staged model complexity](../claims/model-progression-complexity-boundary.md) [~M] is a review's report of two studies. In a four-variable disease-spread simulation, staged access had no overall positive effect against full access at once. In a harmonic-oscillation environment, staging enlarged intuitive but not conceptual knowledge. It concerns staged model complexity, not use-modify-create stages, but it is a reason not to stage a simple artifact further. [Procedural-only supports in one CSCL environment](../claims/website-inscriptions-procedural-only.md) [-M] reports that website inscriptions that supported only procedure, and a storyline, pulled interactions toward procedural problem solving. A runnable artifact may likewise pull learners toward operating it, so conceptual prompts need their own place in the design.

Do not combine effects across these claims, rank them by label, or treat gains in one setting as expected in another. A precise abstention names the missing comparison, as in a study of the order, a control group without the Modify stage, or a delayed retention measure.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the learners can already do with the artifact** (run, read, change, build), **whether the aim is a concept, a procedure or a skill**, and **how many sessions and how much help are available during Modify and Create**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice` with the artifact type, `procedure` goal | Make the Create start a partially constructed program (objects, constants and the main loop already defined) rather than a blank start | [Computational homework and a new situation](../claims/computational-homework-novel-situation-modeling.md) [+M] |
| `advanced` learners who already build such artifacts | Shorten Use, begin at Modify with structural changes, and spend the time on a Create problem with a new structure | untested proposal |
| The artifact is a small, simple model | Present the full artifact in Use; do not add staged versions of the model | [Staged model complexity](../claims/model-progression-complexity-boundary.md) [~M] |
| `concept` goal | Ask domain questions in Use and Modify (what does the model say, what happens if it changes), not only operating questions | [Explicit inquiry and modeling](../claims/explicit-inquiry-modeling-shifts-focus-to-science.md) [~M]; [procedural-only supports](../claims/website-inscriptions-procedural-only.md) [-M] |
| Pre-service teachers building materials | Keep a Create stage with a design deliverable and observe it; the claim does not cover in-service teachers | [Create stage](../claims/create-stage-only-evidence-of-tpack.md) [+M] |
| Learners are non-programmers new to authoring, in a course assignment | Give a worked example and brief videos for the build steps before the first product, and expect authoring time to fall over successive tasks; the study did not test a self-paced online setting | [Non-programmers authoring tutors](../claims/web-xpst-nonprogrammers-author-successfully.md) [+M] |
| Elementary or young learners in a `classroom` | Make Modify a customization of a teacher-prepared simulation, with a short build at the end | [Remixed energy simulation](../claims/elementary-positive-learning-experience-energy-simulation.md) [+M] |
| Only one or two sessions | Run Use and Modify, and make Create a small variation, not a new build | untested proposal |
| Stakes are high or the Create product is graded | Keep a task alone, without the tool, with a trace or explanation, and do not grade on a final working artifact alone | [Incomplete traces on an unplugged worksheet](../claims/worksheet-correct-path-incomplete-traces.md) [~M] |
| Pairs or small groups build together | Require each learner to give an individual explanation or trace of the group's artifact | untested proposal |

## Elements and limits

[Simulation](../elements/simulation.md) and [Product](../elements/product.md) are the anchored phases. Supporting elements: [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md), [Provide guidance](../elements/provide-guidance.md), [Progressive Disclosure](../elements/progressive-disclosure.md), [Demonstration](../elements/demonstration.md), [Structured Questioning](../elements/structured-questioning.md), [Procedural Information](../elements/procedural-information.md) and [Practice](../elements/practice.md). Principles drawn on: [Sequencing](../principles/sequencing.md), [Procedural Learning](../principles/procedural-learning.md), [Use computer tools that let students explore hypotheses and solutions faster](../principles/exploration-tools-fast-hypothesis-testing.md), [Design tools so productive usage is guaranteed by design](../principles/productive-usage-guaranteed-by-design.md) and [Technology should augment, not supplant, learning processes](../principles/technology-augments-not-supplants-processes.md).

This pattern is scoped to units where learners can work with a runnable artifact and where building an artifact is a legitimate goal. It does not fit knowledge that no artifact models, or where the builds would crowd out needed direct explanation. Most claims above are single studies with different artifacts, tools and learners, and several concern teachers or are perception data. The policy supports observation and design reasoning; the effect of the whole progression, of the modify stage, of any dose, and of the order against alternatives needs testing with learners.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Use** (orient): [Simulation](../elements/simulation.md). Learners run and explore a complete working simulation or program to understand what it does.
2. **Modify** (adapt): an element the wiki does not have yet (modify-existing-artifact). Learners alter code or parameters of the working artifact to pursue changed goals.
3. **Create** (produce): [Product](../elements/product.md). Learners design and build their own artifact for a new problem.

## Further evidence, not yet read against this model
Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [In one extreme case, two sixth-graders with a choice-rich, ungraded STEAM infrastructure extended a game-design challenge into a year-long self-directed project well beyond its designed scope](../claims/choice-rich-infrastructure-supports-productive-deviation-and-learning.md) [~M]
- [Two contextual differences — case format (serial cue vs. whole cases) and dual-channel information processing — are proposed explanations for why reflection phases are effective with text-based cases but not in simulation-based learning](../claims/case-format-and-channel-explanations-reflection-effectiveness.md) [~W]
- [Simulated three-stage learning process yields stable cumulative mastery gains across successive stages](../claims/three-stage-simulation-mastery-progression.md) [~W]
- [Developing curricular design knowledge enables small-scale responsive adaptations within a structured curriculum](../claims/curricular-knowledge-enables-responsive-instructional-moves.md) [~M]
- [Iterative generate-then-refine with multi-axis critiques raises the share of usable generated simulations from 3.5% after first generation to 69.3% after 10 improvement rounds](../claims/generate-then-refine-raises-usable-simulations-3-5-to-69-3.md) [~M]

## Related Patterns
- [Worked Examples](worked-examples.md): learners study a finished solution; here they also run, change and then build their own.
- [Learning by Producing (multimedia production as learning)](learning-by-producing-pattern.md): centres on producing a multimedia artifact; this pattern prepares for Create with Use and Modify stages.
- [Cognitive Apprenticeship](cognitive-apprenticeship.md): models expert work and fades coaching; this pattern fades support through the artifact tasks and does not specify modeling or coaching moves.
- [Learning-for-Use (LfU) Model](learning-for-use-lfu-model.md): sequences motivation, knowledge construction and refinement around use; this pattern is organized around handing over authorship of an artifact.

## Examples
- [Laplace applet: a relaxation-method exercise in which students implement the numerical solution of Laplace's equation](../designs/laplace-applet-exercise.md)
- [Staged development of GIS competence across secondary grades](../designs/staged-gis-competence-formation.md)
- [Three design tensions from expert feedback: authenticity versus cognitive load, integration versus visible progress, and team construction versus individual accountability](../designs/three-design-tensions-robotics-curriculum.md)
- [Five design principles: one artifact, dependency sequencing, progressive sim-hardware integration, scaffolded bounded choice, and paired collaboration with individual evidence](../designs/five-principles-robotics-course-framework.md)
- [ICE-T: a didactic framework integrating intermodal transfer, computational thinking, and explanatory thinking for ML education](../designs/ice-t-didactic-framework-ml.md)
- [Three-mode graduated workflow: known-material simulation, AI-guided discovery, and frontier material setup](../designs/nmc2025-three-mode-workflow.md)
- [Hands-on quantum course pattern: progressive spin systems combining analytical exercises with reproducible simulations](../designs/progressive-spin-systems-hands-on-pattern.md)
- [Three-tier exercise progression: probabilistic gates, equivalent-circuit simplification, and unknown-gate identification](../designs/quantum-simulator-exercise-progression.md)

## Key Sources
- Carbonaro, M., Szafron, D., Cutumisu, M., & Schaeffer, J. (2010). Computer-game construction: A gender-neutral attractor to Computing Science. *Computers & Education, 55*(3), 1098–1111. [doi:10.1016/j.compedu.2010.05.007](https://doi.org/10.1016/j.compedu.2010.05.007)
- Drugova, E.A., & Vaniev, A.I. (2023). Learning Design Using the Four-Component Instructional Design Model (4C/ID) in Higher Education: Review of Studies. RUDN Journal of Psychology and Pedagogics, 20(4), 747–771. https://doi.org/10.22363/2313-1683-2023-20-4-747-771
- Giulia Messina Dahlberg · Susanne Gustavsson. (2025). Keeping worlds apart to put them back together: VET teachers' instructional patterns in simulation-based training. Instructional Science. https://doi.org/10.1007/s11251-025-09714-x
- Griffin Pitts, Kimia Fazeli, Tirth Bhatt, Jennifer Albert, Marnie Hill, Tiffany Barnes, Shiyan Jiang, and Bita Akram. (2026). Democratizing Foundations of Problem-Solving with AI: A Breadth-First Search Curriculum for Middle School Students. Preprint, Accepted to AIED 2026. [doi:10.1007/978-3-032-29770-9_56](https://doi.org/10.1007/978-3-032-29770-9_56)
- Karlsen, N., & Aalbergsjø, S. (2026). Developing pre-service teachers' TPACK for programming simulations. Education Tech Research Dev. https://doi.org/10.1007/s11423-026-10674-3
- Krange, I., & Ludvigsen, S. (2008). What does it mean? Students' procedural and conceptual problem solving in a CSCL environment designed within the field of science education. Computer-Supported Collaborative Learning, 3, 25-51. https://doi.org/10.1007/s11412-007-9030-4
- Lye, S. Y., Wee, L. K., Kwek, Y. C., Abas, S., & Tay, L. Y. (2014). Design, customization and implementation of energy simulation with 5E model in elementary classroom. Educational Technology & Society, 17(3), 121-137. [doi:10.48550/arXiv.1408.7040](https://doi.org/10.48550/arXiv.1408.7040)
- Marcos Daniel Caballero. (2011). Evaluating and Extending a Novel Course Reform of Introductory Mechanics. Georgia Institute of Technology. [doi:10.48550/arXiv.1112.5593](https://doi.org/10.48550/arXiv.1112.5593)
- Pratim Sengupta, Amy Voss Farris, Mason Wright. (2012). From Agents to Continuous Change via Aesthetics: Learning Mechanics with Visual Agent-based Computational Modeling. Technology, Knowledge & Learning (accepted for publication). [doi:10.1007/s10758-012-9190-9](https://doi.org/10.1007/s10758-012-9190-9)
- Rohaeti, E.E., Bernard, M., & Primandhika, R.B. (2019). Developing interactive learning media for school level mathematics through open-ended approach aided by Visual Basic application for Excel. Journal on Mathematics Education, 10(1), 59-68. https://eric.ed.gov/?id=EJ1204890 [doi:10.22342/jme.10.1.5391.59-68](https://doi.org/10.22342/jme.10.1.5391.59-68)
- Stephen B. Gilbert, Stephen B. Blessing, Enruo Guo. (2015). Authoring Effective Embedded Tutors: An Overview of the Extensible Problem Specific Tutor (xPST) System. Int J Artif Intell Educ 25:428–454. https://doi.org/10.1007/s40593-015-0045-0
- Ton de Jong, Wouter R. van Joolingen. (1998). Scientific Discovery Learning with Computer Simulations of Conceptual Domains. Review of Educational Research. https://telearn.hal.science/hal-00190680v1
- Verstegen, D.M.L., Barnard, Y.F. & Pilot, A. (2006). Which events can cause iteration in instructional design? An empirical study of the design process. Instructional Science 34, 481–517. https://doi.org/10.1007/s11251-005-3346-0
- Loo Kang WEE. (2012). Physics Educators as Designers of Simulation using Easy Java Simulation (Ejs) Part 2. American Association of Physics Teachers 2012 Winter Meeting, Ontario, California. [doi:10.48550/arXiv.1211.1118](https://doi.org/10.48550/arXiv.1211.1118)
