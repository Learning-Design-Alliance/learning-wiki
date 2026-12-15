---
type: design
id: peer-customer-pairing-mechanism
title: "Peer-customer mechanism: students pitch problems and serve as customers for other teams' projects"
description: Peer-customers is a customer-pairing mechanism for hands-on final projects in which each student pitches one personal problem and a portion of pitches are chosen by student voting and instructor curation.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: edward-jay-wang-2024
    resource: "https://arxiv.org/abs/2409.08299"
    title: "Edward Jay Wang. (2024). Using Peer-Customers to Scalably Pair Student Teams with Customers for Hands-on Curriculum Final Projects. arXiv. https://arxiv.org/abs/2409.08299"
    author: Edward Jay Wang
---

# Peer-customer mechanism: students pitch problems and serve as customers for other teams' projects

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Peer-customers is a customer-pairing mechanism for hands-on final projects in which each student pitches one personal problem and a portion of pitches are chosen by student voting and instructor curation. Each development team is paired with a peer-customer who is in the class but not on the team: "students within the class will pitch one problem that they wish someone in the class would make a solution to solve for them." The dissociation forces teams to practice customer needs assessment, testing, and surveying, and the mechanism scales because the number of peer-customers is proportional to enrollment. It was prototyped in an introductory physical prototyping course across two offerings with N=29 and N=35 students.

## Design Implications

### Context
#### Requirements
- Each development team should have exactly one student acting as a peer-customer for another team, so teams retain enough non-customer members during in-class activities
- Peer-customer selection should occur after the initial add/drop period to reduce risk of a customer dropping the class
#### Constraints
- Not a perfect replica of a real-world paying customer
- May not be appropriate for courses focused deeply on customer discovery, need finding, and new product ideation, since the customer arrives with a defined need

### Target Learners
- undergraduate students in hands-on design-oriented courses with team final projects

### Learning Goals
- customer needs assessment
- designing solutions for a real client
- system testing against customer-defined metrics

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pitch a problem** (surface needs): [Problem Presentation](../elements/problem-presentation.md). Each student pitches one personal problem they want a classmate-built solution for.
2. **Select pitches** (choose projects): no wiki element named. Student voting plus instructor curation decide which pitched problems become team projects.
3. **Pair with peer-customer** (assign customers): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Each team is paired with a peer-customer from the class who sits outside the team.
4. **Assess needs** (elicit requirements): [Team-Based Inquiry](../elements/team-based-inquiry.md). Teams work with their dissociated peer-customer to practice customer needs assessment and surveying.
5. **Build the solution** (construct solution): [Collaborative Problem-Solving](../elements/collaborative-problem-solving.md). Teams design and build a hands-on final-project solution for their real client.
6. **Test against metrics** (verify system): [Experimentation](../elements/experimentation.md). Teams run system testing against the metrics their peer-customer has defined.

## Related Designs
- 

## Examples
-

## Key Sources
- Edward Jay Wang. (2024). Using Peer-Customers to Scalably Pair Student Teams with Customers for Hands-on Curriculum Final Projects. arXiv. https://arxiv.org/abs/2409.08299
