---
type: research-method
id: latent-response-model-detector-of-gaming-the-system-behavior-in-intelligent-tutoring-syste
title: Latent Response Model detector of gaming-the-system behavior in intelligent tutoring system log data
description: "The detector is \"structurally a Latent Response Model\" that assesses gaming by first predicting whether each individual action is an instance of gaming, then aggregating these predictions into coarser grain-size estimates of how often each student games in each lesson."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-29
---

# Latent Response Model detector of gaming-the-system behavior in intelligent tutoring system log data

> **Research Method** · [All research methods](index.md)
> **Evidence** · 4 claims (4 for) · 3 studies (3 associational), `q2`–`q3` · 1 of 3 report an effect size · 4 claims rest on one study

## Description
The detector is "structurally a Latent Response Model" that assesses gaming by first predicting whether each individual action is an instance of gaming, then aggregating these predictions into coarser grain-size estimates of how often each student games in each lesson. It was trained on data from five tutor lessons (300 students, 2003-2005) from the same middle school mathematics curriculum, and applied here to approximately 804,000 actions across 35 lessons.

## Accounts
<!-- How each source describes or uses the method -->
- **Latent Response Model detector of gaming-the-system behavior associated with poorer learning**: The detector is "structurally a Latent Response Model" that assesses gaming by first predicting whether each individual action is an instance of gaming, then aggregating these predictions into coarser grain-size estimates of how often each student games in each lesson. It was trained on data from five tutor lessons (300 students, 2003-2005) from the same middle school mathematics curriculum, and applied here to approximately 804,000 actions across 35 lessons. (Baker (2006))
- **Gaming detector distinguishing harmful from non-harmful gaming**: A machine-learned detector, trained on log files and classroom observations from this study and prior work, assesses how frequently a student engages in harmful versus non-harmful gaming. It operates on 26 features distilled from each tutor action, including timing, error and help history, widget type, and knowledge tracing probabilities. The article uses it "as a measure of each student's incidence of harmful and non-harmful gaming" because it distinguishes the two types and makes a prediction about every student action. (Ryan Shaun Baker et al. (2004))
- **Latent-Response Model-based gaming detector distinguishing GAMED-HURT from GAMED-NOT-HURT students**: The detector is a machine-learned model built on a Latent-Response Model framework that identifies students "attempting to complete problems with minimal cognitive effort". It first predicts whether each individual student action is an instance of gaming using tutor log files, then aggregates these predictions to predict the proportion of time each student was gaming, compared against classroom-observation data. Models consist of features selected from linear, quadratic, and interaction effects on 26 base features describing a student action and its historical context. It distinguishes GAMED-HURT students, whose gaming is associated with poor learning, from GAMED-NOT-HURT students, whose gaming is not. (Ryan Shaun Baker et al. (2004))

### Claims
- [The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation](../claims/detector-transfers-to-untrained-lessons.md) [+M]
- [Harmful gaming the system is negatively correlated with post-test score controlling for pre-test, replicating poorer learning](../claims/harmful-gaming-negatively-correlated-learning-replication.md) [+M]
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](../claims/gamed-hurt-training-improves-detector.md) [+M]
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](../claims/gaming-detector-transfers-across-cohorts.md) [+M]

## Related Research Methods
-

## Key Sources
- Baker, R.S.J.d. (2006). Is Gaming the System State-or-Trait? Educational Data Mining Through the Multi-Contextual Application of a Validated Behavioral Model. Learning Sciences Research Institute, University of Nottingham. https://educationaldatamining.org
- Ryan Shaun Baker, Ido Roll, Albert T. Corbett, Kenneth R. Koedinger. (2004). Do Performance Goals Lead Students to Game the System? Carnegie Mellon University. https://www.cmu.edu
- Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://scholar.google.com
