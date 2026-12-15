---
type: design
id: guided-llm-six-rule-family-protocol
title: Six-family guided LLM-use protocol operationalizing scaffolding, help-seeking, self-regulation, and AI-literacy principles
description: "The guided-use protocol is a student-facing training and rule set delivered before Topic 2 with weekly reminders, framing the model as \"a fallible tutor rather than an answer source\" and emphasizing \"explanation-seeki..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: mohammad-amanlou-2026
    resource: "https://github.com/MohammadAmanlou/Guided-LLM-Scaffolding"
    title: "Mohammad Amanlou, Yasaman Amou-Jafari, Fereshte Bagheri, Fatemeh Boloukazari, Mehrad Liviyan, Elahe Khodaverdi Nadrabadi, Shahab Sherafat, Behnam Bahrak. (2026). Beyond Access: Guided LLM Scaffolding for Independent Learning in Undergraduate Statistics. Proceedings of the 34th International Conference on Computers in Education. https://github.com/MohammadAmanlou/Guided-LLM-Scaffolding"
    author: Mohammad Amanlou, Yasaman Amou-Jafari, Fereshte Bagheri, Fatemeh Boloukazari, Mehrad Liviyan, Elahe Khodaverdi Nadrabadi, Shahab Sherafat, Behnam Bahrak
---

# Six-family guided LLM-use protocol operationalizing scaffolding, help-seeking, self-regulation, and AI-literacy principles

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The guided-use protocol is a student-facing training and rule set delivered before Topic 2 with weekly reminders, framing the model as "a fallible tutor rather than an answer source" and emphasizing "explanation-seeking, stepwise help , verification, and ethical use." It defines six observable rule families: R1 process-over-answer, R2 concept tutoring, R3 stepwise-hint seeking, R4 active practice and retrieval, R5 verification and calibrated trust, and R6 ethical/no-help use. The authors describe it as translating established learning-science principles into transcript-codeable LLM-use behaviors rather than a generic prompting template.

## Design Implications

### Context
#### Requirements
- Explicit slide-based orientation with examples of productive and unproductive prompts before LLM use begins, plus weekly reminders
#### Constraints
- The same LLM platform and model were used in both LLM-access conditions; guidance differed through training and rules rather than a separate model or hard-coded guided mode

### Target Learners
- second-semester Electrical Engineering and Computer Engineering undergraduates

### Learning Goals
- probabilistic reasoning including conditional probability, Bayes' theorem, random variables, and distributions

### Claims
- [Guided Llm Training Raises Rule Following Compliance](../claims/guided-llm-training-raises-rule-following-compliance.md) [+M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): operationalizing a policy for LLM-as-tutor use in which the model is framed as a fallible tutor that gives process guidance and stepwise hints rather than answers, keeps the learner doing the reasoning through concept tutoring and active practice, and pairs assisted help with verification and calibrated trust of outputs

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Orientation** (prepare): [Provide guidance](../elements/provide-guidance.md). Attend a slide-based orientation with examples of productive and unproductive prompts before any LLM use begins.
2. **Weekly reminders** (reinforce): no wiki element named. Receive weekly reminders of the six rule families after the protocol is delivered before Topic 2.
3. **Tutor-framed help-seeking** (guide): [Guided Practice](../elements/guided-practice.md). Seek explanations and stepwise hints from the LLM, which is framed as a fallible tutor rather than an answer source.
4. **Active practice** (practice): [Practice](../elements/practice.md). Keep doing the reasoning through concept tutoring and active practice and retrieval instead of taking answers.
5. **Verification** (verify): no wiki element named. Check LLM outputs and calibrate trust in them rather than accepting them.
6. **Ethical no-help use** (restrain): no wiki element named. Work without LLM help where the rules require ethical, no-help use.

## Related Designs
- 

## Examples
-

## Key Sources
- Mohammad Amanlou, Yasaman Amou-Jafari, Fereshte Bagheri, Fatemeh Boloukazari, Mehrad Liviyan, Elahe Khodaverdi Nadrabadi, Shahab Sherafat, Behnam Bahrak. (2026). Beyond Access: Guided LLM Scaffolding for Independent Learning in Undergraduate Statistics. Proceedings of the 34th International Conference on Computers in Education. https://github.com/MohammadAmanlou/Guided-LLM-Scaffolding
