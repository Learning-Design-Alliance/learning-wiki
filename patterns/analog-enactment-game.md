---
type: pattern
id: analog-enactment-game
title: "Analog Enactment Game"
description: "When a target system is abstract, invisible, or probabilistic, have students play a physical game whose rules reproduce that system's behavior, then debrief by explicitly mapping every game element onto the formal concept it stands for."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Analog Enactment Game

> **Pattern** · [All patterns](index.md)
> **Evidence** · 23 claims (15 for, 8 mixed) · 19 studies (10 design, 5 causal, 2 review, 2 qualitative), `q1`–`q3` · 1 of 19 report an effect size · 23 claims rest on one study

## Description and scope

A reusable lesson-level design for teaching a system that is abstract, invisible or probabilistic: **build a physical analog → enact the system by playing → record and compare outcomes → map every game element to its formal counterpart → predict and extend**. The rules are chosen so that game behaviour mirrors the target system's entities and operations. Students first generate authentic outcomes themselves (random measurements, forbidden combinations, correlations) and only then name them formally. Two designs in the wiki use it in different settings. The Bloch-cube measurement game asks X, Y and Z questions and uses dice-rolling to enact the Born rule. The CHSH card game demonstrates Bell's inequality with classical objects.

**No claim in this wiki tests the pattern as a whole, or the explicit mapping debrief as a component.** The claims below bear on parts of it: first-hand play, informal reports of understanding, and how students read game elements. The topics they cover are physics topics (quantum mechanics, quantum computing, the photoelectric effect, baryons). No claim in this wiki tests the pattern for other abstract or probabilistic topics, such as genetics, epidemics or circuits. The policy below is an **untested design proposal**. Use it to gather observations of how learners connect the game to the concept, not to certify understanding because the game was enjoyable.

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What learners can say or predict about the target system before playing: a short written prediction is the cheapest observation. Prior instruction, comfort with probability and whether the formal vocabulary has been met. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Target system and analog fidelity | List the entities, operations and rules of the target system, and the game element for each. List where the game departs from the system (extra rules, physical shortcuts, chance sources that do not match). The debrief must name these departures. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`), class size, apparatus (dice, cards, balls, tiles, compass sticks), roles, minutes per phase, and how outcomes are recorded. |
| Learner-valued goal | Ask what learners want from the activity and why. Fun, a grade and understanding the concept are different goals. Record disagreement with the designer's objective. |
| Designer objective | A `concept` or principle to be understood, correction of a classical expectation, interest or confidence, or a bridge to a formal treatment. Each needs a different instrument. |
| Outcome | The observation that will show it: an individual prediction or explanation answered alone, a mapping completed without game vocabulary, a self-report, and the horizon (`immediate` or `delayed`). |

A request to "make this topic fun with a game" does not specify these inputs. Ask for them before choosing apparatus, timings or a mapping format. Check that the game's randomness and rules reproduce the target's behaviour, not just its theme. If they do not, students will learn the game rather than the system.

## Sequence and conditional policy

Dose below is an **untested proposal** for one lesson of about 60 to 90 minutes, to be scaled to the setting: about 10 minutes to build, 15 to enact, 10 to record and compare, 15 to 20 to map, and 10 to 15 to predict and extend. No claim in this wiki tests these durations or the ratio between play and debrief.

1. **Build the analog** ([Concrete Modeling](../elements/concrete-modeling.md)). Introduce the objects, roles and rules. State what each object stands for only as far as the game needs, and hold back the formal names. Early sessions: the instructor supplies the rules and a ready apparatus. Later sessions: students help specify rules or objects to match a target behaviour you describe.
2. **Enact the system** ([Simulation](../elements/simulation.md)). Students play, with roles such as participant and measurer where the design has them. Make every round produce a recordable outcome. Early: short rounds with a fixed script. Later: students choose which measurement or configuration to try next.
3. **Record and compare** ([Data Analysis](../elements/data-analysis.md)). Students tabulate individual and joint outcomes. Before seeing the table, they write what an everyday or classical expectation would give. Compare the two and ask what rule would produce the pattern. Early: prepared tally sheets and a guiding question. Later: students design the table.
4. **Map to formalism** (no element in the wiki yet). The class assigns each game element and event its formal counterpart (state, observable, operation, probability rule) in a two-column table. Say where the analog breaks down. Early: the instructor pre-fills the game column and students fill the formal column. Later: students build both columns and name departures from the system.
5. **Predict and extend** ([Prediction](../elements/prediction.md)). Students use the mapped game model to predict outcomes in a configuration they have not played, commit their predictions in writing, then play or compute to verify. Optionally add a game element for a more advanced concept. Early: one prediction in a nearby configuration. Later: students propose the new configuration and the added element.

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Students explain outcomes only in game terms ("the die said so") | Ask them to restate a result in formal vocabulary, or to say which formal event an unlabeled game event corresponds to | Lengthen the mapping step and use new events as prompts. In one coded survey, game explanations of GUI elements were slightly more common than science explanations, but the mapping step itself is an untested proposal. |
| Early rounds treat one result as settling the state | Ask what they would expect on a repeat measurement and how sure they are | Add repeat rounds and ask for estimates after several outcomes. Informal observations of seventeen students in a guessing game found this early strategy giving way to scepticism about single results. |
| Recorded data match the classical expectation | Check that the rules were followed and that the chance source matches the target; check the sample size | Fix the apparatus or rules before blaming students. Do not interpret a mismatched analog as a failed learner. |
| Students keep a classical rule despite the recorded correlation | Ask them to explain the recorded correlation using the operation they have just mapped | Return to the data table and ask which mapped operation produced the pattern. In think-aloud interviews on CNOT, some students kept a wrong conclusion against measurement correlation. No claim in this wiki tests whether a game's data table dislodges such a rule. |
| Play is lively but the mapping table is thin | Hide the game vocabulary and ask for the formal event for a new game event, answered alone | Treat enjoyment as acceptance, not understanding. Add instructor explanation and another individual check. |
| Predictions for the new configuration fail | Ask whether the learner misapplied the mapping or the analog's rules do not match the system in that configuration | Revise the analog or the mapping and state the limit. The cause cannot be told from the failure alone. |
| Only a few students handle the apparatus | Note who holds objects and who records; ask others privately what they would do next | Rotate roles each round. Participation does not establish learning. |

## Choosing configurations from evidence

- **First-hand play.** [A game where students play qubits and scientists](../claims/kinesthetic-qubit-game-first-hand-experience.md) [+W] is a design proposal for undergraduates in which scientists prepare and measure qubit-students by hitting them with a ball. The authors expect students to experience the puzzling features first-hand. No empirical evaluation is reported in the text. In [one interview](../claims/eqm-feeling-of-directly-doing-experiment.md) [+W], one student contrasted normal teaching, where you only calculate results, with playing Quantum Moves, where you get the feeling of directly doing the experiment. That is one student's quoted statement, and it does not show how common the experience is.
- **Playing as the system.** A [thematic analysis](../claims/game-enables-intuitive-explorative-learning.md) [+W] reports that playing as the electron let students understand an abstract phenomenon intuitively and discover which photon colours enabled escape. In the same study, the [simulation](../claims/simulation-supports-scientific-reasoning.md) [~W] was valued for its clarity and alignment with formal representations. This may suggest the formal link needs its own step, but that reading is an untested proposal.
- **Reported understanding.** After a one-hour seminar and an hour of play in a [QTris-based activity](../claims/qtris-activity-150-students-preliminary-indications.md) [+W], high-school students averaged 9.15 out of 12 on an immediate questionnaire, with 90.5% correct on conceptual items and 56.3% on items about game sequences. There was no pre-test or comparison group, so the scores cannot be credited to the game. [Informal trial games](../claims/endless-fun-trial-games-improved-understanding.md) [+W] with voluntary physics students led the authors to say understanding of quantum operations had considerably improved, with no measurements printed. A [two-afternoon intervention](../claims/quantum-tiqtaqtoe-school-intervention-effective.md) [~W] with the Quantum TiqTaqToe videogame in one Italian high school reported, from questionnaires and with no comparison group described, that the game supported operational understanding. Its medium is a videogame, so it bears on dose only loosely.
- **Mapping.** In [QTris's structural analogy](../claims/qtris-mechanics-convey-key-quantum-concepts.md) [+W], the authors argue that die rolls exemplify probabilistic measurement, colour tiles exemplify certainty as a limiting case, and the operations phase embodies a deterministic change of probabilities. This is their argument, not a tested result. With the board game [Qubit Touchdown](../claims/qubit-touchdown-self-confidence-gains.md) [+W], students' self-reported confidence in their ability to learn quantum computing was higher after playing than before, and higher again after learning the game's connection to quantum computing, with no comparison group. That measures confidence, not understanding.
- **Reading game elements.** In [one coded survey](../claims/gui-interpretations-game-science-conceptual-frames.md) [~W] of 38 vocational students after a 15-minute play session, 44.74% used at least one science explanation of a GUI element and 57.89% at least one game explanation. Learners can thus read the same element through the game frame, the science frame or both. No claim in this wiki tests how students read the elements of a physical analog. In [think-aloud interviews](../claims/resource-c-overrides-conflicting-information.md) [~W], twelve of 29 students invoked "CNOT does not change the control qubit" in a superposition context, and at first answered wrongly. The six who corrected themselves all did so after using measurement correlation. No claim in this wiki tests whether a game-based debrief changes this.
- **Strategies and prediction.** [Informal observations](../claims/students-develop-strategies-quantum-guessing-game.md) [+W] of seventeen students showed strategies shifting from eliminating states on single results to more scepticism about single results. [Informal playtesting](../claims/quantum3-passive-baryon-learning-playtests.md) [+W], with no sample size reported, indicated players could predict how to form baryons they had not seen.
- **Implicit alternative.** [Quantum Port's authors](../claims/quantum-port-jargon-free-implicit-learning.md) [~W] argue from their experience at public engagement events that a diagrammatically matched game can be taught jargon-free, with implicit learning. They report no empirical data. It is an alternative to explicit mapping where formal vocabulary is not the aim.
- **Access.** An [author's argument](../claims/card-game-accessible-across-knowledge-levels.md) [+W] says novices can learn a card game's rules first and the physics background later. [Teacher interviews](../claims/eqm-tangible-approach-weaker-students.md) [+W] reported that a tangible approach encouraged weaker students to participate more.

Do not rank these by marker or add percentages across studies. Do not predict delayed retention or transfer from enjoyment or confidence. A precise abstention names the missing comparison, such as an individual test of the mapping before and after the debrief, and says how to collect it.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the target system's key behaviours are and where the game departs from them**, **what the activity is for** (understanding a concept, correcting a classical expectation, interest or confidence), and **what apparatus and time the setting allows**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice`, `concept`, first encounter with the topic, `classroom` | Keep rules simple and teach them first. Pre-fill the game column of the mapping table and delay formal vocabulary until after the data comparison. | [Rules first, physics later](../claims/card-game-accessible-across-knowledge-levels.md) [+W] |
| `advanced` learners who know the formalism | Shorten the build and mapping phases. Spend the time on prediction and on adding an element for a further concept. | untested proposal |
| The aim is interest or confidence, not a formal concept | Keep the play, and add a short step connecting the game to the real application. | [Self-reported confidence rose after play and after learning the connection](../claims/qubit-touchdown-self-confidence-gains.md) [+W] |
| The aim is public engagement or a one-off event | Teach rules without jargon and treat the mapping as optional, but say plainly that understanding is not being checked. | [Jargon-free implicit learning](../claims/quantum-port-jargon-free-implicit-learning.md) [~W] |
| Only a short single period | Cut the extension, not the data comparison or the mapping. | untested proposal |
| Large `classroom`, limited apparatus | Run in small groups, each with a kit, and rotate roles. Pool tallies on the board. | untested proposal |
| `online-instructor-led` | Send a household kit or use dice at home; pool data in a shared sheet; do the mapping table in a shared document. | untested proposal |
| `online-self-paced` | Provide a printable kit or digital roller, a worked mapping example and a check that is answered alone. Self-paced use removes the live debrief, so understanding cannot be assumed. | untested proposal |
| Some learners rarely join in | Use tangible roles and rotate them, and ask for a written prediction before play. | [Tangible approach and weaker students](../claims/eqm-tangible-approach-weaker-students.md) [+W] |
| The goal is `procedure` or recall of formulas, or the stakes are high | Use another configuration. If the pattern is used, grade an individual answer to a new question, not game performance. | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Do learners understand quantum ideas better after playing a quantum game?* [All scaffolding conditions show significant pre-to-post learning gains in quantum technology concepts in the serious game Qookies](../claims/qookies-significant-learning-gains-all-groups.md) [+W]
- *Does acting out content (role-play, or embodying a concept with movement) improve understanding and skill more than describing or discussing it?* [The review reports that role-playing exercises significantly enhanced students' 21st-century skills including communication, collaboration, and critical thinking](../claims/role-play-enhances-21st-century-skills.md) [+W]

## Elements and limits

Elements: [Concrete Modeling](../elements/concrete-modeling.md), [Simulation](../elements/simulation.md), [Data Analysis](../elements/data-analysis.md), [Prediction](../elements/prediction.md), [Act It Out](../elements/act-it-out.md), [Role-Playing](../elements/role-playing.md), [Analogies](../elements/analogies.md) and [Hands-on Learning](../elements/hands-on-learning.md). Principles it draws on: [Analogical Reasoning](../principles/analogical-reasoning.md), [Game-based Learning](../principles/game-based-learning.md), [Example-Rule Coordination](../principles/example-rule-coordination.md) and [Design tools so productive usage is guaranteed by affordances and constraints](../principles/productive-usage-guaranteed-by-design.md). The last applies when the game's rules, not instructions, keep play faithful to the system.

This pattern is scoped to one lesson built on one analog. The analog is only as good as its isomorphism: where the game departs from the system, learners can build a wrong model, so the debrief must name departures. It does not replace formal derivation or procedural practice. The policy supports observation and design reasoning. No claim in this wiki tests the effect of the whole pattern, of the explicit mapping step, of the dose, or of the support changes from early to late sessions.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Build the analog** (model): [Concrete Modeling](../elements/concrete-modeling.md). Introduce tangible objects, roles, and rules chosen so that game behavior is isomorphic to the target system's entities and operations.
2. **Enact the system** (experience): [Simulation](../elements/simulation.md). Students play the game, generating authentic outcomes first-hand such as random measurements, forbidden combinations, or correlations.
3. **Record and compare** (data): [Data Analysis](../elements/data-analysis.md). Students tabulate individual and joint outcomes and compare the patterns against everyday/classical expectations.
4. **Map to formalism** (debrief): [Analogy Mapping](../elements/analogy-mapping.md). The class explicitly assigns each game element and event its formal counterpart (state, observable, operation, probability rule).
5. **Predict and extend** (transfer): [Prediction](../elements/prediction.md). Students use the game model to predict behavior in new configurations, optionally adding game elements for advanced concepts, before formal verification.

## Further evidence, not yet read against this model
Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [97 per cent of students reported that coupling gameplay to authentic quantum research gave them a higher or much higher motivation for learning](../claims/research-games-boosted-motivation-97-percent.md) [~W]
- [Undergraduates showed better conceptual understanding of probability in an evaluation of the quantum game Particle in a Box, and qualitative evaluations found that Psi and Delta engaged students with basic quantum concepts](../claims/georgia-tech-quantum-games-evaluations.md) [~W]
- [The authors argue that a puzzle-game format is well suited to learning Feynman diagram rules because learning to draw diagrams is rule application and problem solving, the format in which players readily learn complicated rules through play](../claims/puzzle-game-format-for-feynman-diagram-rules.md) [~W]
- [Particle Builder study (N=225) found students learned concepts directly related to the game's core mechanics](../claims/particle-builder-n225-learned-core-mechanic-concepts.md) [+M]
- [Authors of a review of quantum education initiatives argue that games with visual clues can engage learners and build analytical skills, without testing it](../claims/games-quantum-literacy-engagement.md) [+W]

## Related Patterns
- [Peer Instruction](../patterns/peer-instruction.md): built around a conceptual question with a committed individual answer and peer discussion. Here the evidence for the concept comes from outcomes the students generate by playing, followed by an explicit mapping.
- [Direct Instruction](../patterns/direct-instruction.md): explains the concept first. Here learners generate and compare data from the game first and are given the formal names afterwards.

## Examples
- [Qubit-first learning path: a two-state axiomatic curriculum using light polarization as the physical realization of qubits](../designs/qubit-first-learning-path-polarization.md)
- [Miniature billiards-table guided-inquiry activity for virtual image formation](../designs/billiards-table-virtual-image-activity.md)
- [Cardboard-disk box model representing molecules and glass halves to teach entropy probabilistically](../designs/cardboard-disk-box-model-entropy.md)
- [CHSH card game demonstrating Bell's inequality with classical objects](../designs/chsh-card-game-demonstration.md)
- [The Marble Game: a prototypical kinetic Monte Carlo framework for stochastic processes across the STEM disciplines](../designs/marble-game-kmc-conceptual-framework.md)
- [Monte Carlo area-ratio principle: randomly allocated points distribute in proportion to area](../designs/monte-carlo-area-ratio-principle.md)
- [Real-time stochastic outbreak simulation among course participants with realistic data reporting followed by dual-tradition analysis](../designs/real-time-stochastic-outbreak-simulation-pattern.md)
- [Research-process-tracing workshop pattern: set a question, analyze quantitatively, build a hypothesis, verify with a simple model](../designs/research-process-tracing-workshop-pattern.md)
- [A replicable instructional model sequencing enactive role-play, iconic tree diagrams, and symbolic generalization for tertiary combinatorics](../designs/roleplay-representational-sequence-model-combinatorics.md)

## Key Sources
- Amabile, A., Bondani, M., De Simone, I., Nazzaro, M., Viscardi, M., Hamma, A. (2026). QTris: a pedagogical board game to teach Quantum Mechanics. [doi:10.48550/arXiv.2608.09430](https://doi.org/10.48550/arXiv.2608.09430)
- Andrea López-Incera and Wolfgang Dür. (2019). Entangle me! A game to demonstrate the principles of Quantum Mechanics. [doi:10.1119/1.5086275](https://doi.org/10.1119/1.5086275)
- Andrea López-Incera, Andreas Hartmann, and Wolfgang Dür. (2020). Encrypt me! A game-based approach to Bell inequalities and quantum cryptography. Originally published 2019. [doi:10.1088/1361-6404/ab9a67](https://doi.org/10.1088/1361-6404/ab9a67)
- Jonan-Rohi S. Plueger, Bethany R. Wilcox, Steven J. Pollock, and Gina Passante. (2026). Can a CNOT Gate Affect the Control Qubit? Student Resources for Understanding CNOT and Entanglement. [doi:10.1103/6tn7-klxh](https://doi.org/10.1103/6tn7-klxh)
- Kristina Armbruster, Gintaras Duda, and Thomas G. Wong. (2026). Improving Student Self-Confidence in Quantum Computing with the Qubit Touchdown Board Game. Originally published 2025. [doi:10.1119/5.0258097](https://doi.org/10.1119/5.0258097)
- Lieberoth, A., Pedersen, M. K., & Sherson, J. F. (2015). Play or Science? A Study of Learning and Framing in Crowdscience. Aarhus University, Centre for Community Driven Research (CODER). [doi:10.48550/arXiv.1510.06841](https://doi.org/10.48550/arXiv.1510.06841)
- Rikke Magnussen, Sidse Damgaard Hansen, Tilo Planke, Jacob Friis Sherson. (2015). Games as a Platform for Student Participation in Authentic Scientific Research. Originally published 2013. [doi:10.48550/arXiv.1511.01653](https://doi.org/10.48550/arXiv.1511.01653)
- Theodore A. Corcovilos. (2018). A Simple game simulating quantum measurements of qubits. [doi:10.1119/1.5036620](https://doi.org/10.1119/1.5036620)
- Zeki C. Seskir, Piotr Migdał, Carrie Weidner, Aditya Anupam, Nicky Case, Noah Davis, Chiara Decaroli, İlke Ercan, Caterina Foti, Paweł Gora, Klementyna Jankiewicz, Brian R. La Cour, Jorge Yago Malo, Sabrina Maniscalco, Azad Naeemi, Laurentiu Nita, Nassim Parvin, Fabio Scafirimuto, Jacob F. Sherson, Elif Surer, James Wootton, Lia Yeh, Olga Zabello, Marilù Chiofaloi. (2022). Quantum Games and Interactive Tools for Quantum Technologies Outreach and Education. [doi:10.1117/1.oe.61.8.081809](https://doi.org/10.1117/1.oe.61.8.081809)
- Koushiki Pohit, Razan Hamed, N. Sanjay Rebello. (2026). Two Paths to Learning Physics: How Games and Simulations Shape Physics Learning Among Physics and Engineering Students. Originally published 2016. [doi:10.48550/arXiv.2606.03622](https://doi.org/10.48550/arXiv.2606.03622)
- Lea Kopf, Markus Hiekkamäki, Shashi Prabhakar and Robert Fickler. (2023). Endless Fun in high dimensions - A Quantum Card Game. Originally published 2022. [doi:10.1119/5.0062128](https://doi.org/10.1119/5.0062128)
- Pak Shen Choong, Aqilah Rasat, Afiqa Nik Aimi, Nurisya Mohd Shah. (2026). Quantum Port: Gamification of quantum teleportation for public engagement. arXiv preprint. Originally published 2025. [doi:10.26599/phys.2026.9320453](https://doi.org/10.26599/phys.2026.9320453)
- Uzelac, A. (2024). A new game with Quark Matter Cards: Interactions of elementary particles. [doi:10.48550/arXiv.2401.10260](https://doi.org/10.48550/arXiv.2401.10260)
- Özkan, Tristan and Lin, Huey-Wen. (2019). Quantum 3: Learning QCD through Intuitive Play. The 36th Annual International Symposium on Lattice Field Theory - LATTICE2018. [doi:10.22323/1.334.0326](https://doi.org/10.22323/1.334.0326)
