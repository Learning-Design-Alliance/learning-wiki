---
type: element
id: prediction
title: Prediction
description: A prediction asks learners to commit to an answer or outcome before instruction, activating prior knowledge and creating a gap that subsequent teaching resolves.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-29
---

# Prediction

> **Element** · [All elements](index.md)
> **Evidence** · 9 claims (5 for, 4 mixed) · 13 studies (8 causal, 2 quant-synthesis, 2 review, 1 associational), `q2`–`q4` · 5 of 13 report an effect size · 4 claims rest on one study

## Description
A prediction asks learners to commit to an answer, outcome, or explanation *before* receiving instruction — guessing the result of an experiment, the next step in a demonstration, or the answer to a question about material not yet taught. The act of committing, even incorrectly, prepares learners to encode the corrective information that follows.

## Design Implications

Predictions leverage the pretesting effect: attempting to answer before instruction improves retention of the correct answer relative to studying without a prior attempt, even when the initial guess is wrong [Attempting questions before studying a text or facts improves later memory of the questioned material, even when the first answers are wrong](../claims/pretesting-enhances-learning.md) [+S]. Predictions work by activating relevant prior knowledge and creating a state of curiosity or disequilibrium that makes the eventual answer more memorable [Advance organizers aided learning in a 1980 meta-analysis, but activating prior topic knowledge did not improve primary pupils' text comprehension in one experiment](../claims/activation-improves-learning.md) [~M]. They are most effective when followed promptly by feedback or instruction that resolves the uncertainty — a prediction left unresolved yields little benefit [Pre-instruction testing enhances memory for directly tested video content, with benefits shown for videos from 5 to 30 minutes](../claims/pretesting-enhances-memory-tested-video.md) [+M].

### Context
#### Requirements
- A question or scenario that is answerable with the upcoming instruction — the prediction must target content the lesson will actually address
- A genuine commitment from learners (written, clicked, or stated publicly), not a rhetorical question
- Timely resolution: instruction or feedback that confirms or corrects the prediction soon after it is made
- Low stakes — learners must feel safe guessing wrong, since errors are the mechanism, not a failure ([Assessment](assessment.md) for learning, not of it)

#### Constraints
- Predictions about content unrelated to subsequent instruction can divert attention and *impair* learning of the material actually presented [Effects of pre-instruction testing on untested but studied materials are highly inconsistent across experiments and materials](../claims/pretesting-untested-materials-inconsistent.md) [~M] — the "prequestioning penalty" for incidental content
- If learners lack any relevant prior knowledge, guesses are random and the activation benefit shrinks [~M]
- High-stakes grading of predictions suppresses the willingness to commit, eliminating the effect
- Overly difficult predictions that produce frustration rather than curiosity can disengage learners [~W]

### Target Learners
- Novices with some, but incomplete, prior knowledge — enough to generate a plausible guess [Attempting questions before studying a text or facts improves later memory of the questioned material, even when the first answers are wrong](../claims/pretesting-enhances-learning.md) [+S]
- Learners prone to illusions of knowing; a failed prediction exposes gaps that passive reading conceals
- Less effective for complete novices with no relevant schema to activate, or for advanced learners who already know the answer and gain no new uncertainty

### Target Learning Goals
- Conceptual understanding: surfacing and revising intuitive misconceptions before formal explanation
- Procedural learning: predicting the next step in a [Demonstration](demonstration.md) keeps learners actively processing rather than passively watching
- Scientific reasoning: hypothesis generation and evidence-based revision of expectations

### Affordances
- [Activation](../principles/activation.md) — prediction enacts this principle by forcing retrieval of relevant prior knowledge before new material arrives, preparing schemas to incorporate it
- [Cognitive Disequilibrium](../principles/cognitive-disequilibrium.md) — a committed-but-wrong prediction creates a knowledge gap that motivates and focuses the resolution that follows
- [Active Learning](../principles/active-learning.md) — prediction converts passive reception (watching, reading) into a generative act, even within a lecture or video format
- [Assessment for Learning](../principles/assessment-for-learning.md) — aggregated predictions give instructors a real-time map of misconceptions to address in the lesson

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Pre-instruction testing enhances memory for directly tested video content, with benefits shown for videos from 5 to 30 minutes](../claims/pretesting-enhances-memory-tested-video.md) [+W]
- [In classroom studies, questions asked before teaching raised later scores on the same content: by 8–9% on the final exam of one course, and from 68.8% to 73.7% on graded tests across 30 classes](../claims/classroom-pretesting-exam-gains.md) [+W]
- [Positive information prediction errors are associated with better memory for low-curiosity answers, more strongly at older ages](../claims/positive-ipe-memory-low-curiosity-answers-increase-with-age.md) [~W]
- [Partial resolution of curiosity through immediate feedback increases subsequent curiosity](../claims/immediate-feedback-partial-resolution-increases-curiosity.md) [+W]
- [Both groups using a Python tutor improved on harder-to-guess questions; the group given self-explanation prompts scored higher at post-test, but the printed effect on normalized gains was slightly negative (d = -0.263)](../claims/se-prompts-harder-to-guess-questions.md) [+W]

## The evidence by question
- *Does attempting questions on material before studying it improve later memory of the questioned content, and under what conditions on the answer and the material?* [Attempting questions before studying a text or facts improves later memory of the questioned material, even when the first answers are wrong](../claims/pretesting-enhances-learning.md) [+S]
- *What does failing first cost the learner: persistence, belief in the method, the effect of confusion?* [Questions asked before instruction reduced adult learners' persistence in a MOOC and made students in regular classes less likely to start a video, though later test scores were higher among MOOC completers and in the classes](../claims/pretesting-can-harm-motivation.md) [~M]

## Related Elements
- [Activation](activation.md) — prediction is a specific, commitment-forcing form of prior-knowledge activation
- [Demonstration](demonstration.md) — pausing a demonstration to ask "what happens next?" interleaves prediction with modeling
- [Advance Organizers](advance-organizers.md) — both prepare learners for incoming content; prediction adds a verifiable commitment
- [Case Studies](case-studies.md) — predictions about case outcomes create engagement before the resolution is revealed
- [Check-In](check-in.md) — low-stakes response formats that make committing to a guess safe

## Patterns That Use This Element
- [Case-Based Learning](../patterns/case-based-learning.md) — learners predict outcomes before the case resolution is disclosed
- [Flipped Classroom](../principles/flipped-learning.md) — pre-class prediction questions prime learners for in-class resolution
- [Cognitively Guided Instruction (CGI for Math)](../principles/responsive-teaching.md) — students estimate and predict solutions before formal strategies are taught

## Examples

**[Peer Instruction](https://www.peerinstruction.net)** (Eric Mazur, Harvard) — Students commit to a conceptual answer via clicker before and after peer discussion; the initial prediction exposes misconceptions that peer debate then resolves.

**[PhET Interactive Simulations](https://phet.colorado.edu)** — Many simulations prompt learners to predict circuit or gas behavior before running the model, then compare outcome to prediction.

**Prequestioning in video learning** — Embedding a multiple-choice prediction before each segment of an instructional video; research shows improved learning of the queried content [Carpenter & Toftness, 2017](https://doi.org/10.1037/xap0000125).

**Predict-Observe-Explain (POE)** — A published science-teaching routine (White & Gunstone, 1992) in which learners predict a demonstration's outcome, observe it, and explain any discrepancy — directly targeting misconception revision.
- [Ask students to formulate hypotheses about the experiment's outcome before observing it, then resolve them through the demonstration](../strategies/hypothesis-formulation-before-elevator-demonstration.md)

## Key Sources
- Kornell, N., Hays, M. J., & Bjork, R. A. (2009). Unsuccessful retrieval attempts enhance subsequent learning. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 35*(4), 989–998. [doi:10.1037/a0015729](https://doi.org/10.1037/a0015729)
- Richland, L. E., Kornell, N., & Kao, L. S. (2009). The pretesting effect: Do unsuccessful retrieval attempts enhance learning? *Journal of Experimental Psychology: Applied, 15*(3), 243–257. [doi:10.1037/a0016496](https://doi.org/10.1037/a0016496)
- Carpenter, S. K., & Toftness, A. R. (2017). The effect of prequestions on learning from video presentations. *Journal of Applied Research in Memory and Cognition, 6*(1), 104-109. [doi:10.1016/j.jarmac.2016.07.014](https://doi.org/10.1016/j.jarmac.2016.07.014)
- White, R., & Gunstone, R. (1992). Probing understanding. *London: Falmer Press.*