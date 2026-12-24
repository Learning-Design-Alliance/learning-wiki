---
type: pattern
id: problem-based-learning
aliases: [problem-based-learning-pbl, maastricht-seven-step-pbl-tutorial-cycle]
title: Problem-Based Learning
description: "A reusable policy for problem-centred units: establish what learners already know of the target content, guide novices explicitly, use a problem-first phase only where learners can generate partial solutions and instruction follows, and judge the unit on individual outcomes."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-10-19
sources:
  - id: hmelo-silver-2004
    resource: "https://doi.org/10.1023/B:EDPR.0000034022.16470.f3"
    title: "Hmelo-Silver, C. E. (2004). Problem-based learning: What and how do students learn? *Educational Psychology Review, 16*(3), 235-266"
    author: Hmelo-Silver, C. E
  - id: savery-2006
    resource: "https://doi.org/10.7771/1541-5015.1002"
    title: "Savery, J. R. (2006). Overview of problem-based learning: Definitions and distinctions. *Interdisciplinary Journal of Problem-Based Learning, 1*(1), 9-20"
    author: Savery, J. R
  - id: murray-harvey-2013
    resource: "https://eric.ed.gov/?id=EJ1108330"
    title: "Murray-Harvey, R., Pourshafie, T., & Santos Reyes, W. (2013). What teacher education students learn about collaboration from problem-based learning. Journal of Problem Based Learning in Higher Education, 1(1), 114-134. https://eric.ed.gov/?id=EJ1108330"
    author: "Murray-Harvey, R., Pourshafie, T., & Santos Reyes, W"
author: PBL tradition
grain_size: unit
---

# Problem-Based Learning

> **Pattern** · [All patterns](index.md)
> **Evidence** · 243 claims (116 for, 109 mixed, 18 against) · 171 studies (82 causal, 47 quant-synthesis, 13 review, 8 qualitative, 8 theoretical, 7 associational, 6 design), `q1`–`q4` · 55 of 171 report an effect size · 221 claims rest on one study

## Description and scope

A reusable policy for organizing a unit around a problem that learners must investigate, deciding how much guidance to give and when, and reading what learners do with the problem. It instantiates the [conditional principle](../principles/problem-based-learning.md). The study configurations below are evidence; the response-dependent policy is an **untested design proposal**. Use it to gather better evidence about a learner group, not to certify that a learner is "ready for open problems".

The pattern is general across domains. A course for a particular setting (a medical curriculum, a primary science unit) is a design that may use it; the longer description of the tradition, from the former `problem-based-learning-pbl` page, is kept in the merged block at the end of this page.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | Age band and task-specific starting knowledge (`novice`, `intermediate`, `advanced`, or `?`); a brief independent attempt at framing the problem or a comparable one; what the learner says they would need to know. Preserve unknowns. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `workplace-clinical`, ...), duration, group size and roles, available resources, who facilitates, and exactly what guidance, instruction and feedback are planned and when. |
| Learner-valued goal | Ask what the learner wants from working on this problem and why. Record disagreement with the designer objective; negotiate rather than assume agreement. |
| Designer objective | The concept, principle or complex skill the problem is meant to carry (`principle`, `complex-skill`, ...), and whether a correct solution to the problem as posed actually requires it. |
| Outcome | Separate instruments for conceptual understanding, transfer, procedural fluency and product quality; individual as well as group measures; immediate and delayed horizons. |

A request for "more engaging, real-world learning" does not specify these inputs. Ask for them before choosing a problem, a guidance level or a predicted gain. Check first that the problem, the resources and any model solution are correct and that the target concept is needed to solve it.

## Sequence and conditional policy

1. **Elicit briefly.** Present the problem and ask each learner (not only the group) for a first framing: what is the question, what do they already know, what do they need to learn. Keep this short; record it as a learning exposure.
2. **Choose the guidance level provisionally.** Default for task-specific novices on the target content: make the content explicit (a short explanation, a worked or modelled example, a short text read before the group discusses the problem, resources that carry it) before or alongside the problem, and use the problem to apply and connect it. A problem-first phase is a narrower candidate, for learners who can generate several partial solutions from what they already know and make real headway on the problem (pilot it), in mathematics and science rather than other domains where it has not replicated, always followed by consolidating instruction. Do not adopt PBL on its label: the average curriculum-level effect is small and varies widely, so the configuration decides.
3. **Run the problem phase with contingent facilitation.** Increase support when a learner or group is stuck, reduce it when they progress; record each intervention. Ask learners to make their solutions visible, including flawed ones.
4. **Consolidate.** Teach the canonical idea explicitly, building on and contrasting with the solutions learners produced. Do not treat the consolidation as optional: the problem-first evidence concerns problem solving *followed by* instruction.
5. **Reobserve individually.** Use a new problem or a changed condition, scored separately for concept, transfer and procedure, at the agreed horizon. If the response disagrees with the expectation, revise the interpretation or the configuration.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Learners cannot frame the problem or list learning issues | Re-present the problem in a familiar representation or with a model of a finished product; ask for a first decision only. | If a familiar framing releases a start, the barrier may be access or representation: adjust the problem. If not, supply the missing content explicitly before continuing: in one experiment, students without relevant prior knowledge who elaborated in a problem-based discussion recalled less than those who did not, immediately and after a delay. Neither branch is a validated diagnosis. |
| Group is active, but solutions do not use the target concept | Ask what idea the solution depends on; check whether the problem as written requires the concept. | If the concept is not required, revise the problem. If it is required and absent, move consolidation earlier or add a targeted resource. Activity alone does not show learning. In one design experiment, [a student asked twelve times in 53 minutes what the group's work meant in disciplinary terms and nobody answered adequately](../claims/twelve-unanswered-conceptual-questions.md) [+W]: a repeated conceptual question is a cue for the facilitator to explain, not to wait. |
| Discussion is all explanation-building, little checking against the problem's data | Ask which facts in the problem the group's explanation does not yet account for; ask each member privately what they are unsure of. | Prompt data exploration and reflection on the group's reasoning. In one tutorial group, [discussion during problem analysis was mainly theory building, with less data exploration and meta-reasoning](../claims/pbl-discussion-mainly-theory-building.md) [~W], and stimulated recall showed that [the talk revealed only part of members' thinking](../claims/pbl-verbal-interaction-tip-of-iceberg.md) [~W]: a quiet member may be reasoning, and a fluent group may be hiding gaps. Both from one qualitative study; the prompt is an untested proposal. |
| Several varied, partly wrong solutions generated | Ask learners to compare two of their solutions and say what each assumes. | Proceed to consolidating instruction that contrasts these solutions with the canonical one. The claim page places the effect mostly in well-structured domains such as mathematics, and its synthesis reports a reversal for second to fifth graders. |
| Strong group product, weak individual explanation | Individual explanation or changed-condition task, matched in demand; ask each member to describe in writing how the group negotiated and built its solution. | Add individual accountability and individual practice; record who contributed what. Do not read the group score as each member's. In one qualitative study of teacher education students, only about half of their written accounts of PBL group work showed co-regulation and co-construction rather than divided group work. |
| Conceptual probe passed, routine procedure failed | Score procedure separately under the same conditions. | Add targeted procedural practice; the problem-first evidence records no procedural advantage, so this is expected rather than a failure of the policy. |

## Choosing configurations from evidence

- **Whether to expect anything from the PBL label.** [The overall effect in a 353-outcome re-analysis is modest (g = 0.27)](../claims/pbl-overall-effect-modest-large-heterogeneity.md) [~M], [ranges from g = −1.26 to 1.91](../claims/massive-range-pbl-outcome-effect-sizes.md) [~M] and, in the same re-analysis, may be inflated by publication bias (g = 0.103 after trim-and-fill). Plan and evaluate the specific configuration; do not promise a gain from the format. An essay citing an older review reports [equivocal results on knowledge acquisition and clinical reasoning, attributed to how faithfully programmes implement PBL](../claims/pbl-evidence-base-equivocal.md) [~W] (second-hand; the review itself is not read on the claim page), and a meta-synthesis of meta-analyses reports [PBL ahead of conventional instruction on skill development and on student and teacher satisfaction](../claims/pbl-superior-skill-development-satisfaction.md) [+W] (no effect sizes in the text available). Both point the same way: which outcome, and which implementation, decide the result.
- **Who facilitates.** [Tutor background did not predict learning](../claims/tutor-background-meta-regression-not-predictive.md) [~M] in the same data. One observational study of seven tutors found the opposite: essay scores were higher under tutors whom students rated as using more subject expertise. In a field experiment across 98 health-sciences PBL courses, [staff-tutored groups scored slightly higher than peer-tutored groups](../claims/staff-tutoring-small-achievement-advantage-pbl.md) [~M] (6.79 against 6.64 on a ten-point scale): a real but small difference, so peer tutors are a workable option where staff are scarce, provided they get the preparation below. Prepare facilitators in the guidance and consolidation moves below rather than relying on content expertise or its absence; whether facilitation training itself changes outcomes is not recorded in the wiki.
- **Amount of guidance.** For novices, [unassisted discovery underperforms explicit instruction, while enhanced discovery outperforms other instruction](../claims/minimal-guidance-less-effective-for-novices.md) [-S]. This rules out a configuration in which essential content is left for novices to find unsupported; it does not rule out guided problem work. The meta-analysis reports results by age but not by prior knowledge, so on its own it does not show that the deficit is specific to novices; and the generation form of enhanced discovery showed no benefit.
- **Prior knowledge before a problem-based discussion.** In one randomized 2×2 experiment (66 students), [elaboration during a problem-based discussion interacted with relevant prior knowledge on immediate recall](../claims/elaboration-prior-knowledge-interaction-immediate-recall.md) [~M] (η² = .06, p = .06), and [students without relevant prior knowledge who elaborated recalled less than those who did not](../claims/elaboration-without-prior-knowledge-harms-recall.md) [-M], on the immediate and the delayed test. This is the most direct evidence in the wiki for the default at step 2: give learners some relevant prior knowledge (a short text, a pre-reading) before they discuss the problem. It is one study, measuring text recall rather than transfer. An earlier randomized trial with first-year medical students points the same way for a relevant problem: [discussing it before studying a text raised accurate recall of both explanatory and descriptive content](../claims/pbl-recall-benefit-general-not-explanation-specific.md) [+M], [without changing the number of inaccurate propositions](../claims/pbl-discussion-no-increase-inaccurate-propositions.md) [~W], but [did not increase the inferences learners made in recall](../claims/pbl-discussion-no-increase-in-immediate-inferences.md) [~W]. So the evidence in the wiki supports problem discussion as preparation for reading, measured as memory for the text, not as a source of deeper inference. In an example-and-problem sequencing study, [pre-test knowledge strongly predicted application and transfer scores whatever the order](../claims/pretest-predicts-inquiry-outcomes.md) [~W]: measure prior knowledge at step 1 and read any outcome against it.
- **Who sets the learning issues.** In an experiment reviewed by Loyens et al., [groups who generated their own learning issues studied more materials and spent more time on self-study and reporting](../claims/self-generated-learning-issues-benefit-pbl.md) [+W] than groups handed the issues with the same problem. That supports step 1's "what do they need to learn" coming from learners; the review prints no achievement outcome, so it is evidence about study behaviour, not learning.
- **Whole problems or parts first.** [A training-design argument holds that practising whole complex tasks favours transfer](../claims/whole-task-performance-improves-transfer.md) [+W], which is the rationale for a whole problem; no study comparing whole-task with part-task practice is recorded on that claim. For learners with very little prior knowledge facing a task with many interacting elements, [presenting isolated parts before the integrated task helped](../claims/part-task-practice-reduces-load-for-novices.md) [~M] in one experiment. So for absolute novices on a complex problem, isolate the key parts first and then return to the whole problem.
- **Order of problem and instruction.** For conceptual and transfer outcomes, [a problem-first phase followed by instruction](../claims/productive-failure-improves-conceptual-learning.md) [~S] has meta-analytic support over the same instruction taught first, with no procedural difference and small differences favouring instruction first for second to fifth graders and for domain-general skills. A randomized experiment with ninth-graders learning standard deviation, reported in Kapur (2016), found the same pattern (better conceptual understanding and transfer, no procedural difference) when students generated solutions individually, and [the small-group version with ninth-graders learning variance](../claims/pf-outperformed-di-variance-conceptual-transfer.md) [+W] reported the same. Choose it only with a consolidation phase, for learners old enough, and judge it on conceptual and transfer measures. The claim page reports no delayed-horizon breakdown. Two qualifications: across studies, [PS-I benefits appeared where most learners solved the initial problems (80–90%) and not where few did (14–28%)](../claims/solution-rate-moderates-ps-i-benefits.md) [~W] (a cross-study comparison in a theoretical paper), so learners need enough knowledge to make real headway, not merely to fail; and in social-science research methods, [problem-first did not outperform instruction-first in two quasi-experiments with tenth-graders](../claims/pf-effect-not-replicated-non-stem-research-methods.md) [-M]. A secondary account holds that [groups given harder, ill-structured problems solved fewer but did better on later problems](../claims/productive-failure-deeper-learning-lower-posttests.md) [~W]; it is reported second-hand in an editorial, and it is a reason to judge the phase on a later problem (step 5) rather than on the problem phase itself.
- **Facilitation.** [Contingent scaffolding](../claims/contingent-scaffolding-improves-learning.md) [+M] (support raised after failure, lowered after success) outperformed fixed or absent support in small one-to-one tutoring studies, with better transfer in one. It is a candidate rule for a facilitator, not a tested result in PBL groups.
- **Case-based formats.** [Case-based learning](../claims/case-based-learning-improves-exam-performance.md) [~M] raised exam scores in one non-randomized biology cohort, while a systematic review in health professional education found the evidence on learning inconclusive and noted that gains may come from group work. Do not expect a case or problem format alone to carry the effect.
- **Lectures alongside the problem sessions.** In a qualitative comparison across curricula, [where more content was covered in lectures, students in PBL sessions repeated lecture facts rather than questioning or challenging, though the prior knowledge made them less afraid to speak](../claims/scope-of-pbl-implementation-shapes-discussion.md) [~W]. This is the cost side of step 2's default: content given first eases participation and can close down the discussion. Pose a problem the lectured content informs but does not answer.

Do not rank these results against one another: their comparators (instruction-first, explicit instruction, fixed support, lecture and reading) and outcomes differ. A precise abstention names the missing comparison, outcome or observation and the next way to resolve it.

## Fitting the design to a situation

Ask for four facts when the brief omits them: **can learners generate partial solutions to the problem from what they already know?**, **how much time is there (one session or several)?**, **who facilitates, and how many groups each?**, and **which outcomes will be assessed (knowledge, procedure, transfer)?**

| If the brief says… | Then change… | Basis |
|---|---|---|
| Learners are novices on the content the problem needs | At step 2, teach the content first or alongside (short explanation, worked example, a short text to read before the group discusses the problem) and use the problem to apply it | [Minimal guidance is less effective for novices](../claims/minimal-guidance-less-effective-for-novices.md) [-M]; [Elaborating without relevant prior knowledge lowered recall](../claims/elaboration-without-prior-knowledge-harms-recall.md) [-M] (one experiment, university students) |
| Learners are absolute novices and the problem has many interacting parts | Before the whole problem, give short practice on its key parts in isolation, then pose the integrated problem | [Part-task practice helped absolute novices on high-interactivity material](../claims/part-task-practice-reduces-load-for-novices.md) [~M] (one experiment, not in PBL) |
| Learners can generate several partial solutions and the goal is conceptual | Run a short problem-first phase, have groups make their solutions visible, then build step 4's instruction on those solutions. Pilot the problem first: check that learners produce several ideas and make headway on it; if few get anywhere, teach first | [Problem-first improves conceptual learning when instruction follows](../claims/productive-failure-improves-conceptual-learning.md) [+M]; [Larger effects when instruction builds on student solutions](../claims/pf-fidelity-predicts-psi-effect-size.md) [+M]; [PS-I benefits appeared with high, not low, initial solution rates](../claims/solution-rate-moderates-ps-i-benefits.md) [~W] (cross-study comparison) |
| The domain is outside mathematics and science (for example, social-science methods) | Treat problem-first as unproven there; prefer instruction first with the problem as application, or run problem-first as a comparison and measure it | [Problem-first did not outperform instruction-first for social-science research methods](../claims/pf-effect-not-replicated-non-stem-research-methods.md) [-M] (two quasi-experiments, tenth-graders) |
| The facilitator wants to hint learners toward the method during the problem phase | Do not steer toward the canonical method before step 4; in two studies hints or prompts raised solution quality but not later learning. Showing a full worked solution in place of the attempt is a different choice, with mixed results: it improved transfer for pre-service teachers, while seventh graders did better on far transfer after an unguided attempt (only those identified as gifted) | [Guidance during initial problem solving does not improve learning from instruction](../claims/initial-guidance-does-not-improve-learning-from-instruction.md) [~M] |
| Fluent execution of a procedure is part of the objective | Add targeted procedural practice after the consolidation; problem-first gave no procedural advantage | [PS-I shows no pooled benefit for procedural knowledge](../claims/psi-procedural-knowledge-null-pooled-effect.md) [~M] |
| Learners are roughly 7–11 years old | Reverse the order: teach first, then pose the problem as application | [PS-I effects are negative for 2nd–5th graders](../claims/psi-effect-increases-with-grade-level.md) [-M] |
| Only one short session is available | Keep the problem phase short and the design simple, or teach first; do not cram the full sequence into a few hours | [The fidelity benefit reverses for very short interventions](../claims/psi-fidelity-time-span-interaction.md) [~M] |
| The assessment is a basic-knowledge exam | Add explicit review and practice of the facts the exam covers; do not count on the problem work to carry them | [PBL: null or negative on basic knowledge](../claims/pbl-null-basic-knowledge-positive-transfer.md) [~M] (mixed: a meta-analysis of Iranian health-professions courses found higher examination scores with problem-based learning than with lectures) |
| Facilitators are not content experts | Give each facilitator the model solution, the target concept and a consolidation script; content background alone did not reliably predict learning in most studies, though essay scores were higher under tutors rated as using more subject expertise in one observational study. Where facilitators are peers (senior students), give them the same materials and expect at most a small shortfall | [Tutor background did not predict learning](../claims/tutor-background-meta-regression-not-predictive.md) [~M]; [Staff-tutored groups scored slightly higher than peer-tutored groups](../claims/staff-tutoring-small-achievement-advantage-pbl.md) [~M] (one field experiment, health sciences) |
| Tutorial groups are large | Split into small or medium groups for the problem work, each with a clear role structure; do not run the self-directed phase as one large group | [Small and medium tutorial groups gained self-directed-learning readiness; large groups declined](../claims/tutorial-group-size-moderates-sdl.md) [~W] (one pre–post study reported in a review; a self-report scale, not achievement) |
| Content is taught in lectures running alongside the problem sessions | Write problems the lectured content informs but does not settle; ask learners for questions and challenges, not a summary of the lecture | [More lecture coverage went with less critical discussion in PBL sessions, but more willingness to speak](../claims/scope-of-pbl-implementation-shapes-discussion.md) [~W] (one qualitative cross-curriculum study) |
| Group work runs online over several weeks | Re-launch the group's script part-way through (new roles, a fresh argument task, a facilitator check-in), since a script that holds at the start does not hold by itself | [Online PBL groups followed the scripted sequence at first, but the longest discussions drifted to social bonding with fewer high-cognitive interactions](../claims/pbl-group-sequence-derails-to-social.md) [~W] (one sequence-analysis study); the re-launch is an untested proposal |
| Learners work alone (`online-self-paced`) | Replace the facilitator with support that rises after a failed attempt (a hint, then a worked step) and falls after success, and show typical solutions before the consolidation; let a learner who has tried reach an explicit answer rather than only further hints | [Contingent scaffolding improves learning](../claims/contingent-scaffolding-improves-learning.md) [+M] (one-to-one tutoring); [Most learners using a staged-disclosure feedback agent felt able to make their own design decisions, but about two in five found it too indirect when they needed an explicit answer](../claims/staged-feedback-survey-perceptions.md) [~W] (one self-selected survey); the self-paced version is an untested proposal |
| One facilitator for many groups | Collect solutions from a sample of groups and build the consolidation on the three or four most common | untested proposal |
| Group products will be the main evidence of learning | Add the individual reobservation at step 5 and record who contributed what; a group product does not show what each member can do | [About half of students' written accounts showed collaborative learning rather than divided group work](../claims/half-of-texts-showed-collaborative-learning.md) [~W] (one qualitative study, teacher education); the individual reobservation is an untested proposal |
| Collaboration is itself an objective (for example, future teachers who will run group work) | Name and teach the skills learners themselves identify (interpersonal, problem-solving and group skills such as sharing roles and resolving conflict) and the attitudes (valuing others' perspectives, interdependence); before the first problem, prepare learners for group work (reading, discussing past good and bad group experiences, practising forming and running a team), as in the [prepare-and-assess strategy](../strategies/prepare-and-assess-pbl-process-reflection.md); have learners reflect in writing on how their group worked and assess that reflection; do not expect learners to report gains in higher-level thinking unprompted | [Skills named: interpersonal, problem-solving, group](../claims/pbl-skills-interpersonal-problem-solving-group.md) [+W]; [Attitudes named: valuing others' perspectives, interdependence, learning about self](../claims/pbl-attitudes-valuing-interdependence-self.md) [+W]; [Knowledge described as generation, application, dissemination, plus pedagogical knowledge](../claims/pbl-knowledge-generation-application-dissemination.md) [+W]; [Students rarely described higher-level cognitive or metacognitive gains](../claims/minimal-reference-higher-level-processing-benefits.md) [~W] (all one qualitative study of 122 students; what learners said, not measured gains) |
| The written unit is tightly scripted, and a real event tied to the driving question arises during it | Allow the facilitator to pause the script and let learners take up the event, then return to the target concept in the consolidation | [A teacher's departure from the written PBL sequence to respond to a real event deepened student-directed inquiry](../claims/spontaneous-authenticity-in-pbl-deepens-student-directed-inquiry.md) [+W] (one grade-3 classroom case study; sufficient there, not shown to be general) |
| The brief adds AI tools to the problem phase and expects higher scores | Treat the AI support as part of the configuration to be evaluated; the one comparison recorded set AI-supported PBL against lecture, so it cannot separate the AI from the PBL. If an AI agent withholds answers to preserve learner agency, give it a route to an explicit answer after repeated attempts and check it does not repeat itself | [AI-supported PBL scored higher than lecture in robotics programming](../claims/ai-pbl-higher-posttest-academic-achievement.md) [~W] and [showed higher normalised gains than the control group](../claims/ai-pbl-high-ngain-versus-control-low.md) [~W] (the same quasi-experiment); a systematic review of 50 studies states that [AI supports educator–student collaboration through real-time feedback and scaffolding](../claims/ai-pbl-enhances-educator-student-collaboration.md) [~W] and [adaptive, personalised learning linked to engagement and problem solving](../claims/ai-pbl-adaptive-personalized-engagement.md) [~W], but reports no outcome data; [Staged-disclosure feedback agent: most felt able to make their own design decisions, 39% found it too indirect, 43% reported repetition](../claims/staged-feedback-survey-perceptions.md) [~W] |

## The evidence by question

- *Does PBL as a curriculum format raise achievement over conventional instruction, and how reliably?* [The overall effect of PBL in the tutor-background meta-analysis is modest (g = 0.27) with large, statistically significant heterogeneity](../claims/pbl-overall-effect-modest-large-heterogeneity.md) [~M]
- *Should learners attempt a problem before the idea is taught, and what must the teaching afterwards do?* [Productive Failure Improves Conceptual Learning](../claims/productive-failure-improves-conceptual-learning.md) [~S]
- *Do learners need relevant prior knowledge before they discuss the problem?* [Elaboration interacts with relevant prior knowledge on immediate recall](../claims/elaboration-prior-knowledge-interaction-immediate-recall.md) [~M]
- *Does PBL group work produce collaborative learning, or only divided work?* [About half of students' analysed texts showed co-regulation and co-construction](../claims/half-of-texts-showed-collaborative-learning.md) [~W]
- *For which outcomes: basic knowledge, application and transfer, or professional skills?* [Problem-based learning tends to help students apply and explain knowledge more than lectures do, while its effect on basic knowledge ranges from none or negative to positive across studies](../claims/pbl-null-basic-knowledge-positive-transfer.md) [~M]; a meta-synthesis adds [skill development and student and teacher satisfaction](../claims/pbl-superior-skill-development-satisfaction.md) [+W]
- *Where is the research on PBL thin?* [A review found considerable research on flexible knowledge, problem solving and self-directed learning, little on collaboration and motivation, and minimal outside medical and gifted education](../claims/pbl-evidence-uneven-across-goals.md) [~W]
- *On medical and other health courses, does PBL raise knowledge and theory exam scores over lectures?* [Four meta-analyses, all carried out in China, found PBL more effective than lecture-based learning for knowledge and other skills](../claims/chinese-meta-analyses-favor-pbl.md) [+W]
- *Does PBL raise clinical and practical skill scores over lectures?* [PBL significantly improves clinical skill scores compared with lecture-based learning in medical education](../claims/pbl-improves-clinical-skill-scores-versus-lbl.md) [+W]
- *Do school students taught with PBL score higher on subject tests than students taught conventionally?* [PBL has a high positive effect on science academic achievement compared to traditional instruction (random-effects g = 1.009)](../claims/pbl-high-effect-science-achievement-meta-analysis.md) [+W]
- *Does PBL improve critical thinking more than lectures do?* [PBL intervention has a moderate overall positive effect on critical thinking in higher education (SMD = 0.640, p < 0.001)](../claims/pbl-overall-positive-effect-critical-thinking.md) [+W]
- *Does PBL build learners' self-directed learning more than lectures do?* [A scoping review reports that PBL and active learning support self-directed learning while lectures and tests do not, though evidence is inconsistent](../claims/pbl-promotes-sdl-lectures-deter.md) [+W]
- *Does problem-driven learning raise students' motivation over teacher-centred teaching?* [Student-centered, problem-driven learning has a small, positive, heterogeneous effect on students' motivation compared to teacher-centered instruction (d = 0.498)](../claims/problem-driven-learning-small-positive-effect-motivation.md) [~W]
- *Is what students learn through PBL remembered longer than what they learn from lectures?* [PBL is superior to conventional instruction for long-term retention, according to a meta-synthesis of meta-analyses](../claims/pbl-superior-long-term-retention.md) [+W]
- *Does discussing a problem before reading help learners remember the text?* [Analyzing a problem before reading facilitates subsequent recall of a relevant text for both novices and experts](../claims/problem-analysis-facilitates-text-recall.md) [+W]
- *Does adding PBL sessions to a lecture course raise exam scores over lectures alone?* [PBL+LBL significantly increases knowledge scores compared with LBL alone in Chinese medical education](../claims/pbl-lbl-increases-knowledge-scores-china.md) [+W]
- *Is PBL mixed with lectures better than PBL on its own?* [Combining PBL with lectures has not been shown to work better than PBL alone for medical and nursing students](../claims/pbl-lbl-combination-not-superior-to-exclusive-pbl.md) [~W]
- *Do PBL groups learn more when the tutor is a subject expert or staff member rather than a peer?* [In a re-analysis of PBL tutor-background data, neither a meta-regression nor subgroup comparisons found that tutor expertise predicts student learning](../claims/tutor-background-meta-regression-not-predictive.md) [~M]
- *Does scaffolding built into PBL (software prompts, worksheets) improve learning?* [Computer-based scaffolding improves cognitive outcomes in problem-based learning in STEM education with an overall effect of g = 0.385](../claims/cbs-pbl-stem-overall-effect-g-0-385.md) [+W]
- *Does AI-supported PBL beat lectures, and does the AI add anything to PBL without it?* [AI-powered PBL/CBL outperforms traditional lectures for knowledge acquisition, but shows no significant advantage over AI-free PBL/CBL](../claims/ai-pbl-cbl-knowledge-subgroups.md) [~W]
- *Do medical students learn more from team-based learning than from PBL?* [TBL produces significantly higher theoretical test scores than PBL in medical education (SMD = 0.37)](../claims/tbl-higher-theoretical-test-scores-than-pbl.md) [-W]

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it. Written by sequence_designs.py --patterns where two models agreed on the element; each phase is quoted from this page's sequence. -->
1. **Elicit briefly** (elicit framing): no wiki element named. Present the problem and ask each learner, not only the group, for a first framing of what they know and need to learn, recorded as a learning exposure.
2. **Choose guidance level** (calibrate guidance): no wiki element named. Set the guidance level provisionally, defaulting to explicit content before or alongside the problem for task-specific novices.
3. **Run the problem phase** (facilitated inquiry): [Problem-Based Learning](../elements/problem-based-learning.md). Run the problem with contingent facilitation, increasing support when a learner or group is stuck and reducing it as they progress.
4. **Consolidate** (consolidate): no wiki element named. Teach the canonical idea explicitly, building on and contrasting with the solutions learners produced.
5. **Reobserve individually** (assess individually): no wiki element named. Reobserve each learner on a new problem or changed condition, scored separately for concept, transfer and procedure, revising if the response disagrees.

## Further evidence, not yet read against this model
<!-- Restored 2026-10-01 (maintainer's decision): claims this page cited before the 2026-10-01 rewrite, which kept only claims whose sources it had re-read. Each marker keeps its old direction, capped by the claim's recorded evidence (strength_cap); each label says how far the claim's own entries have been checked against their sources by check_load_bearing.py. None has been re-read for the conditional model above, so treat them as candidates for it, not as part of it. -->
Claims this page cited before it was rewritten as a conditional model. They are evidence about the relationship, but none has yet been re-read against the model above; each says how far its own sources have been checked.

- [Process goals lead to better skill acquisition for novices than outcome goals.](../claims/process-goals-outperform-outcome-goals-for-novices.md) [~M] — read 2026-10-19: the one experiment is high-school writing revision, not problem-based work; it suggests framing a novice's goal for the problem phase as the investigative process rather than the finished solution, but nothing recorded tests that in PBL, so it does not change the model.

- [Students perceived CCS tasks as authentic problems whose answers teachers did not already know (52.2%) versus everyday school (8%)](../claims/ccs-tasks-authentic-teacher-no-answer.md) [+W] — read 2026-10-19: perceived authenticity in a community-science design, descriptive only; it measures no learning, so it does not change the model.
- [Student engagement is higher during PBL than during traditional instruction](../claims/pbl-engagement-higher-than-traditional.md) [+W] — read 2026-10-19: reported second-hand in a scaffolding framework; engagement is not a learning outcome, so it does not change any configuration.
- [PBL offers potential to help students develop flexible understanding and lifelong learning skills](../claims/pbl-potential-flexible-understanding-lifelong-learning.md) [~W] — read 2026-10-19: a review's statement of potential, not a measured effect.
- [Learning through the experience of solving problems can build both content knowledge and thinking strategies](../claims/problem-experience-builds-content-and-thinking-strategies.md) [+W] — read 2026-10-19: the review's theoretical rationale for PBL, not a test of any configuration.

On 2026-10-19 (wave 2) the other twenty-three links the orphan-claim linker had added in a `## Claims` section were read and moved into the model: the evidence-base and outcome claims, staff against peer tutoring, the de Grave et al. (2001) recall trial, pre-test prediction, self-generated learning issues, the productive-failure qualifications (solution rates, the non-STEM replication failure, the piloted problem, the small-group variance study, the second-hand "deeper learning" account), lectures alongside PBL, the discussion-analysis studies, the unanswered conceptual question, group size, online drift, the AI rows and the preparation strategy.

The twelve claims listed here before that wave were read against the model on 2026-10-19 (wave 1) and now sit in it: prior knowledge before discussion (Van Blankenstein et al. 2013), whole and part tasks, the ninth-grade productive-failure experiment, the collaboration-skills and group-products rows ([Murray-Harvey et al. 2013](https://eric.ed.gov/?id=EJ1108330)), the scripted-unit row and the AI and self-paced rows.
- [PBL and conventional instruction produce similar learning outcomes in postgraduate medical education (pooled mean difference 0.13%, 95% CI -6.74 to 7.00)](../claims/pbl-similar-learning-outcomes-pgme.md) [~W] — attached 2026-10-31 from Mensour Emma A et al. (2025), which proposed "PGME programs should consider incorporating PBL into curricula for its satisfaction and behavioural benefits at no detriment to knowledge acquisition"; tests this page's relationship.
- [PBL is associated with improved self-reported behavioural outcomes in PGME residents](../claims/pbl-improves-self-reported-behaviours.md) [+W] — attached 2026-10-31 from Mensour Emma A et al. (2025), which proposed "PGME programs should consider incorporating PBL into curricula for its satisfaction and behavioural benefits at no detriment to knowledge acquisition"; tests this page's relationship.
- [In first-year medical students, PBL showed no significant difference from non-PBL teaching in critical thinking, problem-solving, or self-directed learning](../claims/pbl-null-first-year-medical-students.md) [~W] — attached 2026-10-31 from Ge Wei-Li et al. (2025), which proposed "Introduce organized learning early in the curriculum and gradually expand active, self-directed learning as students master foundational knowledge"; tests this page's relationship.
- [3D-PBL outperformed lecture-based learning on all six measured outcomes in Chinese orthopedic education with high-quality evidence, but ranked first on only two of them](../claims/3d-pbl-most-effective-orthopedic-teaching-china.md) [+W] — attached 2026-10-31 from Gu Peng et al. (2026), which proposed "Educational institutions should adopt 3D-PBL and invest in 3D-technology teacher training, practical teaching platforms, and diversified evaluation"; tests this page's relationship.
- [PBL is more effective for laboratory courses than for theory courses in Chinese undergraduate medical education](../claims/pbl-more-effective-laboratory-than-theory-courses.md) [+W] — attached 2026-11-01 from Zhang Yanqi et al. (2015), which proposed "Apply PBL preferentially in laboratory course settings where small-group work aligns with hands-on assessment".
- [Teachers, school leaders and pupils reported that project-based learning developed oracy, communication, teamwork and research skills, though the trial found no impact on literacy or engagement](../claims/pbl-process-evaluation-skills-benefits.md) [~W] — attached 2026-11-01 from Menzies et al. (2016), which proposed "REAL Projects structure: essential question, academic content, drafts with critique, student-created product, exhibition and authentic audience"; tests this page's relationship.
- [Intermediate Iranian EFL learners taught with authentic problem-based vocabulary tasks scored higher on an immediate vocabulary test than learners taught with conventional input-based tasks](../claims/pbl-tasks-improve-vocabulary-recall-efl.md) [+W] — attached 2026-11-01 from Fateme Shir Mohammadi (2017), which proposed "Authentic problem-based vocabulary task cycle: scenario, group hypothesis, word search, conversation creation, and peer-teacher evaluation"; tests this page's relationship.
- [Intermediate Iranian EFL learners taught with authentic problem-based vocabulary tasks scored higher on a vocabulary test two weeks later than learners taught with conventional input-based tasks](../claims/pbl-tasks-improve-vocabulary-retention-efl.md) [+W] — attached 2026-11-01 from Fateme Shir Mohammadi (2017), which proposed "Authentic problem-based vocabulary task cycle: scenario, group hypothesis, word search, conversation creation, and peer-teacher evaluation"; tests this page's relationship.
- [Problem Based Economics improves students' economics problem-solving skills on open-ended performance tasks (effect size 0.27)](../claims/pbe-improves-performance-task-skills.md) [+W] — attached 2026-11-02 from Finkelstein et al. (2011), which proposed "Problem Based Economics unit structure: seven interrelated problem-solving phases with a facilitative teacher"; tests this page's relationship.
- [A 10th-grade chemistry class taught mixtures with problem-based learning scored higher on the achievement test than a class taught by teacher-centered traditional instruction](../claims/pbl-beats-traditional-mixtures-achievement.md) [+W] — attached 2026-11-02 from Musa Üce (2016), which proposed "PBL unit pattern: real-life ill-structured problem case driving group investigation and laboratory work"; tests this page's relationship.
- [Iranian intermediate EFL learners taught with tutored problem-based tasks scored higher on a speaking test than learners taught with objective-based tasks](../claims/pbl-cognition-tasks-increase-speaking-proficiency.md) [+W] — attached 2026-11-02 from Loghman Ansarian et al. (2016), which proposed "PBL tutorial cycle: minimal-information problem presentation, learner questioning, and reflection at completion".
- [Senior secondary students taught Further Mathematics with problem-based learning scored significantly higher on a post-test teacher-made test than students taught with the traditional method](../claims/pbl-beats-traditional-method-tmt-further-mathematics.md) [+W] — attached 2026-11-02 from Alfred Olufemi Fatade et al. (2013), which proposed "Adopt problem-based learning as an alternative instructional strategy to the traditional method in Further Mathematics classrooms and integrate its philosophy into pre-service teacher preparation"; tests this page's relationship.
- [Senior secondary students taught Further Mathematics with problem-based learning scored significantly higher on a post-test researcher-designed higher-order test than students taught with the traditional method](../claims/pbl-beats-traditional-method-rdt-further-mathematics.md) [+W] — attached 2026-11-02 from Alfred Olufemi Fatade et al. (2013), which proposed "Adopt problem-based learning as an alternative instructional strategy to the traditional method in Further Mathematics classrooms and integrate its philosophy into pre-service teacher preparation"; tests this page's relationship.
- [Instructional strategy has a statistically significant main effect on senior secondary students' achievement in algebra, with a large partial eta squared of .136](../claims/treatment-main-effect-algebra-achievement.md) [+W] — attached 2026-11-02 from Ojaleye et al. (2018), which proposed "Integrate the philosophy of problem-based and blended learning into preservice teacher curricula in Nigeria"; tests this page's relationship.
- [Pre-service teachers in PBL groups achieve significantly higher post-test scores than those in lecture-based computer course groups](../claims/pbl-higher-achievement-than-lbcc-pre-service-teachers.md) [+M] — attached 2026-11-03 from Akın Efendioglu (2015), which proposed "Use PBL instead of lecture-based instruction in computer courses for pre-service teachers to promote active participation and meaningful learning"; tests this page's relationship.
- [In interviews, PBL pre-service teachers described their learning as deep, meaningful and permanent, while most lecture-based course peers described superficial learning](../claims/pbl-deep-learning-vs-lbcc-superficial.md) [+W] — attached 2026-11-03 from Akın Efendioglu (2015), which proposed "Use PBL instead of lecture-based instruction in computer courses for pre-service teachers to promote active participation and meaningful learning"; tests this page's relationship.
- [Grades on non-linear PBL assessments did not differ significantly from grades on essays or oral presentations, and were lower than grades on online quizzes](../claims/non-linear-pbl-grades-comparable-to-essays-and-oral-presentations.md) [~W] — attached 2026-11-04 from Francis WR et al. (2026), which proposed "Individualized PBL assessments address grading and communication challenges of group-based PBL".
- [The study identifies well-structured project design, adequate teacher support, and cultivated self-directed learning awareness as core elements for effective PBL implementation](../claims/pbl-core-elements-postgraduate-implementation.md) [+W] — attached 2026-11-05 from Wang Sixue et al. (2026), which proposed "Design PBL projects aligned with clarified learning objectives and intentionally structure them for individual or collaborative learning, with focused teacher guidance and broad assessment"; tests this page's relationship.
- [PBL is associated with higher theoretical examination scores, including pathophysiology, diagnostic interpretation, and treatment principle sub-domains, in esophageal cancer teaching](../claims/pbl-theoretical-knowledge-esophageal-cancer.md) [+W] — attached 2026-11-05 from Zhao L et al. (2026), which proposed "Integrate structured PBL with authentic cases and facilitator guidance into competency-based teaching for complex oncologic diseases"; tests this page's relationship.
- [PBL interns report higher self-efficacy, instructional satisfaction, and perceived critical-thinking improvement than lecture-taught interns](../claims/pbl-self-evaluated-learning-gains-esophageal.md) [+W] — attached 2026-11-05 from Zhao L et al. (2026), which proposed "Integrate structured PBL with authentic cases and facilitator guidance into competency-based teaching for complex oncologic diseases".
- [PBL combined with 3D-VRT produced higher written examination scores than traditional teaching in trauma orthopaedics education](../claims/pbl-3d-vrt-higher-written-exam-scores-trauma-orthopaedics.md) [~W] — attached 2026-11-05 from Xue Gang et al. (2025), which proposed "Integrate 3D visualization reconstruction technology into PBL clinical teaching to improve performance, critical thinking, and satisfaction".
- [PBL combined with 3D-VRT produced higher critical thinking disposition scores across all seven dimensions than traditional teaching](../claims/pbl-3d-vrt-critical-thinking-all-seven-dimensions.md) [~W] — attached 2026-11-05 from Xue Gang et al. (2025), which proposed "Integrate 3D visualization reconstruction technology into PBL clinical teaching to improve performance, critical thinking, and satisfaction".
- [PBL combined with 3D-VRT produced higher overall teaching satisfaction than traditional teaching across all six questionnaire components](../claims/pbl-3d-vrt-higher-teaching-satisfaction.md) [~W] — attached 2026-11-05 from Xue Gang et al. (2025), which proposed "Integrate 3D visualization reconstruction technology into PBL clinical teaching to improve performance, critical thinking, and satisfaction".
- [Nursing interns randomised to PBL combined with comparative nursing rounds scored higher on a health education ability questionnaire than traditionally taught interns (P = 0.003)](../claims/pbl-higher-health-education-ability-nursing-interns.md) [+W] — attached 2026-11-06 from Xue Huarong et al. (2025), which proposed "PBL combined with comparative nursing rounds: a four-stage clinical teaching pattern"; tests this page's relationship.
- [Nursing interns randomised to PBL combined with comparative nursing rounds scored higher on post-test assessments than interns taught with lectures (80.4 vs 77.4 out of 100, P = 0.006)](../claims/pbl-higher-post-test-assessment-scores-nursing-interns.md) [+W] — attached 2026-11-06 from Xue Huarong et al. (2025), which proposed "PBL combined with comparative nursing rounds: a four-stage clinical teaching pattern"; tests this page's relationship.
- [ChatGPT-guided PBL residents scored significantly higher on a nephrology theoretical exam than traditionally taught residents](../claims/chatgpt-pbl-higher-theoretical-exam-nephrology.md) [+W] — attached 2026-11-06 from Tong Xiaoya et al. (2025), which proposed "ChatGPT-guided PBL session structure: AI-assisted pre-class self-directed learning followed by instructor-facilitated in-class discussion"; tests this page's relationship.
- [ChatGPT-guided PBL residents scored significantly higher on the clinical practice assessment than traditionally taught residents](../claims/chatgpt-pbl-higher-clinical-practice-score.md) [+W] — attached 2026-11-06 from Tong Xiaoya et al. (2025), which proposed "ChatGPT-guided PBL session structure: AI-assisted pre-class self-directed learning followed by instructor-facilitated in-class discussion"; tests this page's relationship.
- [During a cardiac surgery internship, a class taught with PBL plus Tencent Conference rated its participation, teacher-student interaction and understanding higher than a class taught traditionally, with no difference in concentration](../claims/pbl-online-during-internship-engagement.md) [+W] — attached 2026-11-07 from Chen Xiuwen et al. (2024), which proposed "A PBL-online cardiac surgery internship course structure: pre-formed groups, pre-internship case discussion without the teacher, then a Tencent Conference group discussion with instructor summary and feedback"; tests this page's relationship.
- [After a cardiac surgery internship, a class taught with PBL plus Tencent Conference rated its mastery of history taking and ancillary tests higher than a class taught traditionally, with no difference on overall satisfaction or the other mastery items](../claims/pbl-online-post-internship-skills.md) [+W] — attached 2026-11-07 from Chen Xiuwen et al. (2024), which proposed "A PBL-online cardiac surgery internship course structure: pre-formed groups, pre-internship case discussion without the teacher, then a Tencent Conference group discussion with instructor summary and feedback"; tests this page's relationship.
- [The information-processing model of PBL assumes generalized problem-solving skills, but problem-solving skills are context-bound, isolating education from context.](../claims/pbl-information-processing-generalized-skills-context-bound.md) [+M] — attached 2026-11-08 from Noordegraaf-Eelens et al. (2019), which proposed "Make context-specific skills more prominent in PBL to counter the critique of generalized skills".
- [Anesthesia residents' self-reported self-confidence for managing OR circulation, CVC, and pain-complication emergencies rose from pre-test to post-test after PBL training, in one uncontrolled pre-post study](../claims/pbl-alsop-improved-resident-self-confidence.md) [+W] — attached 2026-11-09 from Komasawa Nobuyasu et al. (2018), which proposed "Use PBL scenario discussion as a resource-light alternative to manikin simulation when training larger groups of experienced residents".
- [PBL students score higher than LBL students on concept relationships, hierarchy levels, and cross linkages in concept maps](../claims/pbl-higher-concept-map-structure-scores.md) [+W] — attached 2026-11-09 from Hung Chia-Hui (2015), which proposed "Four-feature PBL case scenario design: motivation, prior-knowledge connection, problem space, and affective linkage"; tests this page's relationship.
- [Nursing students taught with problem-based learning scored slightly higher in critical thinking than students taught by lecture in a pooled analysis of mostly non-equivalent control-group studies (ES=0.29)](../claims/pbl-improves-nursing-critical-thinking-small-effect.md) [+W] — attached 2026-12-02 from Song et al. (2020), which proposed "Apply PBL even in short 4–5 week formats to raise nursing students' critical thinking, since short applications can still be effective."; tests this page's relationship.
- [High school biology students in a class taught with problem-based learning gained more on a lateral thinking test than students in a conventionally taught class](../claims/pbl-higher-lateral-thinking-gains-biology.md) [+W] — attached 2026-12-02 from Mustofa et al. (2020), which proposed "Seven-step PBL session syntax"; tests this page's relationship.
- [Explanatory writing scores rose with statistically significant pretest-to-posttest differences within both the GIL and PBL groups in a pre-post study](../claims/gil-pbl-prepost-significant-improvement-explanatory-writing.md) [+W] — attached 2026-12-02 from Palupi et al. (2020), which proposed "Use problem formulation as the shared learning framework to build cognitive skills through collaborative teamwork".
- [Eighth-grade students taught mathematics with the PBL model using PMR achieved significantly higher mathematics achievement than students taught with the direct learning model](../claims/pbl-pmr-higher-math-achievement-than-direct-model.md) [+W] — attached 2026-12-04 from Ndia et al. (2020), which proposed "Use the PBL model with a Realistic Mathematics Approach to improve student mathematics achievement, considering students' intelligence characteristics when choosing the learning model"; tests this page's relationship.
- [Students with spatial intelligence taught with the PBL model achieved significantly higher mathematics achievement than those taught with the direct learning model](../claims/spatial-intelligence-pbl-beats-direct.md) [+W] — attached 2026-12-04 from Ndia et al. (2020), which proposed "Use the PBL model with a Realistic Mathematics Approach to improve student mathematics achievement, considering students' intelligence characteristics when choosing the learning model"; tests this page's relationship.
- [Students with mathematical logic intelligence taught with the PBL model achieved significantly higher mathematics achievement than those taught with the direct learning model](../claims/logic-intelligence-pbl-beats-direct.md) [+W] — attached 2026-12-04 from Ndia et al. (2020), which proposed "Use the PBL model with a Realistic Mathematics Approach to improve student mathematics achievement, considering students' intelligence characteristics when choosing the learning model"; tests this page's relationship.
- [Tutor satisfaction with PBL is more neutral or unfavorable than student satisfaction](../claims/pbl-tutor-satisfaction-neutral-unfavorable.md) [~W] — attached 2026-12-10 from Joan Carles Trullàs et al. (2022), which proposed "Implement PBL with small groups, realistic case scenarios and well-managed group dynamics, supported by tutor training and administrative support".
- [Nursing students randomised to a structured online PBL intervention reported better self-directed learning readiness and problem-solving than waitlist controls at week 8, on all SDLRS and PSI subscales](../claims/online-pbl-intervention-improves-sdl-week8.md) [+W] — attached 2026-12-10 from Florence M. F. Wong et al. (2022), which proposed "Structured online PBL guideline for small group learning with fragmented case scenarios, explicit rules, and tutor facilitation"; tests this page's relationship.
- [Online PBL students reported a stronger sense of class learning than traditional online students](../claims/online-pbl-learning-subscale-higher.md) [+M] — attached 2026-12-10 from Xunqian Liu et al. (2022), which proposed "Online PBL group projects as a social structure for isolated online learners"; tests this page's relationship.
- [Students in a problem-based learning class showed higher academic achievement in a postgraduate research methods course than students in a lecture-based learning class](../claims/pbl-higher-achievement-research-methods-quasiexperiment.md) [+W] — attached 2026-12-11 from Kaeedi et al. (2023), which proposed "Teach postgraduate research methods through problem-based learning rather than lecture-based instruction"; tests this page's relationship.
- [In interviews, students said PBL gave them deeper and more meaningful learning, more specialty knowledge, and more enjoyable and active learning](../claims/pbl-deeper-meaningful-enjoyable-learning-interviews.md) [+W] — attached 2026-12-11 from Kaeedi et al. (2023), which proposed "Teach postgraduate research methods through problem-based learning rather than lecture-based instruction".
- [In interviews, students said PBL gave them skills for their thesis projects, more autonomy and independence, and more respect and status](../claims/pbl-thesis-skills-autonomy-dignity-interviews.md) [+W] — attached 2026-12-11 from Kaeedi et al. (2023), which proposed "Teach postgraduate research methods through problem-based learning rather than lecture-based instruction".
- [Students in a 15-week PBL geometry course rated their problem-solving gains significantly higher than students given traditional instruction](../claims/pbl-improves-problem-solving-geometric-construction.md) [+W] — attached 2026-12-11 from Tursynkulova E et al. (2023), which proposed "Four-stage PBL cycle for geometric construction problems: problem identification, research and analysis, problem-solving, reflection and evaluation"; tests this page's relationship.
- [Students in a 15-week PBL geometry course rated their creativity gains significantly higher than students given traditional instruction](../claims/pbl-improves-creativity-geometric-construction.md) [+W] — attached 2026-12-11 from Tursynkulova E et al. (2023), which proposed "Four-stage PBL cycle for geometric construction problems: problem identification, research and analysis, problem-solving, reflection and evaluation".
- [PBL students gained more from pre- to post-test in conceptual understanding and problem-solving than lecture-taught controls (19.9 versus 6.6 points)](../claims/pbl-physics-large-gains-conceptual-problem-solving.md) [+W] — attached 2026-12-12 from Wang C et al. (2025), which proposed "Four course design principles for PBL in university physics: realism and relevance, alignment with curriculum standards, operability and focus, and a supportive environment"; tests this page's relationship.
- [PBL empowers learners to conduct research, integrate theory and practice, and apply knowledge and skills to a defined problem](../claims/pbl-empowers-research-theory-practice-integration.md) [+W] — attached 2026-12-14 from John R. Savery (2006), which proposed "PBL organized around developing a viable solution to a defined problem".
- [In rubber dam isolation, improved PBL beat conventional PBL on overall performance and interpersonal skills, but not on operational capability](../claims/improved-pbl-rdi-interpersonal-advantages.md) [~M] — attached 2026-12-17 from Jiang Wen et al. (2026), which proposed "Improved PBL four-phase model integrating collaborative inquiry, instructor-guided synthesis, discussion, and immediate supervised clinical practice"; tests this page's relationship.
- [PBL supported by QR codes raised sixth-graders' intellectual over-excitability on a situational test and a teacher observation card](../claims/pbl-qr-codes-raised-intellectual-over-excitability.md) [+W] — attached 2026-12-23 from Daha (2025), which proposed "Design learning situations around real problems supported by stimulating technological tools to activate over-excitability and creativity"; tests this page's relationship.
- [Students taught with QR-supported PBL produced higher expert-rated creative performance on an individual task](../claims/pbl-qr-codes-raised-creative-performance.md) [+W] — attached 2026-12-23 from Daha (2025), which proposed "Design learning situations around real problems supported by stimulating technological tools to activate over-excitability and creativity"; tests this page's relationship.
- [Among future special educators, more participation in problem-based learning and pedagogical simulations best predicted self-rated competence gains, while participation in mobile learning was not a significant predictor](../claims/regression-format-contributions-competence.md) [+W] — attached 2026-12-23 from Toktarbekova K et al. (2026), which proposed "Systematically include problem-based and simulation-based active learning methods in special education teacher preparation programs".
- [GeoGebra-supported problem-based learning leads to higher 3D geometry post-test scores than lecture-based teaching among in-service primary mathematics teachers at one Ugandan college](../claims/geogebra-pbl-inservice-primary-teachers-3d-geometry-uganda.md) [+W] — attached 2026-12-23 from Kirabo E et al. (2025), which proposed "GeoGebra-supported problem-based lesson sequence for 3D geometry"; tests this page's relationship.
- [Observed GeoGebra-supported problem-based geometry lessons show teachers questioning one another and testing shapes, while the lecture group follows explanations and seatwork](../claims/geogebra-pbl-lessons-observed-interaction-3d-geometry.md) [+W] — attached 2026-12-23 from Kirabo E et al. (2025), which proposed "GeoGebra-supported problem-based lesson sequence for 3D geometry".
- [Vocational students rate their positive psychological qualities higher after a term phase of well-being-oriented problem-based learning than after traditional teaching](../claims/perma-pbl-vs-traditional-self-rated-positive-psychological-qualities.md) [+W] — attached 2026-12-23 from Yiming Lu et al. (2025), which proposed "Problem-based learning built around the PERMA well-being elements".
- [Vocational students report higher interest, motivation and learning attitude in Mechanical Drawing after well-being-oriented problem-based learning than after traditional teaching](../claims/perma-pbl-vs-traditional-self-rated-learning-interest-motivation.md) [+W] — attached 2026-12-23 from Yiming Lu et al. (2025), which proposed "Problem-based learning built around the PERMA well-being elements"; tests this page's relationship.
- [Self-rated course comprehension and professional literacy do not differ significantly between well-being-oriented problem-based learning and traditional teaching at mid-course](../claims/perma-pbl-vs-traditional-course-comprehension-no-difference.md) [~W] — attached 2026-12-23 from Yiming Lu et al. (2025), which proposed "Problem-based learning built around the PERMA well-being elements"; tests this page's relationship.
- [Novice engineering students rated their mental effort significantly higher with problem-based learning than with example-based learning](../claims/pbl-higher-cognitive-load-than-ebl.md) [~W] — attached 2026-12-24 from Lai Chee Sern et al. (2015), which proposed "Problem-based learning operationalised as five processes from problem identification to solution evaluation".

## Illustrative design instance and observation record

*Illustration only, invented, not a tested lesson.* An adult evening class in community health is given a problem: a neighbourhood's clinic reports rising missed appointments. The designer's objective is that learners can explain and apply a model of barriers to access; one learner says she wants to be able to argue for a change at her own workplace. Agree that both an individual explanation of the model and a defensible proposal matter. Ask each learner for a first framing; note that most list causes from experience but none names a structural barrier. Give a short resource on the model, let groups generate competing explanations, then teach the model explicitly against their explanations. Assess individually with a changed case a week later, separately for explanation and proposal.

Record: **problem and its framing → each learner's first response → resources, guidance and facilitation actually given, with timing → solutions generated → candidate interpretations and confidence basis → distinguishing probe → consolidation delivered → individual next observation at the stated horizon**. Preserve the learner's stated purpose and any change in it. An agent may summarize this record but must not fabricate missing inputs or assign numerical state probabilities without a calibrated model.

## Elements and limits

[Problem-based learning](../elements/problem-based-learning.md), [problem scenario](../elements/problem-scenario.md), [solution development](../elements/solution-development.md), [invention](../elements/invention.md), [scaffolding](../elements/scaffolding.md), [case-based learning](../elements/case-based-learning.md), [group roles](../elements/group-roles.md), [feedback](../elements/feedback.md) and [reflection](../elements/reflection.md).

This pattern is scoped to problem-centred units in which an explicit consolidation of target content is planned. Fully self-directed inquiry with no consolidation, assessment of whole PBL curricula, and learner groups below the ages in the evidence need distinct configurations and evidence. The wiki records no direct comparison of whole PBL curricula with conventional instruction, and the diagnostic branches above remain to be tested with actual learners.

## Claims

- [Self-rated prior knowledge correlates negatively with delayed ICL and ECL ratings and positively with delayed GCL ratings, consistent with meta-analytic findings](../claims/prior-knowledge-correlates-with-load-types.md) [~W]
- [Creating products as part of problem-driven learning does not change its effect on motivation](../claims/product-creation-no-motivation-difference.md) [~W]
- [Computer-based scaffolding improves cognitive outcomes in problem-based learning in STEM education with an overall effect of g = 0.385](../claims/cbs-pbl-stem-overall-effect-g-0-385.md) [+W]
- [Scaffolding effects in PBL are higher in Engineering, Technology, and Mathematics than in Science, and relatively low in integrated STEM education](../claims/discipline-moderator-scaffolding-effects-bma.md) [~W]
- [PS-DI learners consulted the reference book on supplier selection procedure far more often than DI-PS learners (d = .83)](../claims/ps-di-more-reference-book-use.md) [~W]
- [PS-DI learners reported higher intrinsic in-scenario cognitive load during problem solving (d = .53)](../claims/ps-di-higher-intrinsic-in-scenario-cognitive-load.md) [~W]
- [PBL effect sizes on science achievement do not differ significantly across physics, chemistry, and biology](../claims/pbl-effect-similar-across-science-subjects.md) [~W]
- [PBL effect sizes on science achievement do not differ significantly across educational levels](../claims/pbl-effect-similar-across-educational-levels.md) [~W]
- [PBL effect sizes on science achievement do not differ significantly between studies conducted in Turkey and abroad](../claims/pbl-effect-similar-national-vs-international.md) [~W]
- [Grade level (JHS vs SHS) does not significantly moderate PBL’s effect on science achievement, though the SHS effect size is descriptively larger](../claims/pbl-grade-level-moderator-no-significant-difference.md) [~W]
- [Effect sizes of PBL on science achievement differ significantly by publication type, with no gain shown in the two conference papers](../claims/pbl-effect-differs-by-publication-type.md) [~W]
- [Scientific discipline does not significantly moderate PBL’s effect on secondary science achievement](../claims/pbl-discipline-moderator-no-significant-difference.md) [~W]
- [STEM education with 7E instruction, flipped learning, problem-based learning or technology-enhanced learning showed no significant effect on learning achievement](../claims/seitla-nonsignificant-approaches.md) [-W]
- [Secondary students taught with PBL score higher in science achievement than conventionally taught students (pooled ES = .871, from quasi-experiments)](../claims/pbl-large-positive-effect-secondary-science-achievement.md) [+W]
- [3D + PBL improves passing rate of exams in orthopedic education](../claims/3d-pbl-improves-exam-passing-rate.md) [~W]
- [3D + PBL improves excellent theoretical grades in orthopedic education](../claims/3d-pbl-improves-excellent-theoretical-grades.md) [~W]
- [In one study of 18 postgraduate dental students, students reported greater engagement and understanding with problem-based learning in orthodontic training](../claims/problem-based-learning-enhances-orthodontic-engagement.md) [+W]
- [Cluster analysis identifies PBL + WeChat, TBL and CBL + WeChat as most promising for theoretical and practical performance with low dissatisfaction](../claims/cluster-analysis-pbl-wechat-tbl-cbl-wechat-most-promising.md) [+W]
- [3D-PBL showed the greatest improvement in self-directed learning ability versus lecture-based learning, rated high-quality evidence](../claims/3d-pbl-greatest-self-directed-learning-gains.md) [+W]
- [AI-powered PBL/CBL shows favourable but heterogeneous effects on clinical reasoning capability that could not be statistically pooled](../claims/ai-pbl-cbl-clinical-reasoning.md) [~W]
- [AI-powered PBL/CBL significantly improves students' knowledge acquisition compared with PBL/CBL without AI or traditional lectures](../claims/ai-pbl-cbl-improves-knowledge-acquisition.md) [~W]
- [3D-supported problem-based learning improved communication skills more than lectures in two meta-analyses of orthopaedic teaching, with the evidence rated high quality in one and very low in the other](../claims/3d-pbl-greatest-communication-skills-gains.md) [+W]
- [Evidence for AI-powered PBL/CBL is limited: six RCTs, all with some concerns about risk of bias, and insufficient evidence of long-term effectiveness](../claims/ai-pbl-cbl-evidence-limitations.md) [~W]
- [Pooled PBL-CBL versus LBL estimates for theoretical and practical scores show high heterogeneity and publication bias but remain robust in sensitivity and trim-and-fill analyses](../claims/pbl-cbl-meta-heterogeneity-publication-bias.md) [~W]
- [Subgroup results: CBL ranks best for clinical curricula and across educational backgrounds, while PBL ranks best for basic courses, developing countries, and operational skills](../claims/nma-subgroup-cbl-clinical-pbl-basic.md) [~W]
- [In one 2024 article on pharmacy students, the problem-based learning group scored higher on the final exam than the lecture group in its trial, but its meta-analysis found no significant final-exam difference](../claims/pbl-final-exam-rct-vs-meta-analysis-discrepancy.md) [~W]
- [PBL students reported significantly higher satisfaction and interest in the course than LBL students](../claims/pbl-higher-satisfaction-interest.md) [+W]
- [PBL-CBL produces significantly higher practical skills scores than LBL in orthopedic education](../claims/pbl-cbl-higher-practical-skills-orthopedics.md) [+W]
- [More PBL than LBL students report satisfaction with improved thinking ability (RR = 1.42)](../claims/pbl-satisfaction-thinking-ability.md) [+W]
- [For practical skills examination scores in TACE teaching, PBL combined with TBL ranked best, followed by PBL alone, with PBL plus TBL tested in only one study](../claims/pbl-tbl-best-practical-skills-scores-tace.md) [~W]
- [More PBL than LBL students report satisfaction with improved self-study ability (RR = 1.44)](../claims/pbl-satisfaction-self-study-ability.md) [+W]
- [For questionnaire-rated learning interest and efficiency in TACE teaching, PBL combined with TBL ranked best, followed by PBL combined with CBL, with PBL plus TBL tested in only one study](../claims/pbl-tbl-best-learning-interest-efficiency-tace.md) [~W]
- [SBL is the highest-ranked strategy for medical students' satisfaction, significantly exceeding PBL and TBL as well as LBL](../claims/sbl-highest-ranked-student-satisfaction-nma.md) [-W]
- [After removing five outlying studies identified by Galbraith plot, the PBL advantage persisted with low heterogeneity (Hedges' g = 0.592, I2 = 26.807%)](../claims/pbl-advantage-persists-after-galbraith-removal.md) [+M]
- [In the clinical medicine subgroup, PBL students' total examination scores were significantly higher than controls (Hedges' g = 2.086)](../claims/pbl-clinical-medicine-subgroup-scores.md) [+W]
- [Medical cell biology students taught with PBL scored higher on comprehensive questions than students taught with lectures (pooled SMD 0.53, 3 studies)](../claims/pbl-comprehensive-question-scores-smd-053.md) [+W]
- [In the five-year school system subgroup, PBL students' total examination scores were significantly higher than controls (Hedges' g = 1.571)](../claims/pbl-five-year-system-subgroup-scores.md) [~W]
- [Pooled PBL-vs-LBL effects show strong heterogeneity (I2 = 89.7%) attributed to different teachers, similar or same examination papers, and student groups over 100](../claims/heterogeneity-sources-pbl-cell-biology-meta-analysis.md) [~W]
- [PBL significantly increases clinical operation scores compared with traditional teaching in Chinese gynecology and obstetrics education (SMD 1.15)](../claims/pbl-increases-clinical-operation-scores-china-obgyn.md) [+W]
- [Students report higher teaching interest and satisfaction in PBL than in traditional teaching in orthopaedics education](../claims/pbl-higher-interest-satisfaction-orthopaedics.md) [+W]
- [PBL significantly increases theoretical knowledge scores compared with traditional teaching in Chinese gynecology and obstetrics education (SMD 3.17)](../claims/pbl-increases-theoretical-knowledge-scores-china-obgyn.md) [+W]
- [PBL teaching yields higher total scores than traditional teaching in orthopaedics education](../claims/pbl-higher-total-scores-orthopaedics.md) [+W]
- [Removing 5 heterogeneous studies leaves the PBL advantage intact (SMD 0.79) with reduced heterogeneity, and the Liu et al study most affects stability](../claims/sensitivity-analysis-pbl-pooled-smd-stable.md) [~M]
- [PBL shows no statistically significant advantage over conventional learning for critical thinking/knowledge in first-year medical students (p = 0.29)](../claims/pbl-no-significant-critical-thinking-first-year.md) [-W]
- [PBL shows no statistically significant advantage for self-directed learning in first-year students (p = 0.34), with the pooled fixed-effect estimate inclined toward the conventional method](../claims/pbl-no-advantage-self-directed-learning.md) [-W]
- [PBL-based teaching shows no advantage over LBL on operational skills in diagnostic imaging](../claims/pbl-no-advantage-diagnostic-imaging-skills.md) [~W]
- [Student satisfaction does not differ between PBL and LBL (pooled RR 1.18, CI crossing 1)](../claims/pbl-lbl-satisfaction-no-difference.md) [-W]
- [Subgroup analyses by intervention duration and region reduce heterogeneity only for interventions longer than six months and Western countries, without significant PBL differences in any subgroup](../claims/pbl-subgroup-duration-region-heterogeneity.md) [~W]
- [Applying PBL widely in Chinese pediatric medical education is constrained by time demands, student knowledge-structure difficulties, and faculty and financial resources](../claims/pbl-adoption-barriers-chinese-pediatric-education.md) [~W]
- [Chinese radiology students taught with PBL score higher on theoretical knowledge tests than traditionally taught students (pooled SMD = 1.20, non-randomised studies)](../claims/pbl-higher-theoretical-scores-chinese-radiology.md) [+W]
- [PBL significantly increases case analysis scores compared with LBL in Chinese pediatric medical education (SMD 1.54)](../claims/pbl-increases-case-analysis-scores-pediatric-china.md) [~W]
- [Chinese radiology students taught with PBL score higher on film-reading skill tests than traditionally taught students (pooled SMD = 2.10, non-randomised studies)](../claims/pbl-higher-skill-scores-chinese-radiology.md) [~W]
- [Evidence for PBL's DREEM advantage comes from six small Chinese RCTs with randomization and blinding weaknesses](../claims/pbl-dreem-evidence-limited-chinese-rcts.md) [~W]
- [PBL is associated with higher student ratings of the medical educational environment (DREEM) than LBL across six Chinese trials, three of them not properly randomised](../claims/pbl-higher-dreem-than-lbl.md) [~W]
- [PBL significantly increases theoretical knowledge scores compared with LBL in Chinese pediatric medical education (SMD 1.16)](../claims/pbl-increases-theoretical-knowledge-scores-pediatric-china.md) [~W]
- [PBL significantly increases skill scores compared with LBL in Chinese pediatric medical education (SMD 1.56)](../claims/pbl-increases-skill-scores-pediatric-china.md) [+W]
- [Included RCT evidence is of generally low methodologic quality with high heterogeneity, limiting confidence in the PBL advantage](../claims/pbl-pediatric-rct-evidence-low-quality-heterogeneous.md) [-W]
- [Students rate teaching as satisfactory more often under PBL+LBL than LBL, with no significant differences for ordinary or poor ratings](../claims/pbl-lbl-higher-teaching-satisfaction.md) [~W]
- [Questionnaire surveys in most included studies indicate positive PBL effects on learning interest, scope of knowledge, team spirit, and oral expression](../claims/pbl-questionnaire-positive-outcomes-radiology.md) [+W]
- [Hybrid PBL+LBL pedagogy yields significantly higher comprehensive ability scores than LBL alone](../claims/pbl-lbl-hybrid-better-comprehensive-ability.md) [~W]
- [Hybrid PBL+LBL pedagogy yields significantly better medical record writing assessment scores than LBL alone](../claims/pbl-lbl-hybrid-better-record-writing-scores.md) [~W]
- [PBL improves knowledge scores in Chinese physical diagnostics education compared with traditional teaching (SMD = 0.76)](../claims/pbl-knowledge-scores-chinese-physical-diagnostics-meta-analysis.md) [+W]
- [PBL advantage on knowledge scores holds in the five-year school-system subgroup (SMD = 0.90)](../claims/pbl-knowledge-five-year-system-subgroup.md) [~W]
- [PBL advantage on skill scores holds in the five-year school-system subgroup (SMD = 1.08)](../claims/pbl-skill-five-year-system-subgroup.md) [+W]
- [PBL yields higher course examination excellence rates than LBL in introductory Chinese undergraduate medical courses](../claims/pbl-higher-excellence-rates-chinese-medical-courses.md) [+W]
- [PBL yields higher course examination pass rates than LBL in introductory Chinese undergraduate medical courses](../claims/pbl-higher-pass-rates-chinese-medical-courses.md) [+W]
- [PBL improves skill scores in Chinese physical diagnostics education compared with traditional teaching (SMD = 1.46)](../claims/pbl-skill-scores-chinese-physical-diagnostics-meta-analysis.md) [+W]
- [PBL+LBL combination does not produce a significantly higher pass rate than LBL alone](../claims/pbl-lbl-combination-no-significant-pass-rate-gain.md) [-W]
- [Combining PBL with lectures has not been shown to work better than PBL alone for medical and nursing students](../claims/pbl-lbl-combination-not-superior-to-exclusive-pbl.md) [~W]
- [Virtual problem-based learning was equally as effective as text-based PBL for enhancing student learning and learning environment](../claims/vpbl-equally-effective-as-text-based-pbl.md) [~W]
- [Excellence rates exceeded lecture-based learning by more with PBL alone (RR = 2.02) than with PBL+LBL (RR = 1.57) in Chinese medical courses, but the difference was not significant](../claims/pbl-alone-higher-excellence-than-pbl-lbl-combination.md) [~W]
- [The authors interpret the PBL group's better retention of later-module (harder) items as evidence that authentic learning environments aid difficult vocabulary](../claims/pbl-authentic-environment-difficult-words-interpretation.md) [+W]
- [The PBL advantage over the conventional method held for modules with more adjectives but not for the noun-heavy modules 3 and 5 on recall](../claims/pbl-recall-advantage-moderated-by-word-class.md) [~W]
- [Both the VM-enriched ePBL group and the traditional PBL group showed statistically significant achievement gains from pre-test to post-test](../claims/both-pbl-groups-significant-achievement-gains.md) [+W]
- [PBE-trained teachers report significantly higher satisfaction with teaching materials and methods than control teachers (effect size 1.09)](../claims/pbe-teachers-more-satisfied-materials-methods.md) [~W]
- [One of three teachers perceived the Teach-First Approach as more focused and a more efficient approach to learning](../claims/teach-first-focused-efficient.md) [-W]
- [A pharmacy PBL course study cites a meta-analysis in which PBL students performed better on midterm (OR = 1.46) and final examinations (OR = 1.60) than traditional-learning students, with no difference in subjective evaluations](../claims/meta-analysis-pbl-pharmacy-exam-performance-advantage.md) [+W]
- [Both blended learning and problem-based learning produced significantly higher algebra achievement than traditional lecture method, while BL and PBL did not differ significantly](../claims/bl-pbl-outperform-tlm-algebra.md) [+W]
- [PBL pre-service teachers reported being open to new ideas, handling problems from different angles and imagining various solutions, which the author links to small-group work](../claims/pbl-small-group-creativity.md) [+W]
- [In interviews, PBL pre-service teachers cited more self-confidence, self-efficacy and intrinsic motivation, while lecture-based course peers cited feeling inadequate and ineffective](../claims/pbl-affective-attainments-motivation.md) [+W]
- [PBL group pre-service teachers report challenging, creative, cognitive, affective, and group-related positive learning keys](../claims/pbl-positive-learning-keys-qualitative.md) [+W]
- [Among surveyed students, PBL students moderately out-performed non-PBL students on grade A achievement (chi-square p=0.065)](../claims/pbl-grade-a-chi-square-surveyed.md) [~W]
- [PBL scored lower than non-PBL on stimulating students to carry on learning, though not statistically significantly](../claims/pbl-lower-stimulated-carry-on-learning-null.md) [-W]
- [Three studies in a 20-article review reported higher achievement with problem-based learning, guided inquiry or cooperative learning than with traditional teaching or control groups](../claims/student-centred-methods-outperform-teacher-centred.md) [+W]
- [PBL participants used the synthesizing-subject-matter and searching-for-supporting-details strategies significantly better than non-PBL participants](../claims/pbl-improves-subm-sdet-strategies.md) [+W]
- [PBL participants reported spending significantly more weekly time reading English texts than non-PBL participants during the treatment](../claims/pbl-increases-out-of-class-reading-time.md) [~W]
- [Replacing Problem-Based Learning with Team-Based Learning in a large medical programme reduced weekly staff facilitator hours by 63% and room bookings by 84% while maintaining high student satisfaction.](../claims/tbl-reduces-staff-and-room-burden-maintains-satisfaction.md) [-W]
- [Both PBL formats improve knowledge versus conventional teaching](../claims/pbl-improves-knowledge-versus-conventional-teaching.md) [+W]
- [Integrated PBL and medical humanities teaching produced no significant between-group difference in post-intervention theoretical examination scores compared with LBL](../claims/integrated-pbl-humanities-no-difference-theoretical-scores.md) [~W]
- [Microscopic image interpretation scores showed a borderline between-group difference favoring the integrated PBL and medical humanities group over LBL](../claims/integrated-pbl-humanities-borderline-microscopic-interpretation.md) [+W]
- [Video-assisted PBL enhances self-directed learning readiness more than traditional PBL](../claims/video-assisted-pbl-enhances-self-directed-learning-readiness.md) [~W]
- [Video-assisted PBL yields higher pediatric nursing knowledge than traditional PBL and conventional teaching](../claims/video-assisted-pbl-higher-pediatric-knowledge.md) [~W]
- [PBL-DeepSeek students show higher Mini-CEX clinical competence across all seven domains than traditionally taught students](../claims/deepseek-pbl-minicex-clinical-gains.md) [+W]
- [PBL-DeepSeek students achieve higher theoretical examination scores than traditionally taught students in a glaucoma clerkship](../claims/deepseek-pbl-higher-theory-scores-glaucoma.md) [+W]
- [The TBL cohort performed significantly better in having CCA stations marked as 'excellent' compared with PBL cohorts, with similar performance in passing CCA stations.](../claims/tbl-cohort-better-cca-excellent-stations.md) [-W]
- [In one medical school, Year 2 PBL collaboration networks were denser, more transitive and had shorter average path lengths than Year 1 networks, with no significance test reported for these differences](../claims/year2-pbl-networks-denser-more-transitive-shorter-paths.md) [~W]
- [PBL with professional cloud tools produced significantly higher post-test programming scores than traditional instruction](../claims/cl-pbl-cloud-posttest-significant.md) [+W]
- [MDTBL continued to show significant case-analysis improvement between midterm and final, whereas PBL and LBL did not](../claims/mdtbl-continued-case-analysis-improvement-midterm-final.md) [-W]
- [PBL is associated with a significant increase in students' theoretical examination scores compared with LBL in Chinese preventive medicine education (pooled SMD = 0.62)](../claims/pbl-higher-exam-scores-preventive-medicine-china.md) [~M]
- [Community-oriented PBL with real-patient videos: medical students' comprehension test scores rose significantly from pre-test to post-test in one uncontrolled pre-post study (r=0.528)](../claims/community-pbl-videos-improve-comprehension-scores.md) [~W]
- [PBL experiences are not uniformly positive: learner anxiety and cultural misalignment constrain engagement in some contexts](../claims/pbl-anxiety-cultural-misalignment-limits.md) [~W]
- [PBL shows a larger effect in laboratory courses than in theory courses](../claims/pbl-larger-effect-laboratory-than-theory-courses.md) [~W]
- [Problem-driven learning shows larger motivation effects in healthcare and STEM domains than in other academic domains](../claims/domain-moderator-healthcare-stem-larger.md) [~W]
- [The knowledge advantage of the STEM-PBL group was largest in the application domain](../claims/application-domain-largest-knowledge-advantage.md) [~W]
- [PBL is associated with increased engagement, motivation, and learning management skills such as organization and accountability](../claims/pbl-raises-engagement-motivation-learning-management.md) [+W]
- [Problem-based learning has little effect on surface approaches to learning (average ES = .08), with eleven of 21 studies showing no effect](../claims/pbl-little-effect-surface-approach.md) [~W]
- [Students taught with PBL have significantly higher theoretical test pass rates than LBL students (pooled OR = 2.88)](../claims/pbl-higher-pass-rate-preventive-medicine.md) [~W]
- [Across 82 studies and 201 outcomes, meta-analytic findings favor problem-based learning with a small pooled effect (d = 0.13)](../claims/pbl-meta-analysis-small-positive-effect-82-studies.md) [+M]
- [The PBL-ChatGPT group scored significantly higher than the traditional teaching group on the Mini-CEX medical interviewing skills domain](../claims/pbl-chatgpt-higher-mini-cex-medical-interviewing-skills.md) [+W]
- [PBL-SP students show higher classroom attendance and engagement than LBL-SP students](../claims/pbl-sp-higher-classroom-attendance-engagement.md) [+W]
- [All students with access to the PBL modules considered them useful for learning medical statistics, and total satisfaction with the course was significantly higher in the hPBL group](../claims/pbl-modules-satisfaction-usefulness-medical-statistics.md) [+W]
- [Problem-based learning has a low positive effect on students' attitudes toward courses compared to traditional teaching (random effects g = 0.44)](../claims/pbl-low-positive-effect-attitude-meta-analysis.md) [~W]
- [PBL was superior to conventional teaching on every measured lateral thinking factor](../claims/pbl-superior-on-all-four-lateral-factors.md) [+W]
- [PBL implementation shows the best performance in sophomore students, with a nonsignificant effect in juniors](../claims/pbl-sophomore-grade-best-performance.md) [~W]
- [Both PBL and traditional instruction produce statistically significant positive shifts in students' attitudes towards physics](../claims/both-instructions-significant-positive-attitude-shift.md) [~W]
- [Both PBL-ChatGPT and traditionally taught urology interns significantly improved their theoretical knowledge exam scores from before to three days after the course](../claims/pbl-chatgpt-and-traditional-both-improve-theory-exam-scores.md) [+W]
- [No significant differences between the CR, PBL and control groups and no group-by-time interaction were detected in any clinical competence dimension](../claims/no-between-group-differences-or-interaction.md) [-W]
- [Students in the PBL-SP group perceive the standardized patient as more helpful for learning than LBL-SP students](../claims/pbl-sp-students-perceive-sp-more-helpful.md) [~W]
- [Students report generally high satisfaction with AI-powered PBL/CBL](../claims/ai-pbl-cbl-high-satisfaction.md) [~W]
- [Improved PBL residents outperform conventional PBL residents in operational capability for complex root canal treatment (p = 0.027, d = 0.41)](../claims/improved-pbl-rct-operational-capability.md) [~W]
- [Post-hoc comparisons show the PBL-with-simulation group outperformed both the PBL-only and conventional groups on posttest scores](../claims/pbl-simulation-posthoc-outperformed-both-groups.md) [~W]
- [PBL-SP does not significantly change written exam performance relative to LBL-SP](../claims/pbl-sp-written-exam-no-significant-difference.md) [~W]

## Related Patterns
- [Anchored Instruction](anchored-instruction.md)
- [Case-Based Learning (Harvard Method)](case-based-learning.md)
- [Interdisciplinary Societal Dilemma Units](../designs/interdisciplinary-societal-dilemma-units.md) — a variant specific to civic/societal dilemmas spanning named disciplines
- [Organization Simulation for Interdisciplinary Learning](../designs/organization-simulation-for-interdisciplinary-learning.md) — adds a competitive external evaluator and organizational role structure to the authentic-problem, facilitated-inquiry core
- [Interdisciplinary Course-Based Research Experience](../principles/inquiry-based-learning.md) — organizes inquiry around a recurring shared object rather than a single driving problem
- [Bioart Boundary-Crossing Making](../designs/bioart-boundary-crossing-making.md) — organizes inquiry around progressive institutional access and material engagement
- [Learning by Producing (multimedia production as learning)](learning-by-producing-pattern.md)

## Examples

- A unit organized around diagnosing and responding to a realistic problem case.
- Medical learners diagnosing and responding to a patient scenario.
- Business learners working through a complex organizational case.
- Engineering or civic learners designing responses to a local real-world problem.
- [Teach AI through holistic, active, collaborative pedagogical strategies starting from real problem solving](../strategies/active-real-problem-solving-ai-teaching.md)
- [Four-step Physics problem-based learning cycle used for classroom assessment in both conditions](../designs/four-step-physics-pbl-cycle.md)
- [PBL course structure with weekly problem situations, small-group problem-solving plans, and end-of-week solution presentations](../designs/pbl-weekly-problem-cycle-small-groups.md)
- [Barrows' six essential elements of problem-based learning](../designs/barrows-six-essential-elements-pbl.md)
- [BOPPPS-PBL integrated teaching model: BOPPPS structure scaffolding PBL within the participatory learning phase](../designs/boppps-pbl-integrated-model.md)
- [Use the six BOPPPS stages to scaffold innovation content for novices, moving from authentic problems to evidence-informed solutions](../designs/boppps-stages-scaffold-innovation-content.md)
- [Run the first PbL group meeting as a simple written internet chat and keep the second meeting on site — a feasible low-fidelity hybrid PbL format](../designs/chat-first-onsite-second-pbl-principle.md)
- [Dick and Carey instructional design model combined with the PBL 7-jumps approach for curriculum development](../designs/dick-carey-model-pbl-seven-jumps.md)
- [Conceptual framework for digital technology in PBL combining Maastricht PBL components with ABC curriculum design learning activities](../designs/dpbl-maastricht-abc-framework.md)
- [Hybrid PBL as a cognitive-load-theory-guided combination of problem-based learning with minimal lecturing and guided questions](../designs/hpbl-clt-guided-hybrid-pbl-model.md)
- [Ten-step collaborative procedure interleaving Jigsaw home/expert groups with problem-based learning stages](../designs/jigsaw-pbl-ten-step-procedure.md)
- [Light-globe energy efficiency problem-solving booklets and interactive explicit instruction slides](../designs/light-globe-efficiency-instructional-materials.md)
- [Randomized trial of problem-based discussion prior to text study (Maastricht, first-year medical students)](../designs/maastricht-randomized-trial-pbl-discussion-text-recall.md)
- [Modified Top Notch series with conversations omitted and problem-scenarios added for cognition-based PBL instruction](../designs/modified-top-notch-problem-scenarios.md)
- [PBL seven jumps approach and TBL five steps as implemented at Najran University](../designs/nu-pbl-seven-jumps-and-tbl-five-steps.md)
- [One-day one-problem PBL cycle with five distinct learning phases](../designs/one-day-one-problem-five-phases.md)
- [The one-day, one-problem PBL cycle at Republic Polytechnic](../designs/one-day-one-problem-pbl-cycle.md)
- [PA-PBL: peer-tutor-facilitated problem-based learning with clinical history-taking simulation](../designs/pa-pbl-model-element.md)
- [Mechanism account: PBL fosters deep learning through active and self-directed learning, possibly mediated by intrinsic motivation](../designs/pbl-active-self-directed-motivation-mechanism.md)
- [Teach ICD encoding with PBL combined with CBL rather than lecture-based teaching](../designs/pbl-cbl-combined-mode-icd-encoding.md)
- [Draft teaching material of civic education based on PBL with introduction, content and closing parts](../designs/pbl-civic-teaching-material-draft.md)
- [Eight-step problem-based learning process](../designs/pbl-eight-step-process.md)
- [Problem-based learning as facilitated, small-group, self-directed exploration of problems](../designs/pbl-facilitated-small-group-self-directed.md)
- [Five-phase PBL syntax (Arends) mapping phases to problem-solving and scientific writing development](../designs/pbl-five-phase-syntax-arends.md)
- [Problem-based learning as a student-centered approach organized around four key principles](../designs/pbl-four-principles-framework.md)
- [PBL-based module structured around four PBL stages mapped to socioscientific decision-making components](../designs/pbl-four-stages-ssi-module-pattern.md)
- [A six-step PBL framework with three learning phases for teaching CBR](../designs/pbl-framework-six-steps-three-phases-cbr.md)
- [Nine-step syntax of problem-based learning with Hukum Adat Laȏt oriented to socio-scientific issues for ecosystem topics](../designs/pbl-hukum-adat-laot-ssi-nine-step-syntax.md)
- [PBL process framework: systematic problem exploration, knowledge expansion, and authentic problems](../designs/pbl-process-framework-authentic-problems.md)
- [A group work-based PBL protocol with checkpoints, e-portfolios, and a final debate across a 13-week semester](../designs/pbl-protocol-checkpoints-eportfolio-debate.md)
- [Problem-based learning as a seven-step, student-centered, problem-driven instructional process](../designs/pbl-seven-step-process-pharmacy.md)

## Key Sources
- Hmelo-Silver, C. E. (2004). Problem-based learning: What and how do students learn? *Educational Psychology Review, 16*(3), 235-266. [https://doi.org/10.1023/B:EDPR.0000034022.16470.f3](https://doi.org/10.1023/B:EDPR.0000034022.16470.f3)
- Barrows, H. S., & Tamblyn, R. M. (1980). *Problem-based learning: An approach to medical education*. Springer.
- Savery, J. R. (2006). Overview of problem-based learning: Definitions and distinctions. *Interdisciplinary Journal of Problem-Based Learning, 1*(1), 9-20. [https://doi.org/10.7771/1541-5015.1002](https://doi.org/10.7771/1541-5015.1002)
- Murray-Harvey, R., Pourshafie, T., & Santos Reyes, W. (2013). What teacher education students learn about collaboration from problem-based learning. Journal of Problem Based Learning in Higher Education, 1(1), 114-134. https://eric.ed.gov/?id=EJ1108330
- Van Blankenstein, F. M., Dolmans, D. H. J. M., Van der Vleuten, C. P. M., & Schmidt, H. G. (2013). Relevant prior knowledge moderates the effect of elaboration during small group discussion on academic achievement. *Instructional Science, 41*, 729-744. [https://doi.org/10.1007/s11251-012-9252-3](https://doi.org/10.1007/s11251-012-9252-3)

<!-- deprecated 2026-10-01: superseded by the conditional model above. Old body kept verbatim.

## Description
Problem-Based Learning uses an authentic or ill-structured problem to drive inquiry, knowledge building, and solution development. This page serves as the canonical short-form target for links that refer to PBL without the explicit acronym.

## Implications

### Context
#### Requirements
- **A meaningful problem**
- **Learner investigation and solution development**
- **Facilitation and feedback**
#### Constraints
- **Novices may require more guidance**
- **Problems must be authentic enough to sustain inquiry**
#### Grain Size
- Unit
- Course

### Target Goals
- Drive learning through inquiry, explanation, and application.

### Target Learners
- Learners building applied reasoning and collaborative problem solving.

### Theory
#### Supporting
- [Problem-based Learning](../principles/problem-based-learning.md)
- [Constructivism](../principles/cognitive-activation.md)

### Claims
- [Whole-task performance improves transfer of complex skills to real-world settings.](../claims/whole-task-performance-improves-transfer.md) [+M]

## Design

### Sequence
1. Present an authentic problem.
2. Identify what needs to be known.
3. Investigate and develop possible solutions.
4. Test, justify, and refine a response.

### Elements Used
- [Problem-Based Learning](../elements/problem-based-learning.md)
- [Problem Scenario](../elements/problem-scenario.md)
- [Solution Development](../elements/solution-development.md)

### Affordances
- [Problem-based Learning](../principles/problem-based-learning.md)
- [Active Learning](../principles/active-learning.md)
-->

<!-- deprecated 2026-10-02: superseded after the brief test, which found answers following the previous version into problem-first designs for novices.

2. **Choose the guidance level provisionally.** If learners are task-specific novices and the target content cannot be reached from what they know, plan explicit guidance (resources that carry the content, prompts, worked or modelled steps) rather than leaving the content to be discovered. If learners can generate several partial solutions, a bounded problem-first phase followed by consolidating instruction is a candidate.
-->

<!-- merged 2026-10-02 from patterns/problem-based-learning-pbl ("Problem-Based Learning (PBL)"), a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.

# Problem-Based Learning (PBL)

> **Pattern** · [All patterns](index.md)
> **Evidence** · 6 claims (4 for, 2 mixed) · 2 studies (1 qualitative, 1 design), `q2` · 0 of 2 report an effect size · 6 claims rest on one study

## Description
Problem-Based Learning is a pattern that organizes a course, unit, or module around a complex problem that learners must investigate and respond to. Instead of teaching all required content first, the pattern uses the problem to generate the need for inquiry, evidence gathering, collaboration, and explanation. Learners identify what they need to know, research relevant information, test ideas, and refine proposed responses.

The pattern is strongest when the problem is authentic enough to matter and the facilitation is strong enough to keep the inquiry rigorous. It is not equivalent to minimal guidance. Good PBL is structured, coached, and accountable.

## Implications

### Context
#### Requirements
- **A meaningful ill-structured problem**: The problem should require interpretation, inquiry, and judgment.
- **Access to evidence and resources**: Learners need materials, data, cases, or sources they can investigate.
- **Facilitated inquiry**: Instructors need to scaffold process and evidence use without taking over the problem.
- **A decision, proposal, or product**: Learners should arrive at some defended response to the problem.
#### Constraints
- **Novice overload**: Learners with limited background may need more direct support or preteaching.
- **Busy-work risk**: Inquiry can become shallow if evidence use and synthesis expectations are weak.
- **Time intensity**: PBL usually takes longer than direct explanation-first instruction.
- **Coordination demands**: Group work can mask uneven understanding unless roles and accountability are designed clearly.
#### Grain Size
- Unit
- Course

### Target Goals
- **Problem solving and reasoning**: Applying knowledge to ambiguous situations.
- **Evidence-based inquiry**: Identifying what must be learned and using sources purposefully.
- **Transfer**: Learning in ways that resemble authentic future use.

### Target Learners
- **Higher education, adult, and professional learners**: Strong fit where authenticity and application matter.
- **Learners developing self-directed inquiry habits**: PBL builds planning, monitoring, and revision.
- **Collaborative groups**: The pattern benefits from distributed reasoning and shared investigation.

### Theory
#### Supporting
- Constructivist perspectives — learners build understanding through engagement with a meaningful problem.
- Situated and experiential learning traditions — realistic contexts improve relevance and application.
- Self-regulated learning perspectives — extended problem work requires planning, monitoring, and adaptation.
#### Contradicting / Qualifying
- Some foundational objectives are learned more efficiently through explicit instruction before or during PBL.
- The pattern depends on facilitation; unguided open-ended work is not the same thing.
- Written PBL curricula design authenticity in advance ("contrived" authenticity), but the strongest engagement in one case study came from a teacher's spontaneous departure from the script to respond to a real event — suggesting curriculum flexibility and teacher autonomy matter as much as the designed scenario itself.

### Claims
#### Supporting
- [Whole-task performance improves transfer of complex skills to real-world settings.](../claims/whole-task-performance-improves-transfer.md) [+M]
- [In one small tutoring study contingent support taught long division better than other support, but other evidence on scaffolding that responds to the learner is mixed](../claims/contingent-scaffolding-improves-learning.md) [+M]
- [Process goals lead to better skill acquisition for novices than outcome goals.](../claims/process-goals-outperform-outcome-goals-for-novices.md) [~M]
- [Spontaneous responsiveness to real-world events in PBL can deepen student-directed inquiry beyond what designed curriculum achieves](../claims/spontaneous-authenticity-in-pbl-deepens-student-directed-inquiry.md) [+W] — a single case study found that a teacher's in-the-moment departure from the written PBL sequence, to respond to an unplanned real-world event tied to the driving question, produced deeper student-initiated inquiry than the pre-designed ("contrived") authentic scenario
#### Contradicting

- [Learners new to a complex task tend to rate its load or complexity lower when they study its parts before the whole, with mixed results on tests](../claims/part-task-practice-reduces-load-for-novices.md) [~M]

## Design

### Sequence
1. Introduce a complex authentic problem.
2. Have learners identify what they know, what they need to know, and how they will investigate.
3. Support inquiry, evidence gathering, and collaborative reasoning.
4. Ask learners to propose and justify a response, solution, or recommendation.
5. Debrief what was learned about both the problem and the inquiry process.

### Elements Used
- [Problem Presentation](../elements/problem-presentation.md)
- [Inquiry and Research](../elements/inquiry-and-research.md)
- [Problem-Solving Tasks](../elements/problem-solving.md)
- [Reflection](../elements/reflection.md)

### Affordances
- [Problem-based Learning](../principles/problem-based-learning.md)
- [Inquiry-based Learning](../principles/inquiry-based-learning.md)
- [Authentic Audiences & Purposes](../principles/authentic-audiences-purposes.md)
- [Guided Practice](../principles/guided-practice.md)

### Personalization
- Problems can be selected or adapted for learner context and domain.
- Inquiry supports can be heavier for novices and lighter for more experienced learners.
- Products can vary, including presentations, proposals, designs, or cases.

## Related Patterns

- [Anchored Instruction](anchored-instruction.md)
- [Case-Based Learning (Harvard Method)](case-based-learning.md)
- [Interdisciplinary Societal Dilemma Units](../designs/interdisciplinary-societal-dilemma-units.md) — a variant specific to civic/societal dilemmas spanning named disciplines
- [Organization Simulation for Interdisciplinary Learning](../designs/organization-simulation-for-interdisciplinary-learning.md) — adds a competitive external evaluator and organizational role structure to the authentic-problem, facilitated-inquiry core
- [Interdisciplinary Course-Based Research Experience](../principles/inquiry-based-learning.md) — organizes inquiry around a recurring shared object rather than a single driving problem
- [Bioart Boundary-Crossing Making](../designs/bioart-boundary-crossing-making.md) — organizes inquiry around progressive institutional access and material engagement
- [Learning by Producing (multimedia production as learning)](learning-by-producing-pattern.md)

## Examples
- Medical learners diagnosing and responding to a patient scenario.
- Business learners working through a complex organizational case.
- Engineering or civic learners designing responses to a local real-world problem.

## Impact
- Strong pattern for integrating inquiry, collaboration, and authentic transfer.
- Most effective when the problem is real enough to matter and the facilitation is strong enough to prevent drift.

## Key Sources
- Barrows, H. S., & Tamblyn, R. M. (1980). *Problem-based learning: An approach to medical education*. Springer.
- Hmelo-Silver, C. E. (2004). Problem-based learning: What and how do students learn? *Educational Psychology Review, 16*(3), 235-266. [https://doi.org/10.1023/B:EDPR.0000034022.16470.f3](https://doi.org/10.1023/B:EDPR.0000034022.16470.f3)
- Savery, J. R. (2006). Overview of problem-based learning: Definitions and distinctions. *Interdisciplinary Journal of Problem-Based Learning, 1*(1), 9-20. [https://doi.org/10.7771/1541-5015.1002](https://doi.org/10.7771/1541-5015.1002)
-->

<!-- merged 2026-10-15 from patterns/maastricht-seven-step-pbl-tutorial-cycle ("Seven-step Maastricht PBL tutorial cycle with progressive case disclosure and group presentation"), a fragment of this page: a non-canonical page folded into its canonical parent, chosen by two models agreeing or a third settling (2026-10-15): its body as it stood. Its bullets this page lacked were added above.

# Seven-step Maastricht PBL tutorial cycle with progressive case disclosure and group presentation

> **Pattern** · [All patterns](index.md)
> **Evidence** · 6 claims (4 for, 2 mixed) · 2 studies (1 qualitative, 1 design), `q2` · 0 of 2 report an effect size · 6 claims rest on one study

## Description
The course used a hybrid form of the 7-step Maastricht PBL model in which a case 'story' unfolds progressively over tutorials through 'pages' of information following a trigger scenario. Table 1 structures the cycle: whole-class work on clarification, definition, analysis and review; small groups establishing learning goals; self-directed study; reconvening to report and synthesise; a non-contact preparation week; a 15-minute group presentation with anonymous peer and tutor feedback; and a post-presentation debrief with self-assessment against a four-dimension tutorial performance survey.

## Design Implications

### Context
#### Requirements
- Cases designed with practicing teachers to cover course objectives, represent teacher problems rather than student deficits, and be authentic classroom issues
#### Constraints
- Delivered as a hybrid: cases were interdisciplinary but confined to one course over one semester, concurrent with lectures

### Target Learners
- undergraduate and postgraduate teacher education students in tutorials of 15-25 students, in teams of around five

### Target Goals
- problem solving, self-directed learning, and collaborative teamwork alongside educational psychology content

### Claims

- [Prepare And Assess Pbl Process Reflection](../strategies/prepare-and-assess-pbl-process-reflection.md) [+M]
- [About half of students' analysed assignment texts on problem-based learning showed collaborative learning, but only a quarter of their final journal reflections did](../claims/half-of-texts-showed-collaborative-learning.md) [+W]
- [Students made minimal reference to higher-level cognitive or metacognitive processing benefits of group work, departing from prior PBL research](../claims/minimal-reference-higher-level-processing-benefits.md) [~W]
- [Teacher education students in PBL identified valuing others' perspectives, interdependence, and learning about self as attitudes necessary for collaborative learning](../claims/pbl-attitudes-valuing-interdependence-self.md) [+W]
- [Students described knowledge gained through PBL group work in terms of generation, application, and dissemination of knowledge, plus pedagogical knowledge for future teaching](../claims/pbl-knowledge-generation-application-dissemination.md) [+W]
- [Students characterised the skills needed for collaborative group work as interpersonal (social), problem solving, and group skills](../claims/pbl-skills-interpersonal-problem-solving-group.md) [+W]
- [In a self-selected survey, most students said a staged-feedback system left design decisions to them and did not reveal too much too early, but 39.3% found it too indirect and 42.9% reported repetition](../claims/staged-feedback-survey-perceptions.md) [~W]

## Related Patterns
- 

## Examples
-

## Key Sources
- Murray-Harvey, R., Pourshafie, T., & Santos Reyes, W. (2013). What teacher education students learn about collaboration from problem-based learning. Journal of Problem Based Learning in Higher Education, 1(1), 114-134. https://eric.ed.gov/?id=EJ1108330
-->
