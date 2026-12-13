---
type: element
id: experimentation
title: Experimentation
description: Learners form predictions, manipulate variables, and test hypotheses against observed outcomes rather than receiving conclusions directly.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-30
---

# Experimentation

> **Element** · [All elements](index.md)
> **Evidence** · 21 claims (10 for, 8 mixed, 3 against) · 30 studies (12 causal, 9 quant-synthesis, 3 theoretical, 2 review, 2 associational, 2 qualitative), `q1`–`q4` · 12 of 30 report an effect size · 15 claims rest on one study

## Description
Experimentation asks learners to pose a question or prediction, systematically vary conditions, observe outcomes, and revise their understanding based on evidence. It functions as both a learning activity and a model of scientific reasoning: the learner generates a hypothesis, gathers data, and confronts discrepancies between expectation and result.

## Design Implications

Experimentation supports learning by making learners active generators and testers of ideas rather than passive recipients [Active learning improves exam performance relative to lecture alone.](../claims/active-learning-improves-exam-performance.md) [+S]. Its effectiveness depends heavily on structure: unguided "discovery" tends to overload working memory and leave misconceptions intact, whereas experimentation with prompts, predictions, and feedback produces robust gains [Unguided discovery is less effective than guided instruction.](../claims/minimal-guidance-less-effective-for-novices.md) [-S]. Requiring explicit predictions before observing outcomes is the highest-leverage design move — prediction creates a commitment that evidence can confirm or violate, and violated expectations drive conceptual change [Cognitive disequilibrium motivates conceptual change.](../claims/cognitive-disequilibrium-motivates-conceptual-change.md) [+M].

### Context
#### Requirements
- A manipulable system or dataset where variables can be isolated and outcomes observed (simulation, lab, dataset, or worked domain)
- A prompt for explicit prediction or hypothesis *before* the outcome is revealed
- Timely, interpretable feedback linking the outcome back to the hypothesis
- Scaffolds for the reasoning cycle itself: question → predict → test → interpret → revise ([Articulation](articulation.md) prompts or structured lab reports)

#### Constraints
- Unguided experimentation with minimal scaffolding produces poor outcomes for novices, who tend to run unsystematic trials and confirm prior beliefs [Unguided discovery is less effective than guided instruction.](../claims/minimal-guidance-less-effective-for-novices.md) [-S]
- Learners often exhibit confirmation bias — testing cases they expect to succeed rather than disconfirming ones — unless prompted to consider alternative hypotheses [~M]
- In domains with high element interactivity, the overhead of managing the experiment itself can crowd out the target learning [Cognitive overload degrades learning.](../claims/cognitive-overload-degrades-learning.md) [-M]
- Slow feedback loops (multi-day labs) weaken the prediction–outcome link; simulations with immediate feedback preserve it

### Target Learners
- Learners with some prior knowledge who can generate a plausible first hypothesis; pure novices need a model or worked case first
- Learners holding misconceptions — the prediction–violation cycle is one of the most reliable ways to surface and confront them [Cognitive disequilibrium motivates conceptual change.](../claims/cognitive-disequilibrium-motivates-conceptual-change.md) [+M]
- Less effective as a first exposure for complete novices, who lack the knowledge to interpret outcomes meaningfully

### Target Learning Goals
- Conceptual change: replacing intuitive but incorrect models with evidence-consistent ones
- Scientific inquiry skills: variable control, hypothesis generation, evidence evaluation
- Transfer: reasoning from principles rather than recalling procedures [Analogical reasoning improves transfer when learners compare cases.](../claims/comparing-contrasting-cases-improves-learning.md) [+M]

### Affordances
- [Active Learning](../principles/active-learning.md) — experimentation enacts this principle by requiring learners to generate and commit to ideas rather than receive them, producing the retrieval and decision-making that strengthen encoding
- [Cognitive Disequilibrium](../principles/cognitive-disequilibrium.md) — a failed prediction creates exactly the expectation–evidence conflict that motivates schema revision
- [Autonomy](../principles/autonomy.md) — letting learners choose what to vary and investigate supports intrinsic motivation, provided the choice space is bounded [Autonomy supports intrinsic motivation.](../claims/autonomy-supports-intrinsic-motivation.md) [+M]
- [Cognitive Load Management](../principles/cognitive-load-management.md) — well-designed simulations and structured lab templates offload procedural overhead so working memory is spent on the hypothesis–evidence relationship

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [CVS skill is the strongest predictor of performing valid (unconfounded) experiments in simulation-based inquiry](../claims/cvs-predicts-proportion-valid-experiments.md) [~W]
- [Children's confidence in experimental conclusions increased after training and was higher for unconfounded than confounded experiments, with no training-condition differences](../claims/confidence-increases-unconfounded-experiments.md) [~W]
- [Students' experiment-evaluation strategies shifted toward correct CVS after instruction, though 23% still used incorrect strategies](../claims/evaluation-strategies-shift-to-cvs.md) [+W]
- [Individual children in both training conditions were equally likely to become good experimenters or nonlearners after CVS training](../claims/good-experimenter-classification-equal-conditions.md) [~W]
- [Instruction increased robust CVS use — designing unconfounded experiments plus providing a CVS rationale — in individual interviews](../claims/robust-cvs-use-interview-gains.md) [+W]
- [Prior knowledge influences which inquiry strategy learners adopt, with learners holding some knowledge more likely to behave systematically](../claims/prior-knowledge-influences-inquiry-strategy.md) [~W]
- [Systematic inquiry behavior is associated with gaining quantitative understanding of simulation variables, while free exploration is associated with only qualitative understanding](../claims/systematic-strategy-quantitative-understanding.md) [~W]
- [In two minimally-guided PhET simulation activities, spectral clustering consistently identifies a larger systematic-inquiry cluster and a smaller free-exploration cluster across all three feature paradigms](../claims/systematic-free-inquiry-clusters-simulations.md) [~W]
- [The VCL's open infrastructure leaves all variables to students' experimental design](../claims/vcl-open-infrastructure-student-design.md) [~W]
- [Post-test percentage of uninformative explorations was significantly lower for experimentals than controls](../claims/inquiry-preschool-science-uninformative-posttest-difference.md) [~W]
- Secondary students taught physics with experiments achieved higher final-test scores than students taught by traditional method [+W] — attached 2026-11-02 from Branka Radulović (2015), which proposed "Stokes-method falling-ball experiment for teaching viscosity"; tests this page's relationship.
- [Students taught with experiments perceived less cognitive load than students taught by traditional method](../claims/experiment-method-lower-perceived-cognitive-load.md) [+W]
- [At least ten students reported learning about quantum concepts from working with the single-photon experiments](../claims/conceptual-learning-self-reported-single-photon.md) [+W] — attached 2026-11-19 from Borish et al. (2023), which proposed "Single-photon quantum optics experiments used in undergraduate instructional labs".
- [Smartphone-based experimental exercises produce a mid-size effect on conceptual understanding of rotational motion (Hake g = 0.31)](../claims/smartphone-exercises-mid-size-conceptual-gain.md) [+W] — attached 2026-12-13 from A Kaps et al. (2021), which proposed "The smart physics lab: biweekly smartphone-based experimental exercises integrated into weekly worksheets"; tests this page's relationship.
- [Students' average performance is lower in smartphone-based experimental exercises (56%–65%) than in pencil-paper exercises (66%–75%)](../claims/experimental-exercise-performance-lower-than-pencil-paper.md) [-W] — attached 2026-12-13 from A Kaps et al. (2021), which proposed "The smart physics lab: biweekly smartphone-based experimental exercises integrated into weekly worksheets"; tests this page's relationship.

## The evidence by question
- *Does adding guidance to inquiry improve what learners learn, and does the kind of guidance matter?* [Guidance during inquiry learning improves post-inquiry learning outcomes (d = 0.50)](../claims/guidance-improves-inquiry-learning-outcomes.md) [+M]
- *Should novices be left to discover the target content without support?* [Minimal guidance is less effective for novices than explicit instruction](../claims/minimal-guidance-less-effective-for-novices.md) [-S]
- *Does conflict-based instruction improve conceptual learning more than standard exposition?* [Conflict-based instruction improves science conceptual learning, though staged contradictions helped only learners who reported being confused, and no study isolates disequilibrium as the mechanism](../claims/cognitive-disequilibrium-motivates-conceptual-change.md) [+S]

## Related Elements
- [Application](application-of-knowledge.md) — experimentation is application with a hypothesis-testing structure layered on top
- [Articulation](articulation.md) — learners must state predictions and interpretations for the cycle to produce conceptual change
- [Assessment](assessment.md) — experimental artifacts (lab reports, revised hypotheses) provide authentic evidence of reasoning
- [Case Studies](case-studies.md) — published cases can serve as "experiments others ran," useful when live manipulation is impractical
- [Analogies](analogies.md) — comparing multiple experimental outcomes supports abstraction of the underlying principle

## Patterns That Use This Element
- [5E Learning Cycle](../principles/inquiry-based-learning.md) — the "Explore" and "Explain" phases center on structured experimentation before formal explanation
- [Cognitive Apprenticeship](../patterns/cognitive-apprenticeship.md) — the exploration phase, where learners test strategies in the target domain

## Examples

**[PhET Interactive Simulations](https://phet.colorado.edu)** — University of Colorado physics/chemistry simulations designed around variable manipulation and immediate feedback; research-validated for conceptual gains when paired with prediction prompts.

**[Concord Consortium](https://concord.org)** — Technology-enhanced science curricula (e.g., *SmartGraphs*, *Molecular Workbench*) embedding prediction-then-test cycles with embedded assessment.

**[WISE (Web-Based Inquiry Science Environment)](https://wise.berkeley.edu)** — Scaffolds the full inquiry cycle — prediction, data collection, reflection — with embedded notes and stepwise guidance.

**[BSCS 5E instructional model](https://bscs.org/bscs-5e-instructional-model)** — Published curriculum framework sequencing engagement, exploration, explanation, elaboration, and evaluation; the exploration phase is structured experimentation.
- [Use simulation as a non-threatening alternative to direct experimentation when testing office reorganizations](../strategies/simulation-as-non-threatening-experimentation-alternative.md)
- [Scaffold hypothesis formation before testing and provide tools for explicit hypothesis statements in games](../strategies/scaffold-hypothesis-formation-before-testing.md)
- [Implement four-phase scientific inquiry with conceptual change in physics lessons](../strategies/four-phase-scientific-inquiry-conceptual-change-strategy.md)
- [Invite student-generated questions from the problem context to launch additional learning cycles in which students identify variables, hypothesize, design experiments, and test predictions](../strategies/garlic-student-question-learning-cycles.md)
- [Present the Arduino experiment before the theoretical content, with students generating hypotheses in small groups](../strategies/experiment-before-theory-group-hypotheses-strategy.md)
- [Apply Guided Inquiry Learning scaffolding — phase-conditioned guidance plus hypothesis verification — to structure LLM agents' inquiry](../strategies/guided-inquiry-scaffolding-for-llm-agents.md)
- [Use accurate simulations as tools for students to actively explore variable–outcome relationships with repeated testing and immediate feedback, rather than single prescribed runs](../strategies/simulation-active-exploration-immediate-feedback-strategy.md)

## Key Sources
- Klahr, D., & Dunbar, K. (1988). Dual space search during scientific reasoning. *Cognitive Science, 12*(1), 1–48. [doi:10.1207/s15516709cog1201_1](https://doi.org/10.1207/s15516709cog1201_1)
- Alfieri, L., Brooks, P. J., Aldrich, N. J., & Tenenbaum, H. R. (2011). Does discovery-based instruction enhance learning? *Journal of Educational Psychology, 103*(1), 1–18. [doi:10.1037/a0021017](https://doi.org/10.1037/a0021017)
- Kirschner, P. A., Sweller, J., & Clark, R. E. (2006). Why minimal guidance during instruction does not work: An analysis of the failure of constructivist, discovery, problem-based, experiential, and inquiry-based teaching. *Educational Psychologist, 41*(2), 75–86. [doi:10.1207/s15326985ep4102_1](https://doi.org/10.1207/s15326985ep4102_1)
- Hmelo-Silver, C. E., Duncan, R. G., & Chinn, C. A. (2007). Scaffolding and achievement in problem-based and inquiry learning: A response to Kirschner, Sweller, and Clark (2006). *Educational Psychologist, 42*(2), 99–107. [doi:10.1080/00461520701263368](https://doi.org/10.1080/00461520701263368)
- Kuhn, D. (2007). Is direct instruction an answer to the right question? *Educational Psychologist, 42*(2), 109–113. [doi:10.1080/00461520701263376](https://doi.org/10.1080/00461520701263376)