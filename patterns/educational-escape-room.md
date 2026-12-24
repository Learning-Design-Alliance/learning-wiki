---
type: pattern
id: educational-escape-room
title: "Educational Escape Room"
description: "Run a time-boxed, team-based session or unit in which learners, framed by a narrative mission, solve a sequence of content puzzles whose answers unlock clues or locks, then debrief and assess the targeted learning."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
grain_size: lesson
---

# Educational Escape Room

> **Pattern** · [All patterns](index.md)
> **Evidence** · 28 claims (20 for, 7 mixed, 1 against) · 13 studies (7 causal, 3 review, 2 qualitative, 1 design), `q1`–`q3` · 6 of 13 report an effect size · 27 claims rest on one study

## Description and scope

A reusable policy for a time-boxed, team-based session in which a narrative mission frames a chain of content puzzles: **narrative briefing → puzzle chain → lock check → debrief and assessment**. Each solved puzzle yields a clue or code. The code is entered into a lock or validator that confirms it and releases the next puzzle. The pattern instantiates the [Game-based Learning](../principles/game-based-learning.md) principle and draws on [Cooperative Learning](../principles/cooperative-learning.md) because teams solve together. The grain is one lesson-length session. It can be repeated across a unit, as in D-UDA, a digital didactic unit that combines an escape room with multisensory games for fifth-grade mathematics. It can also add optional, scored side puzzles to a mandatory sequential core, as in the Eurogame escape room in physics (eEERP) at the University of Veterinary Medicine Hannover.

**No claim in this wiki tests the whole pattern, the narrative framing as a component, or the lock check as a component.** The claims below compare escape rooms with lectures or case-based learning, or report pre-post scores, satisfaction, completion and student comments. Most come from health-professions, software-engineering, database and physics settings. No claim in this wiki tests school-age learners, so treat D-UDA as a design illustration, not as evidence. The conditional policy below is an **untested design proposal**. Use it to gather observations of what each learner can do, not to certify learning because teams "escaped".

## Inputs: establish the design brief

| Field | Record or elicit |
|---|---|
| Learner and starting observation | What each learner can do on the target content before the session: a short individual pre-check is the cheapest observation. Prior teaching on the topic, familiarity with puzzle games, language of play. Preserve unknowns rather than labelling learners `novice` or `advanced`. |
| Context and activities | Setting (`classroom`, `online-instructor-led`, `online-self-paced`, `workplace`), class size, team size, time limit, physical or digital locks, hint policy, who facilitates, how the lock check is validated, and how long the debrief lasts. |
| Learner-valued goal | Ask what learners want from the session and why: fun, practice for an exam, a clinical or job skill. Record where this differs from the designer's objective. Enjoying the game is not the same as wanting the learning goal. |
| Designer objective | What the session is for: a `concept` to be applied, a `procedure` or calculation to be practised, integration of several topics, teamwork, or assessment of competencies. Each needs different puzzles and a different check. |
| Outcome | The observation that will show it: an individual knowledge check after the session, teamwork or reflection ratings, completion and hint logs, and the horizon (`immediate` or `delayed`). |

A request to "make an escape room for this topic" does not specify these inputs. Ask for them before prescribing puzzle count, team size or a time limit. Check that every puzzle needs the target content to be solved. A puzzle that can be solved by guessing, or by one fast teammate, gives the lock check nothing to confirm.

## Sequence and conditional policy

1. **Narrative briefing ([Problem Scenario](../elements/problem-scenario.md)).** Present the story, mission, rules and time limit. Say how locks work, how hints are obtained and what happens when time runs out. Students in one study most often named teamwork as the best aspect and also asked for [more comprehensive briefing and clearer instructions](../claims/escape-room-teamwork-best-aspect.md) [+M]. Pilot students likewise asked for [clearer instructions and more accessible hints](../claims/escape-room-improvement-suggestions.md) [~M]. Proposed dose (untested proposal): a few minutes of briefing with a worked rules example, kept inside the session but outside the puzzle clock. Record team composition.
2. **Puzzle chain (no element page in the wiki yet).** Teams solve a sequential chain of content puzzles. Each answer becomes a clue or code for the next. A [review of 52 studies](../claims/eer-format-survey-52-studies.md) [+M] reports sequential pathways in most (39 of 52), four-to-six-person teams as the largest team-size bracket (24, with smaller and larger brackets also present) and 60-minute limits as typical. It describes common practice, not effect. Proposed support gradient (untested proposal): start with the most accessible puzzles and freely available hints. Place the integrative puzzle last and keep hints available there. In one remote study the [last puzzle was hardest and drew the most hints](../claims/escape-room-team-performance-completion.md) [~W]. A facilitator circulates and samples what each team member says, not only what the team enters.
3. **Lock check ([Immediate Feedback](../elements/immediate-feedback.md)).** Each answer is entered into a lock or validator that instantly confirms it and releases the next clue. Wrong entries return a prompt to re-examine the puzzle, not the answer. Log attempts and hints per puzzle where the platform allows (untested proposal): these are the session's richest process data. No claim in this wiki tests instant lock confirmation separately from the rest of the room, so it supports pacing and logging, not a claim about learning.
4. **Debrief and assessment ([Formative Assessment](../elements/formative-assessment.md)).** Stop play before the check. Run a [debrief](../elements/debrief.md) that links each puzzle to the learning goal and corrects what teams got wrong or skipped. Then give an individual knowledge check and a short reflection survey. For a repeated unit, widen the horizon: add a delayed check and reduce hints and scaffolds in later sessions, for example fewer hints, a longer chain or more open pathways (untested proposal).

| Observation | Discriminating probe | Proposed action, with its uncertainty |
|---|---|---|
| Teams stall early or ask to leave | Ask which puzzle and why; check whether it needs recall across several topics at once. | Simplify or split the puzzle, make hints more accessible, and shorten the chain. Some [students found digital escape rooms overwhelming, with a few quitting within 20–25 minutes](../claims/escape-rooms-overwhelming-cognitive-overload.md) [-M]; the causes were reported by the students, so check them locally. |
| Few teams finish, or the last puzzle absorbs most hints | Read hint and attempt logs per puzzle; compare the time spent on each. | Rebalance the final puzzle or reserve more time for it. In one remote study [about half of the teams (89 of 185) finished and the last puzzle was hardest](../claims/escape-room-team-performance-completion.md) [~W], which the authors read as well balanced. Whether that suits your goal is a local choice. |
| A single member solves everything | Ask each member afterwards to explain one puzzle; sample talk during play. | Assign rotating roles and make some puzzles need parts held by different members (untested proposal). Students in one study suggested [small groups of up to a maximum of six](../claims/escape-room-teamwork-best-aspect.md) [+M]. |
| Teams escape but individual checks are weak | Compare individual check items with the puzzles the team solved. | Treat the escape as an observation of the team. Reteach in the debrief and re-check individually; do not infer individual understanding from completion. |
| Learners report fun but the check shows little gain | Compare pre- and post-check on the same items; ask what the puzzles required. | Redesign puzzles so the content is needed to solve them. Both [escape-room and lecture groups gained from pre-test to post-test](../claims/both-interventions-significant-learning-gains.md) [~M], so a gain alone does not show the format added to it. |
| Learners seem anxious or competitive | Ask privately about stress and what they attribute it to; compare with knowledge scores. | Lower the stakes, soften competition between teams, and keep the time limit visible but not punishing. One review reports [elevated anxiety, and motivation negatively correlated with knowledge acquisition](../claims/escape-room-mental-health-knowledge-anxiety-motivation-tradeoff.md) [~M]. Whether this holds beyond that group is not shown. |

## Choosing configurations from evidence

- For knowledge against lecture, a cluster randomised trial of software engineering students found that, for reviewing topics already taught in the course, an [escape room outperformed a same-length lecture on adjusted post-test knowledge](../claims/escape-room-outperforms-lecture-software-modeling.md) [+M] (r = 0.25, small to medium). That trial also found [significant pre-to-post gains in both groups](../claims/both-interventions-significant-learning-gains.md) [~M]. A crossover study of 30 emergency medicine residents found [significant quiz gains on escape-room content but not on lecture content](../claims/virtual-escape-room-knowledge-gains-over-lecture.md) [+M]. Two comparisons in different settings agree in direction. Neither tests puzzle sequencing, narrative or locks separately.
- For gains without a lecture comparison, pre-post reports include a [remote database escape room](../claims/remote-escape-room-database-learning-gains.md) [+W] (r = 0.69 across four courses), an [interdisciplinary medical escape room](../claims/escape-room-knowledge-gain-medical.md) [+M] (d = 1.29, no control group) and an [uncontrolled pre-post study of the physics Eurogame room](../claims/eerp-significant-knowledge-increase.md) [+M]. These show learners' scores rose after play. They do not show the escape room caused the rise.
- For delayed outcomes, a review reports [scores sustained at a two-week follow-up in a paediatric radiology room](../claims/liu-pediatric-radiology-sustained-retention.md) [+M] and a [sepsis room with retention reported at three months](../claims/sepsis-escape-room-resident-knowledge-retention.md) [+M]. Both come through a review, without a lecture comparison. Do not promise lasting retention.
- For teamwork, a nursing study with digital rooms reports [better cooperative-learning dimensions than lecture, with small-to-medium effects and no difference in group processing](../claims/escape-room-cooperative-learning-gains.md) [+M]. Students also [most often named collaborative teamwork as the best aspect](../claims/escape-room-teamwork-best-aspect.md) [+M]. A review states that [escape rooms improve critical thinking, clinical reasoning, teamwork and soft skills in healthcare students](../claims/escape-rooms-improve-healthcare-student-outcomes.md) [+W]; it prints no effect sizes and notes a lack of randomised trials.
- For motivation, the evidence is mixed. In one comparison with lecture, [residents at one program reported higher motivation for the escape room while those at the other rated the formats equivalently](../claims/escape-room-motivation-program-difference.md) [~M]. Pilot medical students [found digital rooms exciting, engaging and motivating](../claims/escape-rooms-exciting-medical-students.md) [+M]. Satisfaction is not learning.

Do not rank effects across these studies, and do not predict delayed retention from completion or satisfaction. No claim in this wiki tests a version of the same session without the narrative or without the sequential lock, and none tests a delayed individual check against a plain-practice control. Those are the comparisons to look for or run locally.

## Fitting the design to a situation

Ask for three facts when the brief omits them: **what the target learning is** (`concept`, `procedure`, integrated `skill`), **how much the learners already know and how they will be grouped**, and **what the time limit, setting and stakes are**.

| If the brief says… | Then change… | Basis |
|---|---|---|
| `novice` learners, first exposure to the content | Teach the content first and keep the chain short; make hints accessible and puzzles single-topic. The room is for applying, not introducing | [Some medical students found digital rooms overwhelming, with cognitive overload](../claims/escape-rooms-overwhelming-cognitive-overload.md) [-M]; [pilot students asked for clearer instructions and more accessible hints](../claims/escape-room-improvement-suggestions.md) [~M]; teaching first and single-topic puzzles are an untested proposal |
| `advanced` learners, `skill` such as clinical reasoning or code writing | Put an integrative puzzle last and give it a longer share of time and hints | [Last puzzle hardest, with the most hints](../claims/escape-room-team-performance-completion.md) [~W] |
| `classroom`, several teams, one facilitator | Start with teams of about four to six, the largest bracket in the survey, which also reports smaller and larger teams, so team size is a local choice; build a hint route the facilitator can run | [Common format](../claims/eer-format-survey-52-studies.md) [+M]; [students suggested groups of up to six](../claims/escape-room-teamwork-best-aspect.md) [+M] |
| `online-instructor-led` | Use a digital platform that records hints obtained per puzzle, as the platform did in one remote study; keep teams small and run the debrief live (team size and live debrief are untested proposals) | [Hint usage analysed from platform logs in a remote room; last puzzle hardest](../claims/escape-room-team-performance-completion.md) [~W]; [pre-to-post knowledge increase in a remote database room](../claims/remote-escape-room-database-learning-gains.md) [+W] |
| `online-self-paced`, solo learners | Keep the validator and logs, replace team talk with a written explanation per puzzle, and expect no cooperative benefit | untested proposal; no claim in this wiki tests solo play for cooperative-learning outcomes |
| The aim is a `concept` and a lecture is the alternative | Use the room for application after teaching; compare an individual check with the lecture version if you can | [Outperformed lecture on adjusted post-test](../claims/escape-room-outperforms-lecture-software-modeling.md) [+M]; [gains in both groups](../claims/both-interventions-significant-learning-gains.md) [~M] |
| The aim is lasting retention (`workplace` training, exam prep) | Add a delayed individual check and a retrieval follow-up; do not treat the session as the retention plan | [Two-week follow-up](../claims/liu-pediatric-radiology-sustained-retention.md) [+M], without a lecture comparison; the follow-up is an untested proposal |
| The session will be graded or high-stakes | Grade the individual check, not the escape or the time; keep team competition mild | [Anxiety and negative motivation-knowledge correlation](../claims/escape-room-mental-health-knowledge-anxiety-motivation-tradeoff.md) [~M] |
| Only a short slot is available | Cut puzzles, not the debrief and check; aim for a shorter chain rather than a rushed one | untested proposal |
| Optional bonus puzzles are planned | Pilot them and set the score ceiling below the amount learners can realistically reach | untested proposal |

## The evidence by question

Each question links a general claim whose page gathers the studies behind it in one table, a row per distinct study, with those that count against it. No effect is averaged.

- *Do students learn more from an escape room than from a lecture or their usual lessons?* [Students reviewing software modeling through an educational escape room outperform students given a traditional review lecture on a knowledge test (ANCOVA-adjusted post-test, r = 0.25)](../claims/escape-room-outperforms-lecture-software-modeling.md) [+M]
- *Do students know more after an escape room than before it, in studies without a comparison group?* [Reviewed studies, most of them single-group, report higher engagement, motivation, knowledge and confidence among medical students after educational escape rooms](../claims/er-engagement-motivation-knowledge-gains.md) [+W]
- *Does what students learn in an escape room last for weeks or months?* [Pediatric nursing and medical residents' knowledge scores were higher after a sepsis-themed escape room than before it, and stayed higher three months later, in one group with no comparison group reported](../claims/sepsis-escape-room-resident-knowledge-retention.md) [+M]
- *Do escape rooms improve teamwork, or how students rate it?* [Nursing students who played the escape room rated their cooperative learning higher than lecture-taught classes on every dimension except group processing, with small-to-medium effects](../claims/escape-room-cooperative-learning-gains.md) [+M]
- *Do students find an escape room more motivating or enjoyable than ordinary teaching?* [The combined escape room significantly improved learning motivation overall and in the affect and executive volition dimensions, but not in value and expectation](../claims/escape-room-improves-learning-motivation-affect-volition.md) [+M]
- *Do students find escape rooms too hard, too rushed or unclear?* [Some medical students experienced the digital escape rooms as overwhelming, with cognitive overload and a few quitting within 20–25 minutes](../claims/escape-rooms-overwhelming-cognitive-overload.md) [-M]

## Elements and limits

[Problem Scenario](../elements/problem-scenario.md), [Mission-Based Learning](../elements/mission-based-learning.md), [Immediate Feedback](../elements/immediate-feedback.md), [Debrief](../elements/debrief.md), [Formative Assessment](../elements/formative-assessment.md), [Quizzes](../elements/quizzes.md), [Practice](../elements/practice.md) and [In-Class Activities](../elements/in-class-activities.md). The puzzle chain has no element page yet. Principles the pattern draws on: [Game-based Learning](../principles/game-based-learning.md), [Cooperative Learning](../principles/cooperative-learning.md), [Debriefing](../principles/debriefing.md), [Active Learning](../principles/active-learning.md) and [Formative Assessment](../principles/formative-assessment.md).

This pattern fits a bounded session for applying and integrating content that has already been introduced. It is not a way to introduce unfamiliar content, and it is not a substitute for extended inquiry or for drill on procedures that need many repetitions. The cited studies are mostly in healthcare, software engineering, database and physics settings with older learners. Younger learners, other subjects and larger scale are not covered by the claims above. The policy supports observation and design reasoning; no claim in this wiki tests the effect of the whole pattern, the narrative, the lock check or any dose, so settle these locally with individual checks at the stated horizon.

## Phases and elements
<!-- One line per phase: the element it uses. learning-design-spec resolves an element to the packs and components that realise it; a phase whose element the wiki lacks says so. -->
1. **Narrative briefing** (orient): [Problem Scenario](../elements/problem-scenario.md). Presents the story, mission, rules, and time limit that frame the puzzles.
2. **Puzzle chain** (apply): an element the wiki does not have yet (puzzle-chain). Teams solve a sequential chain of content puzzles whose solutions yield clues or codes.
3. **Lock check** (verify): [Immediate Feedback](../elements/immediate-feedback.md). Each answer is entered into a lock or validator that instantly confirms it and releases the next clue.
4. **Debrief and assessment** (consolidate): [Formative Assessment](../elements/formative-assessment.md). A post-activity knowledge check and reflection survey connect the game experience to the learning goals.

## Further evidence, not yet read against this model

Claims that bear on this pattern and that the model above does not yet use. Each marker's direction is the writer's reading and its strength is capped by the claim's recorded evidence.
- [After a physics escape room, on average about 0.44 ± 0.15 of the answers students had not known beforehand were correct at posttest (0.47 ± 0.13 without the heat-engine efficiency question)](../claims/eerp-normalized-knowledge-increase-means.md) [+M]
- [Prisma residents rated the escape room as significantly more attention-holding than the lecture, while UCI ratings did not differ](../claims/escape-room-attention-holding-prisma-only.md) [~M]
- [EM residents' knowledge rose after a virtual escape room but not significantly after a lecture on the same topics, and motivation favoured the escape room at only one of two sites](../claims/virtual-escape-room-knowledge-gains-over-lecture.md) [+M]
- [Qualitative thematic analysis yielded three categories — motivation, group cohesion, and engagement — linked to the escape-room experience](../claims/escape-room-qualitative-motivation-cohesion-engagement.md) [+W]
- [A high school class that learned the history of Earth and life through an escape room gained more on a knowledge test than a class taught by lecture](../claims/escape-room-vs-lecture-high-school-earth-history-knowledge-gains.md) [+M] — attached 2026-12-23 from Alicia Giner-Baixauli et al. (2025), which proposed "Era-by-era escape room for geological time"; tests this page's relationship.
- [In an escape room on Earth history, students linked their recall to the themed rooms that represented geological eras](../claims/students-attribute-recall-to-era-themed-rooms-escape-room.md) [+W] — attached 2026-12-23 from Alicia Giner-Baixauli et al. (2025), which proposed "Era-by-era escape room for geological time".
- [Students in an Earth history escape room reported that the time available was too short to complete the challenges well](../claims/students-report-too-little-time-in-earth-history-escape-room.md) [~W] — attached 2026-12-23 from Alicia Giner-Baixauli et al. (2025), which proposed "Era-by-era escape room for geological time".

## Claims

- [Students' self-assessment accuracy improved after the escape room, with about one-third accurately evaluating their knowledge beforehand rising to nearly half afterwards](../claims/escape-room-improved-self-assessment.md) [+W]
- [Students who completed the escape room achieved higher academic performance than controls, with a small-medium effect](../claims/escape-room-academic-performance-advantage.md) [+W]

## Related Patterns
- [Game-Based Mastery Learning](game-based-mastery-learning.md): gates progress on mastery over a game structure; the escape room is a single time-boxed run with one chain and a shared end.
- [Team Based Learning](team-based-learning.md): organises a course unit around individual and team readiness checks before application; the escape room puts the application inside a narrative game.
- [Problem-Based Learning](problem-based-learning.md): learners define the problem and find resources over a longer span; the escape room sets the puzzles and the answers are checked by a lock.
- [Experiential Learning Cycle](experiential-learning-cycle.md): an experience-then-reflect cycle; the escape room can supply the experience phase, with the debrief as reflection.

## Examples

- [Digital cultural detective games on the Gather.town platform](../designs/digital-cultural-detective-games-gathertown.md)
- [The educational Eurogame escape room in physics (eEERP) at the University of Veterinary Medicine Hannover](../designs/eerp-hannover-physics-escape-room.md)
- [Five-step procedure for conducting educational escape rooms (Abdul Rahim et al.)](../designs/escape-room-conduct-five-steps.md)
- [Educational escape rooms as a fusion of gamification, flipped learning, and problem-based learning](../designs/escape-room-three-methodologies-fusion.md)
- [Eurogame escape room concept: mandatory sequential physics puzzles combined with optional, arbitrary Eurogame puzzles scored by a victory point system](../designs/eurogame-escape-room-concept.md)
- [Gamified escape-room session structure: station route, badges, and reward exchange across sessions](../designs/gamified-station-route-badges-pattern.md)
- ['No Memories' digital escape room for severe mental illness awareness](../designs/no-memories-digital-escape-room-smi.md)
- [Nuclear medicine therapy escape room: a team-based, case-puzzle capstone applying clinical reasoning, dose calculation, and safety decision-making](../designs/nuclear-medicine-therapy-escape-room-capstone.md)
- [Sequential educational escape room structure for a digital learning unit](../designs/sequential-educational-escape-room-dlu.md)
- [Sequential-room adventure structure: tutorial room, concept rooms in progression, and a final debriefing room](../designs/sequential-room-rpg-adventure-structure.md)
- [Use a digital escape room as a supplementary strategy for reinforcing pediatric medication administration content, paired with a structured debriefing](../strategies/digital-escape-room-supplementary-pediatric-strategy.md)
- [Sequence each weekly escape-game set as six puzzles rising from basic recall through conceptual understanding and situational application to integrative reasoning, with hints that guide rather than answer](../strategies/eeg-six-puzzle-difficulty-hierarchy-strategy.md)

## Key Sources
- Aldo Gordillo and Daniel López-Fernández. (2024). Are Educational Escape Rooms More Effective Than Traditional Lectures for Teaching Software Engineering? A Randomized Controlled Trial. IEEE Transactions on Education. https://doi.org/10.1109/TE.2024.3403913
- Baessler F, Hornung TP, Schuster TJ, Hardt N, Felter E, Anzenberger E, Ely DR, Lichtenstein T, Steiner K, Koelkebeck K, Flasbeck V, Spitzer P, Speerforck S, Pinilla S, Khatamzas E, Mueller B, Zafar A. (2025). Game-based learning in undergraduate medical education: evaluation of an interdisciplinary escape room. BMC Medical Education. https://doi.org/10.1186/s12909-025-07990-2
- Rodríguez-Ferrer, J. M., Manzano-León, A., Fernández-Jiménez, C., Aguilar-Parra, J. M., Cangas, A. J. & Luque de la Rosa, A. (2022). The use of digital escape rooms in nursing education. BMC Medical Education. https://doi.org/10.1186/s12909-022-03879-6
- Dimeo SP, Astemborksi C, Smart J, Jones EL. (2022). A Virtual Escape Room versus Lecture on Infectious Disease Content: Effect on Resident Knowledge and Motivation. Western Journal of Emergency Medicine. https://doi.org/10.5811/westjem.2021.12.54010
- Enrique Barra, Sonsoles López-Pernas, Aldo Gordillo, Alejandro Pozo, Andres Muñoz-Arcentales, Javier Conde. (2023). Empowering Database Learning through Remote Educational Escape Rooms. IEEE Internet Computing. https://doi.org/10.1109/MIC.2023.3333199
- López-Belmonte, J.; Segura-Robles, A.; Fuentes-Cabrera, A.; Parra-González, M.E. (2020). Evaluating Activation and Absence of Negative Effect: Gamification and Escape Rooms for Learning. Int. J. Environ. Res. Public Health 17(7), 2224. https://doi.org/10.3390/ijerph17072224
- Mirshahi Arvin, Khanipour-Kencha Ali, Keyvanpour Sogol, Motlagh Maryam Karbasi. (2025). “MORAD ESCAPE”, a novel research-based escape room approach for evaluating research competencies of health professions students. BMC Medical Education. https://doi.org/10.1186/s12909-025-06781-z
- Nowbuth, A. A., and Parmar, V. S. (2024). Escaping the ordinary: a review of escape rooms in medical and veterinary education. BMC Medical Education, 24:1506. https://doi.org/10.1186/s12909-024-06512-w
- Rafi Alireza, Habibi Amin, Kalantarion Masomeh. (2025). Traditional medical education under siege: the revolutionary integration of virtual reality and gamification in medical escape rooms. BMC Medical Education. https://doi.org/10.1186/s12909-025-07367-5
- Sarin Jyoti, Charan Gopal Singh, Bharti Richa, Sharma Sunali, Kaur Ekjot. (2025). Innovative Learning with Escape Rooms in Simulations, Technologies, and Pedagogical Impact in Healthcare Education: An Integrated Review. Annals of African Medicine 24(3):540-548. https://doi.org/10.4103/aam.aam_66_25
- Sascha Albert Bräuninger, Damian Alexander Motz, Matthias Lüpke, Hermann Seifert. (2024). Escape Room combined with European Board Game Concepts for self-adjusted Challenge Levels: An educational Eurogame Escape Room in Physics. [doi:10.48550/arXiv.2406.15454](https://doi.org/10.48550/arXiv.2406.15454)
- Tekin Murat, Korkmaz Güneş, Kılınçarslan Mehmet Göktuğ, Toraman Çetin, Tekeş Ender, Çelik Taylan, Akar Sacide Güzin Mazman, Alakurt Turgay, Saygılı Emre Sedar, Alimoğlu Mustafa Kemal, Yurdal Mustafa Onur, Akdikmen Yiğit. (2026). Digital escape rooms in medical education: Lessons learned from design and pilot implementation. BMC Medical Education. https://doi.org/10.1186/s12909-026-09005-0
