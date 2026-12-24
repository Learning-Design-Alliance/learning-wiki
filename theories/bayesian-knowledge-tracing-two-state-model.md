---
type: theory
id: bayesian-knowledge-tracing-two-state-model
title: Bayesian Knowledge Tracing (Two-State Hidden Markov Model)
description: The survey describes Bayesian Knowledge Tracing (BKT), introduced by Corbett and Anderson, as a special case of the Hidden Markov Model with learning parameters (transition, forgetting) and performance parameters (gue...
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-09-24
sources:
  - id: shuanghong-shen-2021
    resource: "https://arxiv.org/abs/2105.15106"
    title: "Shuanghong Shen, Qi Liu, Zhenya Huang, Yonghe Zheng, Minghao Yin, Minjuan Wang, and Enhong Chen. (2021). A Survey of Knowledge Tracing: Models, Variants, and Applications. https://arxiv.org/abs/2105.15106"
    author: Shuanghong Shen, Qi Liu, Zhenya Huang, Yonghe Zheng, Minghao Yin, Minjuan Wang, and Enhong Chen
  - id: martori-2015
    resource: "https://www.educationaldatamining.org/EDM2015/proceedings/short364-367.pdf"
    title: "Martori, F., Cuadros, J., & González-Sabaté, L. (2015). Direct estimation of the minimum RSS value for training Bayesian Knowledge Tracing parameters. Proceedings of the 8th International Conference on Educational Data Mining. https://www.educationaldatamining.org/EDM2015/proceedings/short364-367.pdf"
    author: "Martori, F., Cuadros, J., & González-Sabaté, L"
---

# Bayesian Knowledge Tracing (Two-State Hidden Markov Model)

> **Theory** · [All theories](index.md)
> **Evidence** · 42 claims (15 for, 20 mixed, 7 against) · 25 studies (11 design, 7 associational, 5 causal, 1 review, 1 theoretical), `q1`–`q3` · 2 of 25 report an effect size · 42 claims rest on one study

## Description
The survey describes Bayesian Knowledge Tracing (BKT), introduced by Corbett and Anderson, as a special case of the Hidden Markov Model with learning parameters (transition, forgetting) and performance parameters (guess, slip) plus an initial mastery probability. "BKT operates within a two-state student modeling framework: knowledge is either learned or unlearned, and there is no forgetting once a student has mastered the knowledge." Dynamic Bayesian knowledge tracing extends it to model hierarchies and relationships among knowledge concepts jointly.

## Design Implications

### Context
#### Requirements
- Per-knowledge-concept parameters: initial probability of mastery, transition probability, guessing probability and slipping probability
- Observed correct/incorrect answers used to update the posterior probability of mastery
- Response data tagged with the skills the instructor wants students to learn
- A history of student responses to problems (typically first attempts only)
- Values for the four probabilities L0, T, G, and S
#### Constraints
- Standard BKT models the parameters of each knowledge concept independently, although the survey notes knowledge concepts are hierarchical and closely related
- Fundamental models such as BKT often overlook forgetting
- The knowledge state is absorbent: the model assumes the student will not forget the skill once learned
- Usually a separate BKT model is fit for each skill

### Target Learners
- Students whose exercise-answering interactions are recorded by online learning systems such as ASSISTments, Junyi Academy, Eedi and EdNet's Santa tutor
- students in online/cognitive-tutor courses (e.g., MOOC students)

### Target Learning Objectives
- Monitoring students' evolving knowledge states on knowledge concepts and predicting performance on future exercises
- inferring mastery of instructor-tagged skills
- predicting future student performance

### Claims

- [Bkt Overestimates Accuracy After A Day Elapses](../claims/bkt-overestimates-accuracy-after-a-day-elapses.md) [-W]
- [Individualized Bkt Reduces Questions Needed For Mastery](../claims/individualized-bkt-reduces-questions-needed-for-mastery.md) [+W]
- [The survey reports, citing Desmarais and Baker, that students using the BKT-sequence recommendation algorithm solved more difficult exercises, obtained higher performance and spent more time in the system than students using the traditional approach.](../claims/bkt-sequence-recommendation-students-solved-harder-exercises.md) [+W]
- [No credible spacing or color cue effects on the BKT learning rate were observed in the perceptual-cue reanalysis](../claims/no-credible-cue-effects-learning-rate.md) [~W]
- [In simulated online mastery learning, BKT gave the fewest problems, Streak the second fewest, Random the most, and DKT gave almost as many as Random in one problem type and the least in the other two](../claims/problem-counts-by-knowledge-tracing-condition.md) [~W]
- [Adaptive scaffolding policies (BKT and DRL) significantly improve posttest performance over a non-adaptive control in a logic ITS](../claims/adaptive-icap-scaffolding-improves-posttest-logic-tutor.md) [+W]
- [Individualizing the initial knowledge parameter reliably improves prediction of real-world data](../claims/individualizing-initial-knowledge-improves-prediction.md) [+W] — attached 2026-10-14 from Pardos et al. (2010), which proposed "Individualized Bayesian knowledge tracing framework".
- [The exponential functional form of the BKT Markov chain calls into question the popular practice of fitting that model form to student data](../claims/bkt-hmm-exponential-form-questions-fitting-practice.md) [-W]
- [BKT students completed posttest problems significantly faster than Control students, with DRL showing marginal advantages in time and solution optimality](../claims/bkt-faster-posttest-completion.md) [+W]
- [Corbett and Anderson's original individualization attempts produced mixed results](../claims/corbett-anderson-individualization-mixed-results.md) [~W]
- [A Hidden Markov Model over knowledge states identifies Analytical Thinking (A5) as the learning bottleneck with the lowest forward transition probability](../claims/hmm-identifies-a5-bottleneck.md) [~W]
- [Individualized Knowledge Tracing parameters fit student data significantly better and change mastery-learning practice decisions for many students](../claims/individualized-kt-parameters-change-practice-decisions.md) [~W]
- [Standard knowledge tracing models in use do not allow individual learning rates or individualized initial knowledge](../claims/standard-knowledge-tracing-lacks-individualization.md) [-W]
- [Simulation study shows the HMM recovers the true transition day within one day in 88% of cases](../claims/hmm-simulation-reliability-transition-day.md) [~W]
- [Split-half stability analysis shows fitted learning-rate parameters are meaningful, with Spearman correlations between 0.5 and 0.7 across independent data halves](../claims/split-half-learning-rate-stability.md) [~W]
- [BKT adaptivity in a mixed-reality Intelligent Science Station improves children's post-test learning of scientific principles compared to random task selection](../claims/bkt-adaptivity-mixed-reality-improves-science-learning.md) [+M] — attached 2026-10-28 from Yannier et al. (2024), which proposed "Bayesian Knowledge Tracing for task-loop adaptivity in mixed-reality learning".
- [Students who changed one parameter at a time in model fitting were more efficient than those changing multiple parameters](../claims/parameter-fitting-strategy-efficiency.md) [~W]
- [Carelessness detected by the BKT-based and ML contextual slip models is positively and significantly associated with post-test and delayed post-test scores](../claims/contextual-slip-carelessness-positive-posttest-association.md) [+W] — attached 2026-11-21 from Jiayi Zhang et al. (2025), which proposed "Contextual slip model and its limitations for carelessness detection".
- [Allowing knowledge-tracing learning and performance parameters to vary across rules substantially improves fit to tutor performance data](../claims/kt-per-rule-parameter-fit.md) [+W] — attached 2026-11-25 from Albert T. Corbett et al. (1995), which proposed "Knowledge tracing: a Bayesian two-state student model implementing mastery learning within an ACT-R production-rule tutor"; tests this page's relationship.
- [Incorporating individualized learning and performance parameter weights makes knowledge tracing sensitive to residual individual differences after nominal mastery](../claims/kt-individualized-parameter-weights.md) [+W] — attached 2026-11-25 from Albert T. Corbett et al. (1995), which proposed "Knowledge tracing: a Bayesian two-state student model implementing mastery learning within an ACT-R production-rule tutor".
- [The Dirichlet Priors and baseline BKT fitting approaches produce theoretically degenerate models for approximately three-quarters of skills](../claims/dirichlet-priors-baseline-bkt-theoretically-degenerate.md) [-W] — attached 2026-11-29 from Baker et al. (2007), which proposed "Model degeneracy in Bayesian Knowledge Tracing: theoretical and empirical definitions"; tests this page's relationship.
- [The Dirichlet Priors and baseline BKT models fail the second empirical degeneracy test for 23% of skills, versus 5% for the bounded approach](../claims/dirichlet-baseline-fail-empirical-degeneracy-test2.md) [-W] — attached 2026-11-29 from Baker et al. (2007), which proposed "Model degeneracy in Bayesian Knowledge Tracing: theoretical and empirical definitions"; tests this page's relationship.
- [The contextual guess and slip model shows substantially less empirical degeneracy than baseline, Dirichlet Priors, and bounded models](../claims/contextual-guess-slip-less-degenerate.md) [+W] — attached 2026-11-29 from Baker et al. (2007), which proposed "Contextual estimation of guess and slip probabilities in Bayesian Knowledge Tracing".
- [The contextual guess and slip model achieves higher predictive accuracy (A'=0.75, r=0.43) than baseline, bounded, and Dirichlet Priors BKT models](../claims/contextual-guess-slip-higher-accuracy.md) [+W] — attached 2026-11-29 from Baker et al. (2007), which proposed "Contextual estimation of guess and slip probabilities in Bayesian Knowledge Tracing".
- [The contextual guess and slip method is as identifiable as the Dirichlet Priors method](../claims/contextual-method-identifiability.md) [~W] — attached 2026-11-29 from Baker et al. (2007), which proposed "Contextual estimation of guess and slip probabilities in Bayesian Knowledge Tracing".
- [Knowledge tracing in the ACT Programming Tutor predicts student posttest performance quite accurately but with a small systematic tendency to overestimate test performance](../claims/kt-overestimates-posttest-performance.md) [+W] — attached 2026-12-05 from Corbett et al. (1997), which proposed "Knowledge tracing: Bayesian estimation of a student's growing knowledge of component production rules with a two-state learning model"; tests this page's relationship.
- [A series of short tests of students' declarative knowledge is used to adjust knowledge tracing in the ACT Programming Tutor](../claims/declarative-tests-adjust-knowledge-tracing.md) [~W] — attached 2026-12-05 from Corbett et al. (1997), which proposed "Three-state learning model: knowledge tracing extended with a state for non-ideal programming rules that do not transfer to the test environment".
- [Bayesian knowledge tracing predicted students' post-test scores more accurately than a deep learning model (LSTM) in two tutoring systems](../claims/bkt-best-post-test-prediction-intervention-tutors.md) [+W]
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](../claims/bkt-fits-raging-skies-process-data.md) [~W]
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](../claims/bkt-extensions-close-to-state-of-art-auc.md) [~W]
- [In a weather science game, Bayesian knowledge tracing classified skill mastery more accurately and consistently than a dynamic Bayesian network for most skills in simulated data](../claims/bkt-outperforms-dbn.md) [+W]
- [A deep learning model (LSTM) identified which students gained little from a tutoring system more accurately than Bayesian knowledge tracing did](../claims/lstm-best-learning-gain-prediction.md) [-W]
- [Bayesian knowledge tracing with automatically discovered skills predicted post-test scores from the first half of students' tutoring steps about as well as from all of them](../claims/bkt-sk-early-posttest-prediction-50-percent.md) [~W]
- [Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent](../claims/optimnn-lower-rmse-than-em-cgd-sgd.md) [~W]
- [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets](../claims/bktransformer-rivals-deep-kt-auc.md) [~W]
- [Bayesian Knowledge Tracing learning rates estimated from simulated students correlated about 0.65 with those estimated from human students in fraction arithmetic, but guess and slip rates showed no notable correlation](../claims/simulated-data-initializes-bkt-parameters.md) [~W]
- [Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset](../claims/spectral-bkt-advantage-varies-by-opportunity.md) [~W]
- [Replacing the fixed learning rate in Bayesian Knowledge Tracing with recency weights did not improve prediction of held-out answers: classic BKT had the higher AUC on four of six datasets, by small margins](../claims/ms-bkt-performs-similarly-to-classic-bkt-on-holdout-data.md) [+W]
- [With simulated learners in a fraction tutor, Bayesian Knowledge Tracing assigns the fewest problems but sometimes stops too early, while three correct in a row assigns somewhat more than needed](../claims/simulated-students-evaluate-online-knowledge-tracing.md) [~W]
- [Mean-based knowledge estimates from DKT and DKVMN correlate better with an external posttest than BKT estimates](../claims/mean-dkt-dkvmn-posttest-better-than-bkt.md) [-W]
- [Counting practice opportunities only after quiz feedback yields a better-fitting KC model than counting all practice attempts](../claims/quiz-adjusted-opportunity-model-better-fit.md) [~W]

## The evidence by question
- *Does choosing practice or scaffolding by BKT's mastery estimate improve learning or reduce the practice needed, compared with fixed or random sequencing, and for whom?* [Adaptive scaffolding policies (BKT and DRL) significantly improve posttest performance over a non-adaptive control in a logic ITS](../claims/adaptive-icap-scaffolding-improves-posttest-logic-tutor.md) [+M]
- *How accurately does BKT predict a learner's next answers, compared with other knowledge-tracing models, and do its assumptions and fitted parameters hold up?* [The survey states that deep learning knowledge tracing models exhibit superior performance to Bayesian and logistic models but have significant room for improvement in interpretability.](../claims/deep-learning-knowledge-tracing-outperforms-but-lacks-interpretability.md) [~M]

## Related Theories

- [Knowledge Tracing Model Taxonomy](knowledge-tracing-model-taxonomy.md)
- Mastery Learning
- [Bayesian Knowledge Tracing: a four-parameter student-learning model in two forms (HMM and Knowledge Tracing Algorithm)](bkt-four-parameter-two-form-model.md)
- [Two hypotheses for the meaning of Spectral BKT's intermediate states: a stages-of-mastery account and a mastery-by-metacognition interaction account](spectral-bkt-intermediate-state-hypotheses.md)
- [BKT+IRT: Bayesian Knowledge Tracing augmented with multidimensional generalizable student abilities and problem effects](bkt-irt-multidimensional-generalizable-model.md)
- [Bayesian Knowledge Tracing as a model of changing skill mastery during game-based assessment](bkt-mastery-updating-model.md)
- [Intervention-BKT: a BKT extension that models the effect of instructional interventions on student knowledge states](intervention-bkt-model.md)
- [BKT Brute Force (BKT-BF): grid-search parameter estimation minimizing Residual Sum of Squares](bkt-brute-force-grid-search-estimation.md)
- [Spectral BKT: a BKT variant combining feature compensation (3-gram observations) with model compensation (four latent states)](spectral-bkt-model.md)
- [BKTransformer: transformer-based generation of temporally-evolving BKT parameters](bktransformer-temporal-bkt-parameters.md)
- [OptimNN: neural-network parameter generation (hypernetwork) for optimizing BKT](optimnn-hypernetwork-parameter-generation.md)

## Examples

- [Fit the combined parameter A and fix P(G) or P(L0) externally as an alternative to Dirichlet priors when fitting the BKT HMM](../strategies/fit-a-fix-one-parameter-alternative-to-dirichlet-priors.md)
- [Problem Solving Tutor](../products/problem-solving-tutor.md)

## Key Sources
- Shuanghong Shen, Qi Liu, Zhenya Huang, Yonghe Zheng, Minghao Yin, Minjuan Wang, and Enhong Chen. (2021). A Survey of Knowledge Tracing: Models, Variants, and Applications. https://arxiv.org/abs/2105.15106
- Martori, F., Cuadros, J., & González-Sabaté, L. (2015). Direct estimation of the minimum RSS value for training Bayesian Knowledge Tracing parameters. Proceedings of the 8th International Conference on Educational Data Mining. https://www.educationaldatamining.org/EDM2015/proceedings/short364-367.pdf

<!-- merged 2026-10-15 from theories/bkt-two-state-hmm-student-model ("Bayesian Knowledge Tracing: a two-state Hidden Markov Model inferring skill mastery from response histories"), a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.

# Bayesian Knowledge Tracing: a two-state Hidden Markov Model inferring skill mastery from response histories

> **Theory** · [All theories](index.md)
> **Evidence** · 1 claim (1 against) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Bayesian Knowledge Tracing (BKT) is a student model used to infer a student's knowledge from their history of responses to skill-tagged problems and to predict future performance. It is "a two state Hidden Markov Model", with states for knowing and not knowing a skill, and an absorbent knowledge state implying no forgetting. It requires four probabilities: L0 (prior knowledge), T (transition/learning probability per practice opportunity), G (guess rate), and S (slip rate). Knowledge affects performance mediated by guess and slip rates, and knowledge at one time step affects knowledge at the next. Usually a separate BKT model is fit per skill using only first attempts.

## Design Implications

### Context
#### Requirements
- Response data tagged with the skills the instructor wants students to learn
- A history of student responses to problems (typically first attempts only)
- Values for the four probabilities L0, T, G, and S
#### Constraints
- The knowledge state is absorbent: the model assumes the student will not forget the skill once learned
- Usually a separate BKT model is fit for each skill

### Target Learners
- students in online/cognitive-tutor courses (e.g., MOOC students)

### Target Learning Objectives
- inferring mastery of instructor-tagged skills
- predicting future student performance

### Claims

- [The exponential functional form of the BKT Markov chain calls into question the popular practice of fitting that model form to student data](../claims/bkt-hmm-exponential-form-questions-fitting-practice.md) [-W]

## Related Theories

- [Bayesian Knowledge Tracing: a four-parameter student-learning model in two forms (HMM and Knowledge Tracing Algorithm)](bkt-four-parameter-two-form-model.md)
- [Bayesian Knowledge Tracing (Two-State Hidden Markov Model)](bayesian-knowledge-tracing-two-state-model.md)
- [BKT Brute Force (BKT-BF): grid-search parameter estimation minimizing Residual Sum of Squares](bkt-brute-force-grid-search-estimation.md)
- [Spectral BKT: a BKT variant combining feature compensation (3-gram observations) with model compensation (four latent states)](spectral-bkt-model.md)
- [BKTransformer: transformer-based generation of temporally-evolving BKT parameters](bktransformer-temporal-bkt-parameters.md)
- [BKT+IRT: Bayesian Knowledge Tracing augmented with multidimensional generalizable student abilities and problem effects](bkt-irt-multidimensional-generalizable-model.md)
- [Bayesian Knowledge Tracing as a model of changing skill mastery during game-based assessment](bkt-mastery-updating-model.md)
- [Intervention-BKT: a BKT extension that models the effect of instructional interventions on student knowledge states](intervention-bkt-model.md)

## Examples

- [Fit the combined parameter A and fix P(G) or P(L0) externally as an alternative to Dirichlet priors when fitting the BKT HMM](../strategies/fit-a-fix-one-parameter-alternative-to-dirichlet-priors.md)

## Key Sources
- Martori, F., Cuadros, J., & González-Sabaté, L. (2015). Direct estimation of the minimum RSS value for training Bayesian Knowledge Tracing parameters. Proceedings of the 8th International Conference on Educational Data Mining. https://www.educationaldatamining.org/EDM2015/proceedings/short364-367.pdf
-->
