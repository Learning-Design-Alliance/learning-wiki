---
type: strategy
id: human-ai-division-of-labor-mcq-generation
title: "Allocate human and AI effort by dimension type: automate explicit-criteria dimensions, retain human review for pedagogical judgment"
description: "The article's central design recommendation is a principled division of labor: agentic AI with retrieval grounding and computational tools can serve as scalable first-line quality control for dimensions grounded in ex..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
sources:
  - id: xiaojing-duan-2026
    resource: "https://arxiv.org/abs/2604.03926"
    title: "Xiaojing Duan, Frederick Nwanganga, and Chaoli Wang. (2026). CODE-GEN: A Human-in-the-Loop RAG-Based Agentic AI System for Multiple-Choice Question Generation. https://arxiv.org/abs/2604.03926"
    author: Xiaojing Duan, Frederick Nwanganga, and Chaoli Wang
---

# Allocate human and AI effort by dimension type: automate explicit-criteria dimensions, retain human review for pedagogical judgment

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The article's central design recommendation is a principled division of labor: agentic AI with retrieval grounding and computational tools can serve as scalable first-line quality control for dimensions grounded in explicit criteria and verifiable correctness (clarity, code validity, concept alignment, correct answer validity), while human experts remain essential for pedagogical depth, meaningful misconception targeting in distractors, and pedagogically rich feedback. The article states these findings "inform the strategic allocation of human and AI effort in AI-assisted educational content generation."

## Design Implications

### Context
#### Requirements
- Systematic validation of automated evaluator performance against human expert judgment rather than assuming evaluator reliability
#### Constraints
- Automated validation was prone to approving items that were technically correct but instructionally shallow

### Target Learners
- introductory programming students

### Target Learning Goals
- code reasoning and comprehension
- high-quality assessment item generation

### Affordances
- [Code Gen Dual Agent Architecture](../products/code-gen.md)

## Related Strategies

- [Use accuracy-rejection curves with reliability analysis to select operating points for selective delegation in human-in-the-loop grading](arc-based-selective-delegation-grading.md)
- [Use automated collaboration assessments as scaffolds for reflection rather than ground truth](collaboration-assessments-as-reflection-scaffolds.md)
- [Use observable pedagogical variables as metadata to support teachers' explicit selection and integration of digital resources](metadata-variables-support-teacher-resource-selection.md)
- [Deploy AI-assisted classroom observation as a complementary first-pass screening and reflection tool, with raters retaining interpretive judgment](ai-assisted-observation-complementary-screening-strategy.md)
- [Structure AI-assisted grading to shift TA effort from routine low-judgment decisions toward conceptually rich responses](shift-ta-effort-to-conceptually-rich-responses.md)
- [Treat AI-generated lesson plans as drafts requiring teacher evaluation, adaptation, and pedagogical judgment](ai-lesson-plans-as-drafts-requiring-teacher-adaptation.md)
- [Human-in-the-loop validation workflow: hold all AI-generated teaching content in unreviewed status until a teacher manually approves it](human-in-the-loop-teacher-validation-workflow.md)
- [Use automatic reflection classification for preliminary feedback and workload support, with final assessment retained by educators](automated-reflection-preliminary-feedback-educator-final.md)
- [Use an AI-assisted vibe coding workflow with human pedagogical control to move educational tools from idea to classroom within days](vibe-coding-rapid-educational-tool-development.md)
- [Implement AI in assessment as a hybrid support tool for low-stakes, formative stages while humans retain final grading authority](hybrid-ai-human-assessment-implementation.md)
- [Use AI chatbots to assist human-led coaching with routine support between sessions while humans retain challenge and goal clarification](hybrid-human-ai-coaching-division-of-labor.md)
- [Design assignments that explicitly specify which tasks may be delegated to AI and which may not](specify-ai-delegable-tasks-in-assignments.md)
- [Evaluate LLM data extraction through a staged meaningful-human-control sequence before integrating it into evidence synthesis](staged-meaningful-human-control-evaluation.md)
- [Use ChatGPT-4.0 as an adjunct practice tool for medical applicants preparing for the AAMC SJT, with human judgment retained](chatgpt-4-adjunct-sjt-preparation-tool.md)
- [Human-in-the-loop quality control for AI-generated educational content](human-in-the-loop-ai-content-quality-control.md)
- [Design blended learning environments that allocate AI tools to foundational knowledge and human expertise to conceptually challenging areas](blended-ai-human-allocation-strategy-medical-education.md)
- [Use LM evaluators as coarse, preliminary evaluators to speed up educational content design, not as replacements for human evaluators or empirical studies](lm-as-coarse-evaluator-augmentor.md)
- [Use ChatGPT as a teacher-supervised complementary tool for formative assessment of laboratory reports, not as an automated grader](teacher-supervised-chatgpt-formative-assessment-strategy.md)
- [Assess reasoning, design, and judgment through design critiques, audit reports, POP documentation, and stakeholder communication exercises rather than correct final answers](assessment-formats-evaluate-reasoning-not-answers.md)
- [Use LLM grading for programmatic assessment and triage, not for unreviewed student-facing feedback](llm-grading-programmatic-assessment-triage.md)
- [Delay the automated photometry pipeline so students analyse raw data first, then compare with the reference pipeline](delayed-pipeline-student-analysis-first.md)
- [Use embeddings for exploratory organization and human-in-the-loop review of student solutions, with external validation before any grading use](embeddings-exploratory-human-in-the-loop-review.md)
- [Develop AI/ML-based automatic assessment of unedited operation videos to overcome OCHRA's labor-intensive analysis and widen clinical uptake](ai-ml-automatic-ochra-assessment-strategy.md)
- [Select YouTube videos against predetermined pedagogical and contextual criteria before classroom use](ytvp-predetermined-video-selection-criteria-strategy.md)
- [Use AI feedback for immediate revision tasks and reserve instructor feedback for building durable accessibility understanding](ai-for-immediate-instructor-for-durable-accessibility-learning.md)

## Examples
-

## Key Sources
- Xiaojing Duan, Frederick Nwanganga, and Chaoli Wang. (2026). CODE-GEN: A Human-in-the-Loop RAG-Based Agentic AI System for Multiple-Choice Question Generation. https://arxiv.org/abs/2604.03926
