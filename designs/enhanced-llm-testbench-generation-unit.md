---
type: design
id: enhanced-llm-testbench-generation-unit
title: Enhanced LLM-aided testbench generation unit with self-checking golden reference model
description: This unit teaches students to build an end-to-end testbench generation workflow producing a self-checking simulation result by pairing LLM-generated test patterns with an independent Python golden reference model.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: weihua-xiao-2026
    resource: "https://arxiv.org/abs/2603.17296"
    title: "Weihua Xiao, Jason Blocklove, Matthew DeLorenzo, Johann Knechtel, Ozgur Sinanoglu, Kanad Basu, Jeyavijayan Rajendran, Siddharth Garg, Ramesh Karri. (2026). GUIDE: GenAI Units In Digital Design Education. https://arxiv.org/abs/2603.17296"
    author: Weihua Xiao, Jason Blocklove, Matthew DeLorenzo, Johann Knechtel, Ozgur Sinanoglu, Kanad Basu, Jeyavijayan Rajendran, Siddharth Garg, Ramesh Karri
---

# Enhanced LLM-aided testbench generation unit with self-checking golden reference model

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
This unit teaches students to build an end-to-end testbench generation workflow producing a self-checking simulation result by pairing LLM-generated test patterns with an independent Python golden reference model. "The lab follows a 5-step pipeline" taking the NL description and Verilog design-under-test as inputs, generating test patterns and a testbench skeleton with an LLM, computing expected outputs with a golden model, and inserting self-checking logic that reports pass/fail. The article notes this is easy to grade while reflecting whether the workflow runs end-to-end.

## Design Implications

### Context
#### Requirements
- Students submit a testbench with test patterns, a Python golden reference implementation, a pattern file with expected outputs, and a simulation log showing compilation and the final pass/fail summary
#### Constraints
- 

### Target Learners
- students in digital design and verification courses

### Learning Goals
- building self-checking testbenches that automatically report pass/fail

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Provide inputs** (input): no wiki element named. Start from the NL description and the Verilog design-under-test.
2. **Generate with LLM** (generate): no wiki element named. Have the LLM produce test patterns and a testbench skeleton.
3. **Compute golden outputs** (reference): no wiki element named. Compute expected outputs with the independent Python golden reference model.
4. **Insert self-checking** (check): no wiki element named. Add logic so the simulation automatically reports pass/fail.
5. **Submit deliverables** (submit): [Submission](../elements/submission.md). Hand in the testbench, golden reference implementation, pattern file, and simulation log.
6. **End-to-end grading** (assess): [Assess performance](../elements/assess-performance.md). The submission is graded on whether the workflow runs end-to-end.

## Related Designs
- 

## Examples
-

## Key Sources
- Weihua Xiao, Jason Blocklove, Matthew DeLorenzo, Johann Knechtel, Ozgur Sinanoglu, Kanad Basu, Jeyavijayan Rajendran, Siddharth Garg, Ramesh Karri. (2026). GUIDE: GenAI Units In Digital Design Education. https://arxiv.org/abs/2603.17296
