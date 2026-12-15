---
type: strategy
id: ivr-sms-daily-prompt-spaced-questions-strategy
title: Deliver spaced-education refresher training via daily SMS prompts and participant-initiated IVR calls on simple phones
description: "An implementable recipe: send a daily SMS prompt asking if the learner is ready; when the learner texts back, the system immediately calls with recorded audio questions; the learner answers by keypad and hears detaile..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-09
sources:
  - id: diedhiou-a-2015
    resource: "https://doi.org/10.9745/GHSP-D-14-00220"
    title: "Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R. (2015). Successful mLearning Pilot in Senegal: Delivering Family Planning Refresher Training Using Interactive Voice Response and SMS. Global Health: Science and Practice. https://doi.org/10.9745/GHSP-D-14-00220"
    author: Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R
---

# Deliver spaced-education refresher training via daily SMS prompts and participant-initiated IVR calls on simple phones

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (5 for, 1 against) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
An implementable recipe: send a daily SMS prompt asking if the learner is ready; when the learner texts back, the system immediately calls with recorded audio questions; the learner answers by keypad and hears detailed explanations after each answer, correct or incorrect. Learners may "answer between 0 to 4 questions a day based on their preference and availability", and questions repeat until answered correctly twice before retirement. A printed copy of course content is provided on completion.

## Design Implications

### Context
#### Requirements
- A 3-hour orientation for participants on using the system
- A telephony contract allowing free texts and unlimited system calls to participants
#### Constraints
- Requires adequate cellular network coverage; rural participants reported more reception issues

### Target Learners
- health workers with simple mobile phones and low literacy

### Target Learning Goals
- refresher training on family planning clinical content

### Affordances
- [Spaced Education Qstream Approach](../designs/spaced-education-qstream-approach.md)

## Claims

- [The IVR mLearning system was feasible: all 20 participants completed the course, most within 5 weeks](../claims/ivr-mlearning-feasibility-all-completed.md) [+W]
- [IVR-based mobile refresher training significantly increased health workers' knowledge of contraceptive side effects and misconceptions](../claims/ivr-mlearning-increased-contraceptive-knowledge-senegal.md) [+W]
- [Knowledge gains from the IVR mLearning course persisted 10 months after training without further reinforcement](../claims/knowledge-gains-persisted-10-months-ivr-mlearning.md) [+W]
- [Participants engaged with the mobile course mostly outside working hours, suggesting no disruption to service delivery](../claims/mlearning-calls-outside-working-hours.md) [+W]
- [Poor cellular network reception was the most common problem, with 30% of participants reporting dropped IVR calls](../claims/network-reception-dropped-calls-limitation.md) [-W]
- [Participants found the IVR mLearning course acceptable, with 90% reporting they learned the same or more than in a conventional course](../claims/participant-acceptance-ivr-mlearning.md) [+W]

## Related Patterns
- [Spaced Learning](../patterns/spaced-learning.md): carries out the whole pattern

## Related Strategies

- [Integrate IVR as warmup or refresher training with self-guided or peer-to-peer debriefs followed by facilitated large-group debriefing](ivr-warmup-refresher-self-guided-debrief-strategy.md)

## Examples
-

## Key Sources
- Diedhiou A, Gilroy KE, Cox CM, Duncan L, Koumtingue D, Pacqué-Margolis S, Fort A, Settle D, Bailey R. (2015). Successful mLearning Pilot in Senegal: Delivering Family Planning Refresher Training Using Interactive Voice Response and SMS. Global Health: Science and Practice. https://doi.org/10.9745/GHSP-D-14-00220
