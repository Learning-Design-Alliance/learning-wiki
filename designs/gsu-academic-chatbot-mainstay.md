---
type: design
id: gsu-academic-chatbot-mainstay
title: "Non-generative AI academic chatbot with TA-supported knowledge base and #quizme practice function"
description: A text-based chatbot with non-generative AI capability that sent 2-3 scheduled, customized messages per week (about 40 per semester) to students in large online courses.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: meyer-2026
    resource: "https://edworkingpapers.com/ai22-564"
    title: "Meyer, Katharine, Lindsay C. Page, Catherine Mata, Eric N. Smith, B. Tyler Walsh, C. Lindsey Fifield, Michelle Tyson, Amy Eremionkhale, Michael Evans, Shelby Frost, and Eye Eoun Jung. (2026). Let's Chat: Leveraging Chatbot Outreach for Improved Course Performance (NBER Working Paper No. 35397). National Bureau of Economic Research. [doi:10.3386/w35397](https://doi.org/10.3386/w35397). Also released as EdWorkingPaper 22-564, Annenberg Institute at Brown University: https://edworkingpapers.com/ai22-564"
    author: Meyer, Katharine, Lindsay C. Page, Catherine Mata, Eric N. Smith, B. Tyler Walsh, C. Lindsey Fifield, Michelle Tyson, Amy Eremionkhale, Michael Evans, Shelby Frost, and Eye Eoun Jung
---

# Non-generative AI academic chatbot with TA-supported knowledge base and #quizme practice function

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A text-based chatbot with non-generative AI capability that sent 2-3 scheduled, customized messages per week (about 40 per semester) to students in large online courses. Messages provided "timely reminders about course requirements", customized feedback on individual progress, connections to academic supports, and an additional communication channel. When students texted in, the bot responded from a pre-programmed knowledge base; low-probability matches were flagged to the course TA, whose manual responses updated the knowledge base. A #quizme function in Government let students request multiple-choice practice quizzes before exams.

## Design Implications

### Context
#### Requirements
- Faculty buy-in and a course TA embedded in both the course and chatbot administration to maintain the knowledge base and review bot responses daily for quality control
- Students opted in to receiving text-based communication from the university
#### Constraints
- The #quizme function was deployed only in Government, since Microeconomics did not have exams
- Messages required timely gradebook information from the TA to customize outreach to students' performance each week

### Target Learners
- Undergraduate students in large-enrollment, asynchronous online courses at a minority-serving public university

### Learning Goals
- Course engagement and assignment completion
- Course performance and completion
- Connection to academic supports such as tutoring

### Claims
- [Chatbot Outreach Increases Ab Grades](../claims/chatbot-outreach-increases-ab-grades.md) [+M]
- [Chatbot Increases Tutoring Attendance](../claims/chatbot-increases-tutoring-attendance.md) [+M]

## Patterns Used
- [Mentor Support in Self-Paced Online Learning](../patterns/mentor-support-in-self-paced-online-learning.md): supporting learners in large asynchronous online courses through proactive, progress-customized outreach (scheduled messages triggered by gradebook signals) and on-demand help, with automated bot outreach dividing the work with a human TA who takes over unmatched queries and maintains the knowledge base

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scheduled outreach** (Nudge & inform): [Provide Feedback](../elements/provide-feedback.md). Receives 2-3 scheduled, customized texts per week with reminders and feedback on individual progress.
2. **Text in a question** (Ask & get answered): no wiki element named. Texts the bot and gets an answer drawn from the pre-programmed knowledge base.
3. **TA takeover** (Escalate & resolve): no wiki element named. Gets a manual response from the course TA when the bot's match is a low-probability one.
4. **Request practice quiz** (Practice before exams): [Quizzes](../elements/quizzes.md). Texts #quizme to request multiple-choice practice quizzes before exams.
5. **Connect to supports** (Link to help): no wiki element named. Is pointed to academic supports such as tutoring through the bot's outreach.

## Related Designs

- [Custom-built online waves module with simulations integrated with a chatbot](waves-module-simulations-integrated-chatbot.md)

## Examples
-

## Key Sources
- Meyer, Katharine, Lindsay C. Page, Catherine Mata, Eric N. Smith, B. Tyler Walsh, C. Lindsey Fifield, Michelle Tyson, Amy Eremionkhale, Michael Evans, Shelby Frost, and Eye Eoun Jung. (2026). Let's Chat: Leveraging Chatbot Outreach for Improved Course Performance (NBER Working Paper No. 35397). National Bureau of Economic Research. [doi:10.3386/w35397](https://doi.org/10.3386/w35397). Also released as EdWorkingPaper 22-564, Annenberg Institute at Brown University: https://edworkingpapers.com/ai22-564
