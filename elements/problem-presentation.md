---
type: element
id: problem-presentation
title: Problem Presentation
description: Learners are introduced to a real-world problem to analyze and solve.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-29
---

# Problem Presentation

> **Element** · [All elements](index.md)
> **Evidence** · 6 claims (4 for, 2 mixed) · 16 studies (5 quant-synthesis, 4 theoretical, 3 causal, 2 review, 1 associational, 1 design), `q1`–`q4` · 6 of 16 report an effect size · 1 claim rests on one study

## Description
Problem presentation is the instructional element in which learners are confronted with an authentic, ill-structured problem before receiving instruction on how to solve it. The problem functions as the organizing stimulus for inquiry: it activates prior knowledge, creates a need to know, and situates subsequent learning in a meaningful context. It is the opening move of [Problem-Based Learning](../patterns/problem-based-learning.md) and [Goal-Based Scenarios](../patterns/anchored-instruction.md), where the quality of the problem largely determines the quality of the learning that follows.

## Design Implications

A well-presented problem engages learners in authentic problem-solving by making the task feel consequential and by requiring them to identify what they need to learn rather than applying a pre-taught procedure [Courses built around whole tasks with the 4C/ID model went with higher performance on average in one meta-analysis of mostly quasi-experiments, but no study recorded here isolates whole-task practice as the cause of better transfer](../claims/whole-task-performance-improves-transfer.md) [+W]. The presentation should specify the problem context, constraints, and success criteria while deliberately withholding the solution path. Because learners must analyze the situation before acting, prompting them to articulate their reasoning during analysis strengthens conceptual understanding [Self-explanation improves conceptual understanding.](../claims/self-explanation-improves-conceptual-understanding.md) [+S].

### Context
#### Requirements
- An authentic problem with realistic complexity, constraints, and stakes — drawn from professional practice where possible
- Clear roles, deliverables, and success criteria so learners know what "solving" means
- Access to resources and scaffolds ([Coaching](coaching.md), reference materials) appropriate to learners' prior knowledge
- A mechanism for learners to surface learning needs — e.g., structured discussion or [Check-Ins](../principles/check-ins.md)

#### Constraints
- Ill-structured problems impose heavy extraneous load on novices; without scaffolding, unguided problem presentation produces minimal learning compared with guided instruction [Minimal guidance is less effective for novices than explicit instruction](../claims/minimal-guidance-less-effective-for-novices.md) [~M]
- Problems that are authentic but far outside learners' experience can frustrate rather than motivate; the expertise-reversal pattern means guidance must increase as prior knowledge decreases [Worked-example guidance becomes less effective as learner expertise increases.](../claims/worked-examples-less-effective-with-expertise.md) [~M]
- If the problem is presented without follow-up instruction or debriefing, learners may entrench misconceptions [-M]
- Time-intensive: problem design, facilitation, and assessment all cost more than expository presentation

### Target Learners
- Advanced learners in professional fields (business, law, medicine, engineering, STEM) who have enough domain knowledge to analyze a problem productively
- Learners preparing for transfer to real practice, where problems arrive without labels or pre-taught procedures
- Less suitable for complete novices, who lack the knowledge base to benefit from unstructured problem analysis [Worked-example guidance becomes less effective as learner expertise increases.](../claims/worked-examples-less-effective-with-expertise.md) [~M]

### Target Learning Goals
- Problem-solving and diagnostic reasoning: analyzing ambiguous situations and formulating solution strategies
- Knowledge application: connecting concepts to authentic contexts rather than recalling them in isolation
- Self-directed learning: identifying gaps and pursuing needed information
- Collaboration and communication when problems are tackled in teams

### Affordances
- [Problem-Based Learning](../principles/problem-based-learning.md) — problem presentation is the initiating element of this principle; the problem precedes and drives all instruction rather than following it
- [Situated Learning](../theories/situated-learning.md) — presenting a problem embedded in a realistic context grounds knowledge in the situations of its use, supporting transfer to professional practice
- [Activation](../principles/activation.md) — a well-chosen problem forces learners to retrieve and mobilize prior knowledge before new instruction begins
- [Cognitive Load Management](../principles/cognitive-load-management.md) — the presenter controls complexity, scaffolds, and resource availability, shaping how much of the problem's load learners must carry unaided

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [A reasoning-oriented LLM outperformed a standard LLM on scenario quality and feasibility of generated design problems, with no differences on alignment, cognitive complexity, or clarity](../claims/reasoning-llm-outperforms-standard-on-dp-quality.md) [+W]

## The evidence by question
- *Should learners attempt a problem before the idea is taught, and what must the teaching afterwards do?* [Productive Failure Improves Conceptual Learning](../claims/productive-failure-improves-conceptual-learning.md) [+S]
- *How much guidance do novices need inside a problem-centred design?* [Minimal guidance is less effective for novices than explicit instruction](../claims/minimal-guidance-less-effective-for-novices.md) [~S]

## Related Elements
- [Case Study](case-study.md) — a related element that presents an already-analyzed situation; problem presentation differs in that the resolution is unknown and learner-driven
- [Inquiry-Based Learning](inquiry-based-learning.md) — the questioning process the presented problem is meant to trigger
- [Problem Scenarios](problem-scenario.md) — the narrative framing device often used to deliver the problem
- [Challenge Identification](challenge-identification.md) — the analytic step learners perform on the presented problem
- [Coaching](coaching.md) — the facilitation element that keeps problem analysis productive

## Patterns That Use This Element
- [Problem-Based Learning](../patterns/problem-based-learning.md) — the problem is the first and organizing event of the entire cycle
- [Goal-Based Scenarios](../patterns/anchored-instruction.md) — the problem is framed as a mission or goal the learner must pursue within a simulated environment
- [Case-Based Learning](../patterns/case-based-learning.md) — cases supply the authentic problem context for analysis and discussion

## Examples

**[Harvard Business School Case Method](https://www.hbs.edu/mba/academic-experience/Pages/the-hbs-case-method.aspx)** — Students receive a real business dilemma before class and must arrive at a defensible position; class discussion replaces lecture as the primary learning mechanism.

**[Maastricht University PBL](https://www.maastrichtuniversity.nl/education/problem-based-learning)** — A whole curriculum built on presenting authentic problems to small groups, who formulate learning goals and self-direct their study before reconvening.

**[Goal-Based Scenarios (Schank)](https://www.learndev.org/dl/France24/Schank.PDF)** — Simulated missions (e.g., "Sickle Cell Counselor") in which learners are given a role and a goal that can only be achieved by acquiring targeted knowledge and skills.
- [Situate learners in problematic situations with not-quite-defined questions across 15 technological, cognitive and ethical activities](../strategies/problematic-situations-15-activities-strategy.md)
- [Replace textbook problems with authentic real-world problems that require deciding what information is needed and justifying assumptions](../strategies/authentic-real-world-problems-strategy.md)

## Key Sources
- Hmelo-Silver, C. E. (2004). Problem-based learning: What and how do students learn? *Educational Psychology Review, 16*(3), 235–266. [doi:10.1023/B:EDPR.0000034022.16470.f3](https://doi.org/10.1023/B:EDPR.0000034022.16470.f3)
- Merrill, M. D. (2002). First principles of instruction. *Educational Technology Research and Development, 50*(3), 43–59. [doi:10.1007/BF02505024](https://doi.org/10.1007/BF02505024)
- Schank, R. C., Berman, T. R., & Macpherson, K. A. (1999). Learning by doing. In C. M. Reigeluth (Ed.), *Instructional-design theories and models: Vol. II* (pp. 161–181). Erlbaum.
- Kolodner, J. L., Camp, P. J., Crismond, D., Fasse, B., Gray, J., Holbrook, J., Puntambekar, S., & Ryan, M. (2003). Problem-based learning meets case-based reasoning in the middle-school science classroom. *Journal of the Learning Sciences, 12*(4), 495–547. [doi:10.1207/s15327809jls1204_2](https://doi.org/10.1207/s15327809jls1204_2)
