---
type: pattern
id: simulate-then-authenticate
title: "Simulate-Then-Authenticate"
description: "Sequence instruction so students first study the theory behind an experiment, then practice it in a virtual-lab simulation, and finally run the real experiment (often via remote lab access) to verify that their simulated results hold in reality."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: course
---

# Simulate-Then-Authenticate

> **Pattern** · [All patterns](index.md)
> **Evidence** · 35 claims (19 for, 16 mixed) · 28 studies (15 causal, 6 design, 4 review, 2 qualitative, 1 quant-synthesis), `q1`–`q3` · 6 of 28 report an effect size · 32 claims rest on one study

## Description and scope

A reusable course-level sequence for experiment-based learning: **ground in theory → simulate → authenticate on the real experiment → reconcile simulated and real data**. Students study the principles and procedures behind an experiment, practise it in a virtual lab where conditions can be varied without real-world cost or risk, and then run the real experiment, often through remote access to equipment, to test whether the simulated results hold. They finish by comparing the two data sets and explaining any discrepancy. It applies the [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md) principle, with [Pre-training](../principles/pretraining.md) and [Experiential Learning](../principles/experiential-learning.md) as neighbours. It is meant to repeat across the experiments of a course, with support changing from early to late experiments.

Designs in the wiki that use it include a closed-loop blended model that aligns MOOC theoretical preparation with virtual-simulation deliberate practice, and a three-week module that distributes simulation, experiment and comparison work across days.

**No claim in this wiki tests the four-phase sequence as a whole, and none compares simulate-then-authenticate with the reverse order or with real-only or simulation-only versions of the same course.** Several claims below compare a combined virtual-and-real or blended model with traditional teaching, and others bear on single phases. The dose and the support-fading schedule are **untested proposals**. Use the pattern to organise observation of what learners predict, see and explain, not to assume that the order itself produces learning.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners can predict or explain about the experiment before any simulation: a short written prediction is the cheapest observation. Prior lab experience, comfort with the data tools, access to a device and connection for remote-lab sessions. Keep unknowns as unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-self-paced`, `online-instructor-led`, `workplace`), number of experiments, session lengths, which simulation is used, whether the real experiment is on-site, remote-access or a home kit, and how many remote-lab slots exist. |
| Learner-valued goal | Ask why learners are in the course and what they want from the lab: a grade, a job skill, confidence with equipment, understanding. Record any gap from the designer's goal. |
| Designer objective | A `concept` to be understood, a `procedure` to be carried out, a `skill` such as handling instruments, or judgement about when a model can be trusted. These need different observations. |
| Outcome | The observation that will show it: a prediction compared with a result, a skills test or rater-scored task, a theory test, an unprompted real-instrument task, and the horizon (`immediate` or `delayed`). |

A request to "add a virtual lab before the real lab" does not specify these inputs. Ask for them before prescribing session counts or an expected gain. Check what the simulation can and cannot show about the real apparatus, because the reconcile phase depends on that.

## Sequence and conditional policy

1. **Ground in theory (prepare).** Use [Assigned Readings](../elements/assigned-readings.md): literature, e-materials or expert videos on the experiment's principles and procedures. End with a short written prediction of what the experiment should show and why; this is the first observation of understanding. Dose, as an untested proposal: one reading set per experiment, short enough to finish before the simulation session.
2. **Simulate (practice).** Use [Simulation](../elements/simulation.md): students vary conditions and collect predicted results. Require a prediction before the first run, a record of every run and some deliberately extreme settings. Early in the course, give a guided worksheet with specified parameters. Later, let students choose the conditions to test and say why. Dose, as an untested proposal: at least one full session per experiment, with repeat runs encouraged. Logging run counts is cheap, and nothing says what number is enough.
3. **Authenticate (validate).** Use [Experimentation](../elements/experimentation.md): students run the real experiment, on-site or through remote access, to test whether the simulated results hold. Early on, give a step list and a briefing before the session. Later, ask students to plan the run from their simulation findings. Plan a fallback for equipment or remote-slot failure. Dose, as an untested proposal: one real session per experiment, with enough time to repeat a run.
4. **Reconcile (consolidate).** Use [Data Analysis](../elements/data-analysis.md): students compare simulated and real data and explain each discrepancy, naming what the model leaves out or what the apparatus adds. Early on, give a comparison template. Later, remove it and grade the quality of the explanation. Dose, as an untested proposal: a written comparison per experiment, due before the next one starts.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Written predictions are blank or copy the reading | Ask a few learners privately what the experiment is supposed to show; check whether the reading was done and understood. | Shorten or restructure the readings and re-ask. Without something to predict from, simulation runs may be clicking; this is a proposal, not a tested branch. |
| Simulated and real data agree and students write "it worked" | Ask for one reason the real data should differ from the simulation, and for the noise or error source in the real run. | Use the prompts to bring out the assumptions of the model. See [accepting a telescope simulator](../claims/ve-acceptance-messy-data.md) [~W]. Perfect agreement may mean the real run was not independent, which only a check of the raw records can show. |
| Real data depart from the simulation and students blame their own error | Ask what the simulation leaves out, and compare repeated real runs. | Give a list of the simulation's stated assumptions and ask students to test one. The departure may be a real model limit or a real error; the comparison alone cannot say which. |
| Students prefer the simulation's results to the real ones | Ask which result they would believe if the two conflicted, and why. | Make the reconcile task weigh both sources. [Most students trusted simulated pendulums more than physical ones](../claims/student-trust-and-experience-survey-findings.md) [~M] in both conditions of one survey. That is self-reported trust in one setting, not a measure of accuracy. |
| Strong simulation work but weak real-instrument handling | Give a short unprompted task on the real equipment. | Add a briefing before the real session and more real-equipment time. The cause may be too little practice or too little guidance; no claim separates them. |
| Strong immediate scores after the simulation, weak later scores | Give a delayed question on the same concept. | Keep the real experiment and the reconcile step and re-test later. See [the immediate-but-not-sustained advantage](../claims/simulation-advantage-immediate-not-sustained.md) [~M]. |
| The remote slot or equipment fails | Check whether any real data were collected. | Offer a backup data set so the reconcile phase can go ahead, and say plainly that it is not a real run. Students in one survey [perceived a benefit from kits](../claims/home-experiment-kits-met-critical-learning-goals.md) [~W] beyond instructor-provided data, so a backup set is a stopgap. |

## Choosing configurations from evidence

- For the **simulate** phase, [instructors of 15 courses reported using simulations successfully](../claims/simulations-most-common-remote-lab-success.md) [+M] in the emergency remote transition of physics labs, including PhET and SPICE. This is a qualitative coding of survey responses about instructors' own successes. One lab-manual set describes [virtual experiments built on open simulations designed to simulate in-person labs](../claims/oer-simulations-simulate-in-person-labs.md) [+W], which is a design statement, not an outcome. Neither says that simulation should come before the real experiment.
- For simulation before real work, [students at one college reported that pre-lab simulations helped them understand concepts and feel more confident](../claims/openphys-understanding-confidence-gains.md) [+W] before physical experiments, in a Likert survey with descriptive percentages only and no test of learning reported. In a different setting, [physical and virtual materials were equally effective](../claims/physical-virtual-materials-equal-cvs-learning.md) [+M] for teaching fourth- and fifth-graders to design unconfounded experiments, and virtual-trained children designed as many unconfounded experiments with physical materials in a transfer phase one week later. The task was designing experiments, the learners were children, and it was not the four-phase sequence; whether this holds for other learners or tasks was not studied there.
- For **combined models against traditional teaching**, all of these come from medical education:
  - [the combined virtual-and-real model](../claims/virtual-real-combination-higher-experimental-skills-scores.md) [+M] scored higher on an experimental skills test in a quasi-experimental comparison of two cohorts of 100;
  - [the same model](../claims/virtual-real-combination-higher-theoretical-test-scores.md) [+M] scored higher on a theoretical test;
  - [a blended MOOC-plus-simulation model](../claims/mooc-virtual-simulation-higher-clinical-skills-assessment-scores.md) [+W] scored higher on a clinical skills assessment, with d = 1.05 in a quasi-experimental comparison in which the blended group also trained nearly twice as long;
  - [a virtual simulation experiment system](../claims/vse-higher-operational-skill-scores.md) [+M], used before hands-on experiments, gave higher instructor-rated operational skill scores than traditional laboratory teaching in a randomized comparison of 90 students over six weeks.
  None isolates the order of phases or the reconcile step. Whether the gains carry to other subjects, ages or settings was not studied in these claims.
- For **practice volume**, [blended-model students made about twice as many attempts on a virtual simulator as controls made in physical practice, and simulation attempts correlated with skills scores](../claims/doubled-practice-attempts-correlate-with-skills-scores.md) [+W]. The two counts are of different kinds of attempt, and the correlation is not causal. It supports making simulation practice visible and countable, not setting a particular number.
- For **simulation fidelity and progression**, [students reconstructed authentic work practices in a simplified simulator](../claims/students-reconstruct-authentic-practice-in-simplified-simulation.md) [~M], using what they had been told earlier. [Simulator training moved from simple low-fidelity tasks to more complex higher-fidelity ones](../claims/simulator-task-progression-low-to-high-fidelity.md) [+M] as a deliberate instructional logic. Both come from simulator-based training, not laboratory experiments. They support planning what the simulation omits and growing complexity across sessions. [Learning achievement differed significantly](../claims/anova-significant-three-optics-learning-environments.md) [~M] among hyper-realistic simulation, schematic simulation and traditional laboratory groups studying optics; treat simulation fidelity as something to observe, not assume.
- For **why the real experiment stays**, [distance learning students accepted a telescope simulator](../claims/ve-acceptance-messy-data.md) [~W], in surveys and interviews, when it resembled the real interface, gave messy data, made clear how it differed from reality and was flagged as training. [Perceived authenticity differed significantly](../claims/perceived-authenticity-differs-across-lab-formats.md) [~M] across four lab formats, with the wet lab group differing from every other group and the blended group differing from regular teaching. [Students in AI-generated and prebuilt simulation labs scored higher on immediate conceptual questions than students in a physical lab, but the difference did not persist](../claims/simulation-advantage-immediate-not-sustained.md) [~M] in later examinations; lab sections were not randomised. A [virtual lab class was reported as effective as the in-person class](../claims/virtual-labs-effective-as-in-person-physics-labs.md) [~W], but the available text prints no comparison data. Together these argue against dropping the real phase on the strength of immediate simulation scores.
- For the **reconcile** phase, one author [argues that combining simulations with experiments helps students see the connection between them and understand their limitations](../claims/simulation-experiment-combination-builds-connection-awareness.md) [+W]. This is a belief with no empirical test.
- For **order and extra media**, [video-then-virtual and virtual-then-video did not differ in conceptual understanding](../claims/experiment-sequence-no-effect-remote-inquiry.md) [~M] in one randomized experiment, and [adding a video experiment to a virtual one gave no advantage over virtual alone](../claims/video-virtual-combination-no-advantage-over-virtual-only.md) [~M]. Those studies used video and virtual experiments, not simulation and a real run. They warn that a second representation is not automatically additive and that order effects should be checked.
- For **format and satisfaction**, [one lab-manual set was designed for 2.45-hour classes and can be simplified](../claims/virtual-labs-245-hour-simplifiable.md) [+W] for conceptual or short-time classes; this is a design statement, not a dose finding. [Combined-model students reported higher satisfaction on seven dimensions](../claims/virtual-real-combination-higher-learning-satisfaction.md) [+M].

Do not turn percentages or p-values from different settings into a common effect size, and do not predict delayed retention from immediate scores. A precise abstention names the missing comparison, here the same course with and without the simulation phase, or with the phases reversed, and the delayed observation.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the learners should be able to do afterwards** (explain a concept, carry out a procedure, handle real instruments), **what access to real equipment exists** (on-site, remote slots, home kits, none), and **how much time and live support there is per experiment**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice` learners, `concept` goal, `classroom` physics lab | Put a short reading and a prediction before the simulation, and use the simulation as a pre-lab; expect confidence gains to be self-reported | [Pre-lab simulations: self-reported understanding and confidence](../claims/openphys-understanding-confidence-gains.md) [+W] |
| `skill` or `procedure` goal in a clinical or technical programme | Count simulation practice attempts and keep a rated real-task assessment at the end | [Combined model: higher skills scores](../claims/virtual-real-combination-higher-experimental-skills-scores.md) [+M]; [practice attempts and scores](../claims/doubled-practice-attempts-correlate-with-skills-scores.md) [+W] |
| Real-lab time is cut, and the plan is to drop the real run if immediate simulation scores look good | Keep a short real or remote run, and test again after a delay | [Advantage immediate, not sustained](../claims/simulation-advantage-immediate-not-sustained.md) [~M] |
| `online-self-paced`, with no lab access | Use simulation plus a home kit or remote run for the authenticate phase where possible; if only backup data exist, label them as such | [Home kits: perceived benefit beyond simulations](../claims/home-experiment-kits-met-critical-learning-goals.md) [~W] |
| `online-instructor-led`, with a live session available | Add a short live briefing before the real-lab phase | untested default |
| Class periods are short, or the goal is conceptual only | Simplify the simulation tasks and keep one real comparison per experiment | [Virtual labs designed for 2.45-hour classes, simplifiable](../claims/virtual-labs-245-hour-simplifiable.md) [+W] |
| Learners are young children or the task is designing experiments | Simulation-then-physical transfer is plausible, but the sequence itself is untested here; observe transfer to physical materials | [Physical and virtual materials equally effective for children](../claims/physical-virtual-materials-equal-cvs-learning.md) [+M] |
| Learners tend to trust the simulation over the real data, or the simulation is very clean | Add messy-data runs and a reconcile task that names the model's omissions | [Messy data and clarified differences](../claims/ve-acceptance-messy-data.md) [~W]; [trust in simulated pendulums](../claims/student-trust-and-experience-survey-findings.md) [~M] |
| The main goal is lab skills, not concepts | Give the real phase more time. Instructors' simulation use was higher in concept-focused courses; the claim records usage, not effectiveness | [PhET use by learning goal](../claims/phet-use-higher-concept-focused-courses.md) [~M] |
| A large class has few remote-lab slots | Rotate small groups through the real slot, with each learner submitting an individual reconcile write-up | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Does using a simulation together with the real equipment beat using only one of them?* [A narrative review reports that combining real and virtual experiments beats real experiments alone, with one study of 202 secondary students as its quoted example](../claims/combined-real-virtual-labs-outperform-single-modes.md) [+M]
- *Should the simulation come before the real or hands-on task, or after it?* [Students trained with simulated patients before bedside teaching scored significantly better on the final practical examination than students trained in reverse order](../claims/simulation-first-better-final-exam-pain-medicine.md) [+W]
- *Does practice in a simulator carry over to performance in the real task?* [In a review of image-guided procedure training, simulator or phantom practice carried over to procedures on real patients in the studies described, but most transfer studies were not randomised](../claims/ir-simulation-clinical-transfer-limited.md) [+W]
- *Can a virtual simulation stand in for physical materials or authentic situations, and what does each format do better?* [Brief physical experience improves physics quiz scores in one set of experiments, while physical and virtual experimentation teach heat and temperature concepts equally well in another](../claims/physical-experience-enhances-science-learning.md) [~M]

## Elements and limits

[Assigned Readings](../elements/assigned-readings.md), [Simulation](../elements/simulation.md), [Experimentation](../elements/experimentation.md) and [Data Analysis](../elements/data-analysis.md) carry the four phases. Related elements: [Practice](../elements/practice.md), [Hands-on Learning](../elements/hands-on-learning.md) and [How-it-works laboratory activities](../elements/how-it-works-lab-activity.md). Principles the pattern draws on: [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md), [Pre-training](../principles/pretraining.md), [Experiential Learning](../principles/experiential-learning.md), [Technology should augment, not supplant, learning processes](../principles/technology-augments-not-supplants-processes.md) and [Use computer tools that let students explore hypotheses faster](../principles/exploration-tools-fast-hypothesis-testing.md).

This pattern fits experiments where a simulation of the same system exists and a real run, or at least real data, is obtainable. It does not fit goals with no simulable counterpart, and the claims above give no basis for it in settings they did not study. No claim in this wiki tests the sequence as a whole, the order of simulation before real experiment, the reconcile step, or any dose or fading schedule. The policy supports observation and design reasoning; its effects remain to be established with learners.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Ground in theory** (prepare): [Assigned Readings](../elements/assigned-readings.md). Students study literature, e-materials, or expert videos covering the experiment's principles and procedures.
2. **Simulate** (practice): [Simulation](../elements/simulation.md). Students run virtual-lab simulations, varying conditions and collecting predicted results without real-world cost or risk.
3. **Authenticate** (validate): [Experimentation](../elements/experimentation.md). Students perform the real experiment, often through remote access to laboratory equipment, to test whether the simulated results hold.
4. **Reconcile** (consolidate): [Data Analysis](../elements/data-analysis.md). Students compare simulated and real data and explain any discrepancies between them.

## Further evidence, not yet read against this model

Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [Seventh-graders' conceptual understanding scores in physics rose from pre-test to post-test across a guided remote lesson with virtual and video experiments](../claims/remote-inquiry-virtual-video-experiments-improve-conceptual-understanding.md) [+M]
- [Live classroom simulation developed class-teaching knowledge better than VR simulation among university teaching assistants, while the VR advantage in lab-teaching knowledge was not statistically significant](../claims/vr-vs-live-simulation-domain-specific-teaching-knowledge.md) [~M]
- [In an electric-potentials laboratory, students who used either a prebuilt simulation or an AI-generated simulation scored significantly higher on immediate conceptual questions than students using physical equipment (η² = 0.359).](../claims/ai-and-prebuilt-sims-outperform-physical-lab-on-conceptual-questions.md) [~M]
- [Instructors and student pilots report that the absence of physical motion feedback limits VR flight practice, notably in critical moments](../claims/no-motion-feedback-limits-vr-flight-practice.md) [~W] — attached 2026-12-23 from Vallès-Català et al. (2026), which proposed "Instructor-led VR rehearsal of the first real flight".
- [Student pilots who rehearse in a 45-minute instructor-led VR session receive higher marks on their first real flight than those given a classroom session](../claims/vr-rehearsal-higher-first-real-flight-marks-than-classroom.md) [+M] — attached 2026-12-23 from Vallès-Català et al. (2026), which proposed "Use VR to complement classroom teaching and real flight in early pilot training"; tests this page's relationship.

## Claims

- [Seventh graders who used a water-analogy simulation and then real circuit kits scored higher on a simple electricity test than those who used only the simulation or only the kits](../claims/combined-simulation-laboratory-beats-either-alone-electricity.md) [+W]
- [Simulator training before real patients speeds bronchoscopy skill acquisition versus traditional training](../claims/simulator-training-transfers-to-real-patients.md) [~W]

## Related Patterns
- [Experiential Learning Cycle](../patterns/experiential-learning-cycle.md): the general experience-reflect-conceptualise-test loop; this pattern fixes a medium order (simulation then real) and ends with an explicit comparison of the two data sets.
- [Cognitive Apprenticeship](../patterns/cognitive-apprenticeship.md): organised around expert modelling, coaching and fading of support; this pattern organises by the order of media and fades support through the experiment series.
- [Practice with Simulated People](../patterns/practice-with-simulated-people.md): simulated interlocutors for practice; this pattern simulates apparatus and systems and then checks them against a real run.

## Examples
- [Five ways of assigning problem tasks within interactive lessons](../designs/five-problem-task-assignment-ways.md)
- [Scaffolded progressive notebook sequence moving from foundational physics to authentic data-analysis workflows](../designs/gw-explorer-scaffolded-notebook-progression.md)
- [Historical-context-plus-hands-on-simulation pattern for teaching ancient navigation](../designs/historical-context-hands-on-navigation-pattern.md)
- [Educational website on laser interferometry with four integrated panes](../designs/interferometry-educational-website-four-panes.md)
- [Instructional methods in quantum education form a developmental progression from intuition to application](../designs/quantum-education-intuition-to-application-progression.md)
- [Research feedback experimental teaching model (RFETM): a five-component reform of basic medical experimental teaching](../designs/rfetm-five-component-teaching-model.md)
- [Station-based reinforcement cycle: lecture, simulation, then physical station application with feedback](../designs/station-based-reinforcement-cycle.md)
- [Three-session simulated-experiment programme combining cooperative and guided learning](../designs/three-session-guided-cooperative-simulated-experiment-programme.md)
- [Three-week module structure distributing simulation, experiment, and comparison work across days](../designs/three-week-simulation-experiment-module-structure.md)
- [Teaching model combining virtual simulation and real experiment across a sequenced semester](../designs/virtual-real-combined-teaching-model-microbiology.md)
- [Blended training model combining VR simulation, thinking-path tracking map method, and bedside assignments](../designs/vr-thinking-path-bedside-assignment-blended-model.md)
- [Quantum Communications Lab — a 3-hours hands-on workshop at the 6th INFIERI Summer School](../designs/quantum-communications-lab-infieri-workshop.md)
- [Six interdependent design principles anchoring the framework](../designs/stem-pjbl-six-design-principles-rectification.md)

## Key Sources
- Flegr, S., Kuhn, J., & Scheiter, K. (2023). How to foster STEM learning during Covid-19 remote schooling: Combining virtual and video experiments. Learning and Instruction, 86, 101778. https://doi.org/10.1016/j.learninstruc.2023.101778
- G. Martínez, F. L. Naranjo, Á. L. Pérez, M. I. Suero, and P. J. Pardo. (2011). Comparative study of the effectiveness of three learning environments: Hyper-realistic virtual simulations, traditional schematic simulations and traditional laboratory. Phys. Rev. ST Phys. Educ. Res. 7(2), 020111. https://doi.org/10.1103/PhysRevSTPER.7.020111
- Li Kaiyue, Li Qun, Wang Linding, Wang Xiaonan, Ding Xiaojuan, Liu Boyu. (2025). Virtual simulation experiments in medical education: technology acceptance, learning outcomes, and motivational impacts. BMC Medical Education. https://doi.org/10.1186/s12909-025-08025-6
- Triona, L. M., & Klahr, D. (2003). Point and Click or Grab and Heft: Comparing the Influence of Physical and Virtual Instructional Materials on Elementary School Students' Ability to Design Experiments. Cognition and Instruction, 21(2), 149–173. https://doi.org/10.1207/s1532690xci2102_02
- Alexandra Werth, Jessica R. Hoehn, Kristin Oliver, Michael F. J. Fox, and H. J. Lewandowski. (2022). Rapid Transition to Remote Instruction of Physics Labs During Spring 2020: Instructor Perspectives. Originally published 2021. [doi:10.1103/physrevphyseducres.18.020129](https://doi.org/10.1103/physrevphyseducres.18.020129)
- Ashadul Halder and Shibaji Banerjee. (2026). Bridging the Gap Between Virtual and Physical Laboratories: A Web-Based Interactive Platform for Undergraduate Physics Practicals. Originally published 2025. [doi:10.1088/1361-6552/ae29d5](https://doi.org/10.1088/1361-6552/ae29d5)
- Daniel Howard and Mariel Meier (2021). Meeting Laboratory Course Learning Goals Remotely via Custom Home Experiment Kits. Originally published 2020. [doi:10.1119/5.0021600](https://doi.org/10.1119/5.0021600)
- Giulia Messina Dahlberg · Susanne Gustavsson. (2025). Keeping worlds apart to put them back together: VET teachers' instructional patterns in simulation-based training. Instructional Science. https://doi.org/10.1007/s11251-025-09714-x
- Jeff Bale, James Day, J. Ives, and D. A. Bonn. (2026). Constraints From Simulation Improve Experiential Outcomes in Laboratory Environment. arXiv. [doi:10.48550/arXiv.2605.30624](https://doi.org/10.48550/arXiv.2605.30624)
- Kolb U., Brodeur M., Braithwaite NStJ., and Minocha S. (2018). A Robotic Telescope For University-Level Distance Teaching. RTSRE Proceedings Vol. 1, No. 1. [doi:10.48550/arXiv.1806.02989](https://doi.org/10.48550/arXiv.1806.02989)
- Malikova Z, Ualikhanova B, Turmambekov T, Rakhashev B and Berdaliyev D (2026). Artificial intelligence in university physics education: a systematic review of empirical studies. Front. Educ. 11:1964629. https://doi.org/10.3389/feduc.2026.1964629
- Maximilian Haberbosch, Marvin Deiters, and Steffen Schaal (2025). Combining Virtual and Hands-on Lab Work in a Blended Learning Approach on Molecular Biology Methods and Lab Safety for Lower Secondary Education Students. Education Sciences, 15(2), 123. https://doi.org/10.3390/educsci15020123
- Meng L 2024
- Yossi Ben-Zion, Turhan K. Carroll, Colin G. West, Jesse Wong, and Noah D. Finkelstein. (2026). Leveraging generative artificial intelligence for simulation-based physics experiments: A new approach to virtual learning about the real world. Originally published 2025. [doi:10.1103/s8dy-kqy5](https://doi.org/10.1103/s8dy-kqy5)
- Zhang Wang, Li Zonghuan, Li Pengcheng, Liu Changhuan, Wang Zheng, Liu Yuping, Zhu Lekai, Shi Yulong, Fang Xue, Wang Xinghuan, Xie Zhe, Wang Xin. (2025). MOOC-virtual simulation integration enhances surgical clinical skills: a quasi-experimental study. Medical Education Online. https://doi.org/10.1080/10872981.2025.2579396
