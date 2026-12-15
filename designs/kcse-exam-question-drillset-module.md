---
type: design
id: kcse-exam-question-drillset-module
title: KCSE-targeted drill module built from exam questions expanded into large randomized drillsets with graded difficulty
description: "The tutor-web module targeting the KCSE national exam was built by taking questions from an example exam and writing a computer program for each question, generating \"drill sets of 100 drill items for each question.\"..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: g-stefansson-2022
    resource: "https://libraries.tutor-web.net/"
    title: "G. Stefansson, J. Lentin, A. H. Jonsdottir, E. Eiríksson, A. Kristjánsson. (2022). Mathematics and Incentives in the Slums. https://libraries.tutor-web.net/"
    author: G. Stefansson, J. Lentin, A. H. Jonsdottir, E. Eiríksson, A. Kristjánsson
---

# KCSE-targeted drill module built from exam questions expanded into large randomized drillsets with graded difficulty

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The tutor-web module targeting the KCSE national exam was built by taking questions from an example exam and writing a computer program for each question, generating "drill sets of 100 drill items for each question." When some exam questions proved far too easy or far too difficult, new batches of deliberately easy and harder drills were added, and items extending the national curriculum were included, designed to be self-explanatory but requiring new thinking, with detailed answers provided after incorrect responses.

## Design Implications

### Context
#### Requirements
- A computer program per exam question to generate drill items in large numbers
- Random-number generation of items to avoid direct repetition
- Detailed explanations shown immediately after an answer is chosen
#### Constraints
- Initially all secondary school drills were based on a single exam, and some of those exam questions were far too easy or far too difficult
- The tablet reward is expensive, so curriculum-extending drills were added to require considerable work

### Target Learners
- secondary school students preparing for the KCSE national exam in Kenya

### Learning Goals
- passing the KCSE national exam and general mathematical thinking beyond rote learning

### Claims
- Tutor Web Library Model Smileycoin [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Drill exam items** (practice): [Drill & Practice](../elements/drill-practice.md). Answers randomly generated drill items built from each example-exam question.
2. **Read detailed answers** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Sees detailed explanations immediately after choosing a response.
3. **Move up difficulty** (progression): no wiki element named. Advances from deliberately easy drills into harder batches as difficulty is graded.
4. **Extend beyond the exam** (transfer): no wiki element named. Works curriculum-extending items that are self-explanatory but require new thinking.

## Related Designs
- 

## Examples
-

## Key Sources
- G. Stefansson, J. Lentin, A. H. Jonsdottir, E. Eiríksson, A. Kristjánsson. (2022). Mathematics and Incentives in the Slums. https://libraries.tutor-web.net/
