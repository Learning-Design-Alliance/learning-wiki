---
type: pattern
id: linked-multiple-representations
title: "Linked Multiple Representations"
description: "Teach a concept by running a concrete world view of the phenomenon alongside synchronized scientific representations (graphs, vectors, equations) and having learners predict and translate across them, using mismatches to test and revise their understanding."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Linked Multiple Representations

> **Pattern** · [All patterns](index.md)
> **Evidence** · 32 claims (20 for, 8 mixed, 4 against) · 24 studies (8 design, 5 causal, 4 qualitative, 3 review, 2 theoretical, 1 quant-synthesis, 1 associational), `q1`–`q4` · 6 of 24 report an effect size · 31 claims rest on one study

## Description and scope

A reusable policy for a lesson that teaches a concept by running a concrete, animated view of the phenomenon beside synchronized scientific representations of the same event. The sequence is **world view → linked representations → translate and predict → test with variables → revise the model**. Learners watch and manipulate the event, see it re-described as a graph, vector field or equation, predict how a change in one view will appear in the others before it is run, and use mismatches between views to test and repair their ideas. The design is a general one for concept teaching. Designs in the wiki that use it include the overlay of a physical world view with a scientific resonance graph across damping runs, and a three-representation scheme for visualizing magnetic fields in a Lorentz force experiment.

**No claim in this wiki tests Linked Multiple Representations as a whole, the five-phase order, or the predict-before-run step on synchronized representations.** The claims below bear on parts of it: multiple representations, translation between them, prompting, prediction and simulation feedback. The sequence and the doses are an **untested design proposal**. Use it to observe how learners coordinate views, not to certify understanding because the views looked consistent on screen.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | How learners read the scientific representations (graph axes, vector arrows, equation terms) before the lesson, what they predict for the phenomenon before seeing it, and what prior instruction they have had. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`), devices, whether a simulation with live linked graphs exists or must be built, time available, and whether learners work alone or in pairs. |
| Learner-valued goal | Ask what learners want from the activity and why, for example understanding why a graph has its shape or passing an exam. Record where this differs from the designer's objective. |
| Designer objective | A `concept` to be understood in several forms, translation among representations as a `skill`, or a `procedure` such as reading values off a graph. These need different instruments. |
| Outcome | The observation that will show it: predictions made before a run, a new case answered alone in a different representation than the one taught, an explanation that links two views, and the horizon (`immediate` or `delayed`). |

A request to "add graphs to the simulation" does not specify these inputs. Ask for them before choosing which representations to link, how many, or what learners predict.

## Sequence and conditional policy

The doses below are untested proposals. A reasonable starting point is one lesson of roughly 30 to 50 minutes on one phenomenon and one or two scientific representations, with phases 3 to 5 repeated for several changes.

1. **World view (anchor), [Simulation](../elements/simulation.md).** Let learners observe and manipulate a concrete animated view of the phenomenon before any scientific representation is introduced. Ask for a first verbal or written account. Where a real demonstration is possible, using it alongside or instead is an untested proposal; students' reflections in one qualitative study [recommended concrete experiments or movement situations](../claims/instructor-concrete-experiments-recommendation.md) [+W] when teaching graphical representation. Keep the scientific video or formal graph for step 2: in one qualitative study, [an early scientific video appeared to dictate and limit students' representations](../claims/early-scientific-video-constrained-representations.md) [-W], which they applied without adjusting for context.
2. **Linked representations (re-describe), no element in the wiki yet.** Show the same event as a graph, vector field or equation, synchronized or overlaid so that a change in the world view moves the other view in real time. Name what each mark stands for (axis, arrow, term) and point to one correspondence yourself. Start with one scientific representation and add a second only when the first is readable. An element page for linked or overlaid representations does not exist here; record locally how the views were linked.
3. **Translate and predict (translate), [Prediction](../elements/prediction.md).** Before each run, ask learners to commit, individually and in writing or sketch, to how a change shown in one view will appear in the others. Use separately numbered questions that ask them to compare views; this is what the evidence below supports. Hold the answer until after the commitment.
4. **Test concepts (verify), [Experimentation](../elements/experimentation.md).** Let learners vary one variable at a time, run it and check the coordinated views against their predictions and hypotheses. Ask them to state what they changed, what they expected and what each view showed.
5. **Revise model (consolidate), [Model Revision](../elements/model-revision.md).** For each mismatch, ask learners to say which of their ideas it contradicts, to revise their explanation so that it accounts for all views, and to apply the revised explanation to a new case answered alone, preferably in a representation not used in the explanation.

**Early to late support.** In the first lesson, give worked correspondences, one scientific representation, a fixed set of changes and explicit comparison questions. In later lessons, add a second representation, give fewer comparison prompts, let learners choose which variable to change, and ask them to produce a representation themselves before it is shown. Fade prompts only if learners are making connections without them; this fading is an untested proposal.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Predictions are given for one view only, or the other views are left blank | Ask learners to say what each mark in the unused view stands for | Teach the reading conventions for that view and drop to fewer views. [Translation difficulty was self-reported to depend on concept understanding](../claims/translation-difficulty-depends-on-concept-understanding.md) [~W] in one study, so a gap may be conceptual rather than notational. |
| Learners watch the animation but do not compare it with the graph | Ask "What in the graph changed when this changed in the animation?" | Add numbered comparison questions and require a written answer. Untested proposal for this lesson shape. |
| Learners predict well in a familiar view and poorly where two views must be coordinated | Give two questions on the same event, one answerable from one view and one needing both | Slow down, add worked coordination, and keep this question type in the post-check. [Coordination questions were answered less accurately than single-view ones](../claims/coordination-of-two-representations-correctless.md) [-M] in one interview study. |
| A mismatch is seen but explained away | Ask learners to state what the mismatch would mean if their idea were right | Ask for the revised explanation in writing and a new prediction that tests it. Whether this changes the conceptual model is not tested here. |
| Learners reproduce conventions from a given graph in a new context without adjusting | Present a case where the standard picture has to change | Delay the formal representation and ask for a learner-made sketch first; see the [video caution above](../claims/early-scientific-video-constrained-representations.md) [-W]. |
| Learners copy values from the worksheet without thinking about the views | Ask them to justify a value with reference to a view | Replace value-copying with prediction and comparison tasks. Two students in one lesson said [the worksheet generated little thinking and the data exchange was troublesome](../claims/students-criticize-inquiry-worksheets-low-thinking.md) [-W]. |

## Choosing configurations from evidence

- For using several representations at all, [a field study of vector-field recitations](../claims/multiple-representations-improve-learning.md) [~M] compared an intervention group, given sketching activities and interactive simulations alongside the formula representation, with a control group doing calculation-based tasks (N = 81). The same claim includes a review of the "representation dilemma": students often must learn from visuals they do not yet know how to read, so more representations are not automatically better. A narrative review of physics education research [reports](../claims/multiple-representations-improve-conceptual-understanding.md) [+M] great improvement in students' conceptual understanding in studies of technologies that offer simultaneous representations. An article describing a visualization technique [states as a research consensus](../claims/multiple-representations-reduce-format-dependence.md) [+W] that students taught with more representations are less affected by the format of problem statements; it says so in passing, without effect sizes or individual studies. Together these support linking views only after each view is readable.
- For why several views may help, a [theoretical conjecture](../claims/multiple-representations-facilitate-idea-generation-and-coherence.md) [+M] holds that tasks cuing multiple representations make it more likely that students generate and connect ideas and seek coherence between them. A related [theoretical argument](../claims/task-features-increase-likelihood-sensemaking-physics.md) [+M] adds that tasks should cue real-world contexts, mechanistic explanation and physical interpretation of mathematics. Both are theoretical, not tests of learner outcomes.
- For translation and prompting, a small think-aloud study of six students found that students [make connections between representations only when explicitly prompted](../claims/connections-only-when-prompted.md) [+M]. In a design study, [separately numbered comparison questions](../claims/explicit-comparison-questions-link-representations.md) [+M] drew detailed responses that pointed to specific displayed graphs after a revision; earlier homework showed that some students gave no comment or only a superficial one on the comparison. Microgenetic case studies of learners [translating across complementary inscriptions](../claims/microgenetic-complementary-inscriptions-refined-explanations.md) [+W] report progressively refined explanations; the article only summarizes them, without numbers of students or data.
- For prediction before observation, a 21-student study of rotating frames used predict, observe and explain steps with videos from different perspectives. A [distractor analysis](../claims/distractor-analysis-hidden-conceptual-learning.md) [+M] reported a medium effect for error reduction from Predict to Observe (d = 0.64) and a very large effect from Observe to Explain after instruction (d = 1.18). That study used videos, so it bears on the predict-observe-explain rhythm, and no claim here tests it with synchronized graphs. Teachers' reflections on video modelling [describe students predicting and comparing real data with a model](../claims/teachers-report-improved-understanding-video-modeling.md) [+M] and judge it suitable for active and deep learning; these are teacher reports from a design setting, not measured comparisons.
- For real-time correspondence, the authors of a Modellus course component [attribute success](../claims/modellus-real-time-correspondence-resolved-difficulties.md) [+W] in resolving cognitive conflicts to the visible correspondence between animations and the model's mathematics. The authors also [report students recognised](../claims/modellus-multiple-representations-interpretation.md) [+W] that seeing trajectories, coordinate graphs and animations together helped them tell the representations apart. Neither is a measured comparison. A comparison of popular resonance simulations [found only approximate or static curves](../claims/existing-resonance-simulations-approximate-static-curves.md) [+W], leaving students to make implicit links between the world view and the graph; this is a design argument for live linking.
- For revision, a student interviewed on a mechanics problem [checked algebraic results against physical expectations](../claims/student-checks-math-against-physical-intuition.md) [~W] but then added a wrong minus sign to Newton's second law to make the two agree. This is the authors' interpretation of one transcript. It suggests that checking one representation against another does not by itself lead to a correct revision.
- For limits on what to expect, in a [pre/post study of making multiple representations](../claims/multiple-representation-mixed-gains-by-topic.md) [~M] scores rose with a medium gain for waves and optics (d = 0.97) and a low gain for electromagnetism (d = 0.80). In an [eight-week study of seven students](../claims/narrative-graphic-actions-not-achieved.md) [-M] translating narratives to graphs, conceptual actions 4 to 7 were not achieved and only two students moderately achieved the central action. In verbal protocols from one interview study, [references concentrated on the model and graph](../claims/verbal-protocol-representation-reference-frequencies.md) [~M] (44.4% and 39.4%) with few to the equation (16.1%), and individual differences in using multiple representations were described as dramatic. Expect uneven use of the views.

Do not read these as effect sizes for this pattern, do not compare their markers with each other, and do not predict delayed retention from them. Where a population or setting differs from yours, none of these claims shows the result carries over.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **how well learners can already read the scientific representations**, **whether a simulation with live linked views exists** (or can be built), and **what the learner must be able to do afterward** (explain, translate, or carry out a procedure).

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice` learners who cannot yet read the graph or vector conventions | Teach the reading of one representation first, link only that one, and defer the second | [More representations are not automatically better](../claims/multiple-representations-improve-learning.md) [~M] |
| `novice` learners with a `concept` that has a vivid physical form | Begin with real or simulated movement and the learners' own account, and bring in the formal view after | [Students recommend concrete experiments](../claims/instructor-concrete-experiments-recommendation.md) [+W] |
| `online-self-paced`, with no one to prompt connections | Build the comparison questions and required written predictions into the activity itself | [Students connect representations when prompted](../claims/connections-only-when-prompted.md) [+M]; [numbered comparison questions](../claims/explicit-comparison-questions-link-representations.md) [+M] |
| `advanced` learners who rely on one view (for example the graph) | Require the equation or the unused view in predictions and in the final explanation | [Reference to views was uneven in one study](../claims/verbal-protocol-representation-reference-frequencies.md) [~M] |
| The goal is a `skill` of translating narrative or motion to graphs, within a short time | Treat one lesson as a start, plan repeated sessions, and check each step of the translation separately | [Later translation actions were not achieved in the study](../claims/narrative-graphic-actions-not-achieved.md) [-M] |
| The only available simulation shows a static or approximate curve | Choose or build one whose graph updates with the animation, or add learner prediction of the curve before the run | [Static curves leave links implicit](../claims/existing-resonance-simulations-approximate-static-curves.md) [+W] |
| The brief wants a scientific video or standard diagram shown at the start | Let learners produce their own representation first and show the standard one afterwards | [Early scientific video limited representations](../claims/early-scientific-video-constrained-representations.md) [-W] |
| The goal is problem solving that does not depend on the format of the statement | Vary the representation in which new problems are posed in the closing check | [Learners with more representations said to be less format-dependent](../claims/multiple-representations-reduce-format-dependence.md) [+W], a consensus stated in passing |
| The class works in pairs or small groups on `classroom` devices | Have each partner commit to a prediction before comparing, then reconcile mismatches together | untested proposal |
| `online-instructor-led` with breakout rooms | Share the simulation screen, collect predictions in a poll or shared document, then run the change for the whole group | untested proposal |
| The aim is a `procedure` such as computing from a formula, or a high-stakes recall test | Use direct practice instead; the pattern targets conceptual coordination | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Does adding a second representation of the same idea help, and when?* [Adding a second kind of representation can improve learning, but the benefit depends on conditions such as whether learners can read the representations](../claims/multiple-representations-improve-learning.md) [~M]
- *Do learners need help connecting several representations before the extra ones pay off?* [Learning with more than two representations raised performance over two representations when instructional support was given, but not without it](../claims/mer-benefits-depend-on-instructional-support.md) [~M]
- *Does linking a graph live to a real or simulated motion improve learners' understanding of motion graphs?* [Embodied learning environments using students' own motion immediately linked to its graphical representation are most effective in terms of learning outcomes for graphing motion](../claims/immediate-own-motion-most-effective-graphing-motion.md) [+W]
- *Does teaching with software that links figure, graph and formula live raise maths and physics understanding over the usual teaching?* [Students in intact classes taught with GeoGebra-supported instruction scored higher in geometry achievement than conventionally taught classes, with a small difference](../claims/geogebra-instruction-higher-geometry-achievement.md) [+M]
- *Do students find it hard to translate between, or work across, two representations of the same thing?* [Students answered questions requiring coordination of two or more representations less accurately than questions answerable from a single representation](../claims/coordination-of-two-representations-correctless.md) [-W]

## Elements and limits

Phase elements: [Simulation](../elements/simulation.md), [Prediction](../elements/prediction.md), [Experimentation](../elements/experimentation.md) and [Model Revision](../elements/model-revision.md); the re-description phase has no element page. Related elements that may support it: [Mental Models](../elements/mental-models.md), [Misconception Probes](../elements/misconception-probes.md), [Conceptual Scaffolding](../elements/conceptual-scaffolding.md), [Creating Visual Representations](../elements/creating-visual-representations.md) and [Integration](../elements/integration.md). Principles drawn on: [Multimodal Instruction](../principles/multimodal-instruction.md), [Dual Coding](../principles/dual-coding.md), [Concreteness Fading](../principles/concreteness-fading.md) and [Use computer tools that let students explore hypotheses and solutions faster](../principles/exploration-tools-fast-hypothesis-testing.md).

The pattern is scoped to a lesson on one phenomenon whose behaviour can be shown in more than one scientific form. It is not suited to material with no concrete or simulable world view, to procedural fluency, or to recall. Several claims above are design-setting reports, teacher or student perceptions, or theoretical conjectures. No claim in this wiki tests the effect of the whole sequence, of the order of phases, of any dose or of fading the prompts on learning.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **World view** (anchor): [Simulation](../elements/simulation.md). Students observe and manipulate a concrete animated world view of the target phenomenon.
2. **Linked representations** (re-describe): an element the wiki does not have yet (linked-representations). The same event is re-described in one or more scientific representations (graph, vector field, equation) synchronized or overlaid with the world view.
3. **Translate and predict** (translate): [Prediction](../elements/prediction.md). Students predict how a change shown in one representation will appear in the others before it is run.
4. **Test concepts** (verify): [Experimentation](../elements/experimentation.md). Students manipulate variables and check the coordinated representations to test their concepts and hypotheses.
5. **Revise model** (consolidate): [Model Revision](../elements/model-revision.md). Students reconcile mismatches between representations and update their conceptual model.

## Further evidence, not yet read against this model

Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [Students adapted representation choices to task: the model was viewed more for the three-dimensional dihedral animation, the graph more for the two-dimensional bending and stretching animations](../claims/representation-choice-varies-with-animation-content.md) [~M]
- [Review analysis uncovered eight mediating factors for students' understanding of graphing motion, mentioned in 127 instances across the 62 learning environments](../claims/eight-mediating-factors-embodied-graphing-motion.md) [+M]
- [Students shifted from canonical representations toward invented, visually communicative models of acceleration, using co-variation of turtle variables such as pen-width with step-size](../claims/invented-communicative-models-covariation.md) [~M]
- [Students showed growth in representational competence and conceptual understanding of particle motion across an online sequence of representational challenges](../claims/online-rca-growth-particle-motion.md) [+W]
- [Students rated the simulation's design features (colour scheme, bar graphs, height and speed indications) as helping them understand energy concepts](../claims/simulation-design-features-aid-energy-understanding.md) [+M]
- [After a guided-inquiry lesson with the collision-carts simulation, students' self-reported knowledge of the physics increased and most rated the lesson enjoyable and valuable](../claims/collision-carts-simulation-lesson-positive-student-feedback.md) [+M]
- [In the animation-supported group, pretest-to-posttest gains were largest for internal connections (d = 1.89), including connections among concepts (d = 1.70) and among representations (d = 1.45)](../claims/animation-largest-gains-concepts-representations.md) [+W] — attached 2026-12-23 from Kuzu O et al. (2026), which proposed "Use animation-supported instruction to strengthen mathematical connection skills when teaching abstract mathematical concepts"; tests this page's relationship.

## Related Patterns
- [Develop Understanding](../patterns/develop-understanding.md) is a broader concept-building pattern; this one commits to a specific coordination of a world view with synchronized scientific representations and prediction across them.
- [Multimedia Learning](../patterns/multimedia-learning.md) concerns how words and pictures are presented together; this pattern makes translation and revision across representations the learning activity.
- [Peer Instruction](../patterns/peer-instruction.md) uses a committed vote and peer discussion on a question; here the commitment is a cross-representation prediction, and the feedback comes from the linked views.
- [Learning-for-Use (LfU) Model](../patterns/learning-for-use-lfu-model.md) sequences motivation, knowledge construction and refinement over a larger unit; this pattern is a single-lesson loop within that kind of structure.

## Examples
- [Calculate first, then cross-check with a physical model: students verify computed longitudes against the Longitude Clock](../designs/calculate-then-cross-check-longitude-clock.md)
- [Seven-Lesson Kindergarten Equal Sign Sequence](../designs/kindergarten-balance-scale-equal-sign-lesson-sequence.md)
- [Research-based lock-in amplifier tutorial with an integrated LIA simulation, iteratively refined 18 times](../designs/lia-onramp-tutorial-with-simulation.md)
- [Progressive video modeling workflow: parabola fit of video data converted into nested-if computational model lines](../designs/progressive-video-modeling-nested-if-workflow.md)
- [Sound Tutorial: a one-hour group-learning activity using candle-flame video, graphed data, and two-candle phase-difference reasoning](../designs/sound-waves-tutorial-candle-flame.md)
- [Three-part homework problems that elicit conceptual reasoning, calculation, and reconciliation of disagreements](../designs/three-part-reconciliation-problem-structure.md)
- [Three pedagogical design considerations for physics simulations: consistent world view, multiple representations, and game for concept testing](../designs/three-pedagogical-simulation-design-considerations.md)
- [Transparency-first design pattern: exploratory device-familiarization exercise with visualization before data collection](../designs/transparency-first-device-familiarization.md)
- [Dynamic geometry software toolkit for research learning in geometry, including access for students with limited abilities](../designs/dynamic-geometry-software-research-learning-toolkit.md)

## Key Sources
- Mike Stieff, Mary Hegarty, Ghislain Deslongchamps. (2011). Identifying Representational Competence with Multi-Representational Displays. Cognition and Instruction. https://doi.org/10.1080/07370008.2010.507318
- Amogh Sirnoorkar and James T. Laverty. (2023). Theoretical exploration of task features that facilitate student sensemaking in physics. [doi:10.48550/arXiv.2302.11478](https://doi.org/10.48550/arXiv.2302.11478)
- Antje Kohnle, Charles Baily, Christopher Hooley and Bruce Torrance. (2013). Optimization of Simulations and Activities for a New Introductory Quantum Mechanics Curriculum. [doi:10.1088/0143-0807/35/1/015001](https://doi.org/10.1088/0143-0807/35/1/015001)
- Darren Wong, Sng Peng Poo, Ng Eng Hock and Wee Loo Kang. (2010). Learning with multiple representations: an example of a revision lesson in mechanics. Submitted to IOP Publishing for peer review. [doi:10.1088/0031-9120/46/2/005](https://doi.org/10.1088/0031-9120/46/2/005)
- Hahn, L., & Klein, P. (2025). The impact of multiple representations on students' understanding of vector field concepts: Implementation of simulations and sketching activities into lecture-based recitations in undergraduate physics. *Frontiers in Psychology, 16*, 1544764. [doi:10.3389/fpsyg.2025.1544764](https://doi.org/10.3389/fpsyg.2025.1544764)
- John Belcher and Carolann Koleci. (2007). Using Animated Textures to Visualize Electromagnetic Fields and Energy Flow. [doi:10.48550/arXiv.0802.4034](https://doi.org/10.48550/arXiv.0802.4034)
- Loo Kang WEE, Charles CHEW, Giam Hwee GOH, Samuel TAN, Tat Leong LEE. (2012). Using Tracker as a Pedagogical Tool for Understanding Projectile Motion. [doi:10.48550/arXiv.1206.6489](https://doi.org/10.48550/arXiv.1206.6489)
- Rau, M. A. (2017). Conditions for the Effectiveness of Multiple Visual Representations in Enhancing STEM Learning. *Educational Psychology Review, 29*(4), 717-761. [doi:10.1007/s10648-016-9365-3](https://doi.org/10.1007/s10648-016-9365-3)
- Rau, M. A., Aleven, V., Rummel, N., & Pardos, Z. (2014). How Should Intelligent Tutoring Systems Sequence Multiple Graphical Representations of Fractions? A Multi-Methods Study. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-013-0011-7
- S. Küchemann, P. Klein, H. Fouckhardt, S. Gröber, and J. Kuhn. (2020). Improving students' understanding of rotating frames of reference using videos from different perspectives. arXiv preprint. Originally published 2019. [doi:10.1103/physrevphyseducres.16.010112](https://doi.org/10.1103/physrevphyseducres.16.010112)
- Sengupta, P., & Clark, D. (2016). Playing Modeling Games in the Science Classroom: The Case for Disciplinary Integration. Educational Technology, 56(3), 16–22. [doi:10.48550/arXiv.1607.05094](https://doi.org/10.48550/arXiv.1607.05094)
- Sinaga, P., Suhandi, A., & Liliasari. (2015). The Effectiveness of Scaffolding Design in Training Writing Skills Physics Teaching Materials. International Journal of Instruction, 8(1). https://eric.ed.gov/?id=EJ1085295. [doi:10.12973/iji.2015.812a](https://doi.org/10.12973/iji.2015.812a)
- Zosia A. C. Krusberg. (2007). Emerging technologies in physics education. [doi:10.1007/s10956-007-9068-0](https://doi.org/10.1007/s10956-007-9068-0)
- Cirkony, C., Tytler, R., & Hubber, P. (2022). Designing and delivering representation-focused science lessons in a digital learning environment. Education Tech Research Dev. https://doi.org/10.1007/s11423-022-10094-z
- Kate Hayes and Michael C. Wittmann. (2009). The role of sign in students' modeling of scalar equations. The Physics Teacher (accepted for publication, Fall 2009). [doi:10.1119/1.3361994](https://doi.org/10.1119/1.3361994)
