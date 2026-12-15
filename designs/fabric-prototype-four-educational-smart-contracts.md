---
type: design
id: fabric-prototype-four-educational-smart-contracts
title: Hyperledger Fabric prototype with four educational smart contracts
description: A working prototype built on Hyperledger Fabric with 4 peer nodes belonging to four different institutions.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: fuan-xiao-2026
    resource: "https://doi.org/10.1186/s41239-026-00618-5"
    title: "Fuan Xiao, Jiahui Huang, Jia-Xin Huang, Huali Ren and Lang Li. (2026). Integrating LLM with consortium blockchain for personalized and verifiable online education in higher education. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00618-5"
    author: Fuan Xiao, Jiahui Huang, Jia-Xin Huang, Huali Ren and Lang Li
---

# Hyperledger Fabric prototype with four educational smart contracts

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A working prototype built on Hyperledger Fabric with 4 peer nodes belonging to four different institutions. It implements four core smart contracts—EnrollmentContract, AssessmentContract, CertificationContract, and IdentityContract—covering "course registration, automatic grading, certificate issuance, and decentralized identity management". The on-chain data model includes StudentProfile, EnrollmentRecord, GradeRecord (preserving all regrade history), and Certificate records; large content such as feedback text is stored off-chain with hashes on-chain.

## Design Implications

### Context
#### Requirements
- Instructor identity must hold restricted grading permissions for grade records to be accepted by the contract
#### Constraints
- The prototype does not include a fully functional user interface; interactions are scripted to represent multiple users and actions
- Grading used simple keyword matching against an expected answer rather than a full AI grader

### Target Learners
- online higher-education students

### Learning Goals
- enrollment, assessment, and credential workflows with verifiable records

### Claims

- [Educational smart contracts execute in 21–49 ms with certification the costliest and the only human-approved contract](../claims/smart-contract-execution-21-49ms-certification-costliest.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enroll** (register): no wiki element named. Registers the student for the course through the EnrollmentContract, creating an on-chain EnrollmentRecord.
2. **Assessment** (grade): [Assess performance](../elements/assess-performance.md). Submits work that the AssessmentContract grades automatically against an expected answer.
3. **Feedback and regrades** (correct): no wiki element named. Receives feedback stored off-chain, with any regrades preserved in the GradeRecord history.
4. **Certification** (credential): no wiki element named. Earns a certificate issued by the CertificationContract once human approval is granted.

## Related Designs
- 

## Examples
-

## Key Sources
- Fuan Xiao, Jiahui Huang, Jia-Xin Huang, Huali Ren and Lang Li. (2026). Integrating LLM with consortium blockchain for personalized and verifiable online education in higher education. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-026-00618-5
