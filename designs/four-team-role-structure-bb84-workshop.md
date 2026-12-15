---
type: design
id: four-team-role-structure-bb84-workshop
title: Four-team role structure with a doubled eavesdropper team and seven sequenced tasks
description: The workshop organizes students into role-based teams that jointly operate and attack one shared QKD system.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: adrian-nugraha-utama-2020
    resource: "https://arxiv.org/abs/1911.02565v2"
    title: "Adrian Nugraha Utama, Jianwei Lee, and Mathias Alexander Seidler. (2020). A Hands-On Quantum Cryptography Workshop For Pre-University Students. arXiv:1911.02565v2 [physics.ed-ph]. https://arxiv.org/abs/1911.02565v2"
    author: Adrian Nugraha Utama, Jianwei Lee, and Mathias Alexander Seidler
---

# Four-team role structure with a doubled eavesdropper team and seven sequenced tasks

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The workshop organizes students into role-based teams that jointly operate and attack one shared QKD system. "The students are divided into four teams corresponding to Alice, Bob and Eve (two teams)." Eve is split into Eve-classical and Eve-quantum because she "had to acquire the same knowledge as Alice and Bob, in addition to hacking the protocol." "Each team consists of 3-5 members" with a facilitator assigned to each group, and seven tasks spanning channel building, key generation, encryption, eavesdropping, and message cracking are completed within three hours.

## Design Implications

### Context
#### Requirements
- A facilitator per group; pre-assembled and pre-aligned optical components; pre-written programs for the classical channel
#### Constraints
- More students were assigned to Eve because the workshop duration limited what each team could accomplish; teams only experience their own tasks unless time is allocated for exchange at the end

### Target Learners
- pre-university students aged 15 to 19

### Learning Goals
- assembling and operating a QKD system
- eavesdropping on quantum and classical channels
- cracking an encrypted secret message collaboratively

### Claims
- [Bb84 Workshop Student Feedback](../claims/bb84-workshop-student-feedback.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Join a role team** (assign roles): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Students are split into four role teams — Alice, Bob, and two Eves — each with a facilitator, to jointly operate and attack one shared QKD system.
2. **Build and run the channels** (construct): [In-Class Activities](../elements/in-class-activities.md). Teams complete the channel-building, key-generation, and encryption tasks on the pre-aligned optical and classical setup.
3. **Eavesdrop on the channels** (attack): no wiki element named. The Eve teams intercept the quantum and classical channels, having first learned what Alice and Bob know.
4. **Crack the secret message** (solve): [Collaborative Learning](../elements/collaborative-learning.md). Teams work together to break the encryption and reveal the hidden message.
5. **Exchange across teams** (share): no wiki element named. If time allows, teams explain the tasks they ran to the other role teams at the end.

## Related Designs
- 

## Examples
-

## Key Sources
- Adrian Nugraha Utama, Jianwei Lee, and Mathias Alexander Seidler. (2020). A Hands-On Quantum Cryptography Workshop For Pre-University Students. arXiv:1911.02565v2 [physics.ed-ph]. https://arxiv.org/abs/1911.02565v2
