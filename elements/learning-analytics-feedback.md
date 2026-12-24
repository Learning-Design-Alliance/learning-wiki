---
type: element
id: learning-analytics-feedback
title: Learning Analytics-Driven Feedback
description: Learning Analytics-Driven Feedback uses models built from learner interaction data to predict at-risk learners and surface targeted feedback to learners or instructors, compensating for the reduced visibility distance and online instructors have into struggling learners.
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-08-29
---

# Learning Analytics-Driven Feedback

> **Element** · [All elements](index.md)
> **Evidence** · 93 claims (33 for, 43 mixed, 17 against) · 78 studies (23 review, 19 associational, 9 causal, 9 design, 9 theoretical, 8 qualitative, 1 quant-synthesis), `q1`–`q3` · 5 of 78 report an effect size · 90 claims rest on one study

## Description
In face-to-face instruction, a teacher can visually notice disengagement or confusion; a distance instructor cannot, and many learners fail to recognize their own need for help or fail to seek it even when it is available ([Baker & Inventado, 2016](https://edtechbooks.org/lidtfoundations/educational_data_mining_and_learning_analytics)). Educational data mining (EDM) and learning analytics (LA) address this by mining the large amounts of interaction data online and distance courses generate — content-management, discussion-forum, gradebook, and clickstream data — to build models that predict which learners are at risk and to surface feedback that would otherwise depend on an instructor noticing in person.

Baker and Siemens' (2014) framework groups the relevant methods into three families most useful for distance education: **prediction modeling** (inferring a target variable — e.g., likelihood of dropping a course — from other data, as in Purdue's Course Signals project); **structure discovery**, most often social network analysis of learners' interaction patterns, used to understand collaboration quality or sense of community; and **relationship mining** (association rule mining, sequential pattern mining, correlation mining), which surfaces unexpected if-then patterns, such as which behavior sequences characterize successful vs. unsuccessful collaborative groups.

These models feed three uses that benefit learners directly: **automated feedback to students** (progress visualizations, skill-mastery indicators, misconception flags); **feedback to instructors** (dashboards flagging which students are at risk and why, as in Purdue's Course Signals, which paired predictions with suggested instructor interventions and measurably improved retention when instructors acted on them); and **automated intervention**, where the system itself adapts — selecting practice problems based on a student's inferred mastery, as in intelligent tutoring systems.

## Design Implications

### Context
#### Requirements
- Sufficient volume and quality of interaction data (content-management, gradebook, discussion, clickstream) to train and validate a model
- A validated model — tested on data representative of the population and context where it will actually be used, since a model built on one course's population can fail on a different course even within the same institution ([Baker & Inventado, 2016](https://edtechbooks.org/lidtfoundations/educational_data_mining_and_learning_analytics))
- A low-risk ("fail-soft") intervention paired with the prediction, since no predictive model is perfect and the cost of an incorrect intervention needs to stay low
#### Constraints
- Privacy: the same longitudinal data that enables useful long-term analysis also creates privacy exposure; there is no simple solution that fully protects privacy without discarding data that could reveal long-term harms or benefits
- Feature engineering (turning raw logs into meaningful predictive variables) is typically the most time-consuming and theory-dependent step — a purely data-driven approach without domain theory tends to underperform one that integrates educational theory
- Prediction models can generalize poorly across contexts (different courses, institutions, populations) if not explicitly validated for the target context

### Target Learners
- Learners in fully or partially online/distance courses, where instructors have fewer natural opportunities to observe disengagement or confusion directly
- At-risk learners specifically — the primary value of prediction modeling is identifying who needs support, not universal feedback to all learners equally

### Target Learning Goals
- Early identification and remediation of disengagement or course-failure risk
- Skill-level mastery tracking (e.g., "skill bars" in Cognitive Tutors) that helps learners target their own study effort
- Improved retention and completion in distance/online programs

### Affordances
- [Immediate Feedback](../principles/immediate-feedback.md)
- [Mastery Learning](../principles/mastery-learning.md)

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Students showed only modest engagement with GenAI functionalities during in-semester use of the feedback tool](../claims/modest-in-semester-engagement-genai-feedback-tool.md) [~W] — attached 2026-10-11 from Jin et al. (2025), which proposed "GenAI-powered learning analytics feedback tool with ChatGPT explanation features and dashboard visualizations".
- [AI in online learning offers personalization, predictive analytics, and potential reduction of instructor time on tasks](../claims/ai-online-learning-benefits-personalization-prediction-time.md) [+W]
- [Reviewed studies indicate AI predictive analytics can project student progress, group learners by risk, and enable early intervention](../claims/ai-predictive-analytics-early-intervention.md) [+W]
- [Course Signals at Purdue reported retention and DFW gains that were later questioned as a selection effect, cautioning that correlation is not causal evidence](../claims/course-signals-confounding-number-of-classes.md) [-W]
- [Using predictive analytics while ignoring teacher knowledge may misidentify students at risk of dropping out and negatively influence teacher views](../claims/ignoring-teacher-knowledge-misidentifies-risk-students.md) [-W]
- [Predictive learning analytics can generate early warnings of dropout risk and trigger targeted interventions in adult education](../claims/predictive-analytics-early-warning-dropout-adults.md) [+W]
- [At-risk prediction models trained on one semester of a course did significantly worse on the next semester (AUC 0.72 and 0.78) than models trained within it, and caught fewer than half of the students who failed](../claims/cross-semester-at-risk-prediction-high-accuracy.md) [+W]
- [Predictive analytics can benefit education only if educators heed how their use should differ from industry](../claims/predictive-analytics-benefit-heed-schooling-differences.md) [~W]
- [Secondary outcomes differed in predictability: near-term related-task performance was hardest while 7–28-day performance showed a longitudinal signal](../claims/secondary-outcomes-varied-predictability.md) [~W]
- [AI technologies in education enhance teaching and learning through personalization and data analytics while reshaping administrative functions and decision-making](../claims/ai-enhances-teaching-administration-education.md) [+W]
- [AI tools such as chatbots, intelligent tutoring systems, and early alert systems are identified as having potential to serve marginalized students, contingent on ethical governance and infrastructure](../claims/ai-tools-potential-marginalized-students-contingent-safeguards.md) [~W]
- [At-risk identification is demographically patterned, with Black, Hispanic, and male students more likely to be identified](../claims/at-risk-identification-demographic-patterns.md) [-W]
- [Algorithmic bias and data privacy are central ethical risks of AI in adult education](../claims/algorithmic-bias-privacy-risks-adult-education.md) [~W]
- [Attendance and online platform participation remained predictive of students' course grades during remote learning, with relationships as large or larger than pre-pandemic](../claims/attendance-predictive-of-grades-remote-learning.md) [+W]
- [Early warning and proactive support agents are associated with reported retention and grade improvements in institutional deployments](../claims/early-warning-agents-retention-gains.md) [+W]
- [Students hesitated to share learning data except with their own teachers, while teachers insisted on data access for instruction and feared selective sharing by low-performing students would undermine the system's usefulness](../claims/data-sharing-hesitation-versus-teacher-access.md) [~M]
- [Exploratory heat maps reveal three student groups, including disengaged-but-successful students more prevalent in the Python courses, showing low content completion can link to both positive and negative outcomes](../claims/interaction-patterns-three-student-groups-heatmaps.md) [~W]
- [Monitoring all students and proactively intervening on early warning signs has minimal-level evidence of improving dropout-related outcomes](../claims/proactive-monitoring-minimal-evidence.md) [-W]
- [Established feedback frameworks do not address the epistemic status of feedback tasks relevant to automation decisions](../claims/existing-feedback-frameworks-silent-on-epistemic-status.md) [~W]
- [Data-based recording of educational processes risks narrowing education to quantifiable output indicators and raises data sovereignty and algorithmic ethics issues](../claims/datafication-risks-narrowing-educational-processes.md) [-W]
- [Adult education programs used product-generated learner data minimally, mostly tracking usage time rather than diagnosing struggles](../claims/adult-ed-minimal-learner-data-use.md) [-W]
- [Privacy protections lag behind reputational concerns: institutions rarely consider implications of capturing audio-visual and behavioral data from private spaces, and AI algorithms are seldom transparent about error rates](../claims/privacy-transparency-lags-proctoring-adoption.md) [-W]
- [The agent's predictions show a performance gap versus a regression reference that uses real students' post-test data](../claims/agent-gap-versus-regression-reference.md) [~W]
- [Random-forest models trained on a prior semester showed significantly lower AUC when tested on a new semester's data without retraining](../claims/cross-semester-auc-decline-without-retraining.md) [-W]
- [The approach offers a large real-time intervention window, with a median of 176.2-196.1 hours between the prediction point and the final problem deadline](../claims/large-prediction-window-real-time-intervention.md) [+W]
- [Students rarely mentioned the adaptive prompts and those who did perceived them as generic and ignored them](../claims/adaptive-prompts-perceived-generic-ignored.md) [-M] — attached 2026-10-18 from Strauß et al. (2021), which proposed "Group awareness tool with gini-triggered adaptive prompts implemented as Moodle plugins"; tests this page's relationship.
- [Teacher-facing dashboards that mirror or guide increase teacher awareness and targeted interventions during classroom orchestration](../claims/dashboard-conditions-increase-teacher-awareness-and-interventions.md) [+W]
- [Response time declined across dashboard trials in all conditions, with no statistically significant difference between mirroring, alerting, and advising conditions](../claims/dashboard-trial-practice-reduces-response-time.md) [~W]
- [Group-level feedback visualizations increased shared vocabulary connections, but student metadiscourse remained teacher-dependent](../claims/group-level-feedback-visualizations-metadiscourse.md) [~W]
- [With the alerting & guiding dashboard, teachers' workload dropped most on the performance and frustration subscales, while cognitive load, temporal demand and effort differences were non-significant](../claims/guiding-dashboard-performance-frustration-subscales-drop.md) [+W]
- [Six teachers posted more messages to groups (14 vs 4) and made more dashboard interventions with a guiding, alert-based dashboard than with a mirroring one](../claims/guiding-support-stimulated-targeted-group-interactions.md) [+W]
- [The alerting & guiding dashboard did not increase teacher coregulation more than the mirroring dashboard (H3 not supported); mirroring increased intervention rates (non-significant) while guiding-condition interventions were rare and mostly coregulation strategies](../claims/guiding-dashboard-did-not-increase-coregulation.md) [~W]
- [Tabletop learning-analytics correlations with collaboration were not statistically significant but suggest post hoc identification of less collaborative teams](../claims/tabletop-analytics-nonsignificant-posthoc-identification.md) [~W]
- [SAGLET's real-time learning analytics provided alerts that enabled the teacher to monitor groups and give appropriate feedback](../claims/saglet-alerts-teacher-monitoring-feedback.md) [+W]
- [Teachers reported the highest confidence in their situational awareness in the alerting & guiding dashboard condition](../claims/teacher-confidence-highest-with-guiding-dashboard.md) [+W]
- [Sequential patterns of online PBL interactions predict final grades with higher explanatory power than interaction frequencies](../claims/sequence-patterns-beat-frequencies-pbl-grades.md) [~W]
- [Machine perception and learning depend on large, unbiased training data](../claims/ai-big-ideas-data-and-knowledge-dependence.md) [~W]
- [Dialogue act features raise regression R² but do not significantly improve outcome prediction over a prior-performance baseline](../claims/da-features-not-significant-over-baseline.md) [~W]
- [Decision tree classifiers trained on slide interaction features predict end-of-module outcomes with high accuracy across four K-12 programming courses](../claims/dt-slide-interaction-features-predict-module-outcomes.md) [~W]
- [Recovery-related behavioral features add only a small, unstable held-out Macro-F1 gain for final-success prediction in DTA logs (0.725 to 0.743), with negligible average window-sensitivity differences](../claims/dta-recovery-features-small-unstable-gain.md) [~W]
- [Eight AI-driven factors positively influence learner satisfaction and engagement in online higher education](../claims/eight-ai-factors-positive-engagement-satisfaction.md) [+W]
- [Individualised counterfactual inferences estimate whether a specific student would have performed differently under different help conditions](../claims/individual-counterfactuals-student-help-conditions.md) [~W]
- [Random forest algorithms yielded the best classification performance in K–8 MMLA studies comparing multiple machine learning models](../claims/mmla-k8-random-forest-best-performance.md) [+W]
- [Reported cognitive load was lowest in the mirroring condition (5.4), compared with no dashboard (5.6) and guiding (6.2)](../claims/mirroring-lowest-reported-cognitive-load.md) [~W]
- [School and district factors relate to risk identification: low income concentration correlates with repeated risk identification, and segregation modestly increases it, though some schools outperform model predictions](../claims/massachusetts-school-segregation-risk-identification.md) [~W]
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](../claims/sensor-free-disengagement-detectors-accuracy.md) [+W]
- [Sequence analysis of online course logs found group coordination predicted successful outcomes better than raw activity levels (review-attributed to Hoppe et al., 2021)](../claims/sequence-analysis-coordination-predicts-group-outcomes.md) [+W]
- [Tutors reason differently about effort versus progress goals in ways that mirror the target-specific feature patterns, and trust clearly defined feature-backed explanations](../claims/tutors-reason-by-target-type-mirroring-feature-patterns.md) [~W]
- [Learning analytics tools can provide personalized feedback on students' academic writing by identifying mistakes and offering constructive suggestions (e.g., AcaWriter)](../claims/acawriter-personalized-writing-feedback.md) [+W]
- [Warning-only LA feedback can increase mental load, whereas pairing warnings with encouragement leads to higher emotional and cognitive engagement](../claims/la-feedback-warnings-encouragement-cognitive-load.md) [~W]
- [LA-based feedback shows potential to save educators time compared with traditional one-by-one feedback provision](../claims/la-feedback-saves-educator-time.md) [+W]
- [In static concurrent prediction, TabPFN outperformed Random Forest, XGBoost and Linear Regression across the four emotional and proficiency targets](../claims/tabpfn-outperforms-baselines-static-concurrent-prediction.md) [+W]
- [The teacher remains central to linking learning analytics with appropriate educational action](../claims/teacher-central-linking-analytics-to-action.md) [+W]
- [Laboratory-identified behavioural markers of states such as confusion can, with care, indicate the same state in real online learning environments](../claims/lab-behavioural-markers-transfer-online.md) [~W]
- [Course-specific prediction models may outperform institution-wide one-size-fits-all models because instructional conditions vary](../claims/course-specific-models-over-institutional-models.md) [~W]
- [Important keystroke features for classifying at-risk writers differ by stage: early models emphasize focus shifts and initial pause, later models emphasize inter-keystroke-interval variance](../claims/feature-importance-shifts-across-writing-stages.md) [~W]
- [Keystroke-feature regression models fail to predict final writing grade at any point during the writing process](../claims/keystroke-regression-does-not-beat-grade-baseline.md) [-W]
- [Binary classification of students who might need support from keystroke data only slightly exceeds the majority-class baseline (highest AUC 0.57)](../claims/keystroke-classification-weak-auc.md) [-W]
- [Help-seeking skill models built from ITS practice data were not transferable across Costa Rican, Philippine, and US contexts (reported by Ogan et al., 2014)](../claims/help-seeking-models-not-transferable-across-cultures.md) [-W]
- [Data source choice affects both accuracy and fairness: institutional features were most accurate-related yet most discriminatory](../claims/data-source-fairness-accuracy-effects.md) [~W]
- [Education algorithm fairness is measured with a diverse set of metrics, most commonly ABROCA, TPR/TNR, FPR/FNR disparity metrics, and group difference in performance](../claims/education-fairness-metrics-diverse-set.md) [~W]
- [The ensemble learner attains the highest classification accuracy and AUC for predicting a non-repeatable grade (C or better)](../claims/ensemble-highest-classification-nonrepeatable-grade.md) [+W]
- [Help-seeking models transfer above chance across sites but perform poorly on the Costa Rican data](../claims/help-seeking-model-transfer-mixed.md) [~W]
- [AIED harms are relational, arising from datafication reductions and falling hardest on less privileged groups](../claims/aied-harms-relational-differential.md) [-W]
- [Local explanations from SHAP and LIME show feature contributions but do not indicate whether a feature value should be increased or decreased to improve the prediction.](../claims/local-explanations-lack-directional-guidance.md) [~W]
- [The special issue reports a deep learning approach to predicting student purchasing behaviour and drop-out in MOOCs](../claims/deep-learning-predicts-mooc-dropout-purchasing.md) [~W]
- [Interaction-based affect detectors outperformed posture-based detectors, with boredom detected best and posture detectors near chance](../claims/interaction-detectors-outperform-posture-detectors-tc3sim.md) [+W] — attached 2026-10-28 from DeFalco et al. (2018), which proposed "Interaction-based frustration detector model for TC3Sim".
- [Combined assessment-centered and student-centered features yield the best classifier performance](../claims/combined-features-best-classifier-performance.md) [+W]
- [Teachers perceived 'practised enough' learners to be less accurately placed than learners in the other two Grouped Dashboard categories](../claims/practised-enough-group-rated-less-accurate.md) [-W]
- [Teaching staff distrusted LA tools' data accuracy and prediction precision despite trusting their usefulness](../claims/la-data-accuracy-distrust.md) [-W]
- [Teachers reported that learning analytics reports encouraged them to start interaction with students by referring to the report.](../claims/la-reports-prompt-teacher-student-interaction.md) [+W] — attached 2026-10-29 from Anouschka van Leeuwen (2019), which proposed "Weekly paper-based learning analytics reports aggregating student activity and perception data to working-group level".
- [Teachers used the course average displayed on LA reports as a baseline to decide whether intervention was needed, illustrating the comparison principle.](../claims/course-average-baseline-comparison-principle.md) [+W]
- [Cameras-off online classes deprived teachers of visual cues, and teachers attributed low interaction both to student motivation and shame and to students' material conditions](../claims/cameras-off-visual-cue-loss-low-interaction.md) [~W]
- [Dashboard visualisation benefits learners of different motivation and achievement levels, but high academic achievers report lower satisfaction with dashboards](../claims/dashboard-benefits-achiever-satisfaction-mixed.md) [~W]
- [Learning analytics interventions for study success include alerts enabling teachers to give more individual attention, peer-to-peer communication facilitation, and recommendations for adaptive learning materials](../claims/la-interventions-alerts-peer-adaptive.md) [+W]
- [In one reviewed study, no explicit teacher actions followed from about a quarter of dashboard consultations](../claims/quarter-dashboard-consultations-no-action.md) [~W]
- [LA-based personalized feedback increased the proportion of students attempting practice problems during the intervention phase compared to generic messages](../claims/la-personalized-feedback-increased-practice-attempt-proportion.md) [+W] — attached 2026-10-29 from Jae-Eun Russell et al. (2026), which proposed "Excel-based if/then template system for generating personalized feedback emails from learning analytics data"; tests this page's relationship.
- [Personalized feedback produced no measurable differences in exam scores, final course grades, or D/F rates compared to generic messages](../claims/no-performance-gains-personalized-feedback.md) [~W] — attached 2026-10-29 from Jae-Eun Russell et al. (2026), which proposed "Excel-based if/then template system for generating personalized feedback emails from learning analytics data"; tests this page's relationship.
- [Teachers reported the tool shifted their practice toward goal-oriented teaching and dashboard-informed adjustment, but increased planning workload and instructional time](../claims/assessmake21-teacher-practice-shift-and-workload.md) [~W]
- [Scalability of the MLADs across municipalities was limited by differing educational data sources, varied LMS platforms, and differing teacher familiarity with data-driven dashboards](../claims/mlad-scalability-limited-by-municipal-data-lms-variation.md) [~W]
- [Students perceived personalized and generic feedback messages as equally helpful and motivating](../claims/equal-perceptions-personalized-generic-feedback.md) [~W]
- [Different dashboard designs produce different learning outcome impacts, as predictive and descriptive dashboards diverge](../claims/lad-design-type-moderates-outcomes.md) [~M]
- [Comparing LAD users and non-users confounds the dashboard effect with student engagement levels](../claims/lad-user-nonuser-confound-engagement.md) [-W]
- [Learning analytics and predictive modeling enable institutions to monitor learner progression, identify at-risk learners, and optimize curriculum](../claims/learning-analytics-monitor-risk-optimize-curriculum.md) [+W]
- [AI models could forecast student outcomes, supporting personalised learning strategies and early intervention](../claims/ai-models-forecast-student-outcomes-personalised-learning.md) [+W]
- [Most trainees found the automated SHAP-based feedback easy to understand and were satisfied with the assessment, with GOALS scores rated most informative](../claims/automated-feedback-acceptability-questionnaire.md) [+M] — attached 2026-11-06 from Ebina Koki et al. (2025), which proposed "Mocap-based real-time surgical skill assessment system with ML classification, GOALS prediction, and SHAP-generated feedback".
- [Highly informative analytics-based feedback was rated as more helpful for ongoing learning than simple feedback](../claims/hif-improves-perceived-helpfulness.md) [+M] — attached 2026-12-11 from Joshua Weidlich et al. (2025), which proposed "Highly informative feedback (HIF) system using learning analytics".
- [Ninth-grade grades, course failures, absences and on-track status predicted graduation for English learners in Chicago more accurately than English proficiency level or interrupted schooling](../claims/course-performance-more-predictive-than-ell-indicators.md) [~W]
- [Nine college writing instructors who tried an automated writing-feedback tool asked for clearer and shorter feedback, control over its measures and targets, less added workload and a simpler interface](../claims/wat-c-four-design-priorities-instructor-focus-groups.md) [~W]
- [A decision tree built on tutoring log data distinguished unproductive from productive persistence in online maths practice only modestly better than chance](../claims/j48-model-distinguishes-wheel-spinning-productive-persistence.md) [-W]
- [Blocked navigation events predict a substantially lower intervention effect for affected students.](../claims/blocked-navigation-predicts-lower-intervention-effect.md) [~W]

## The evidence by question

- *Does flagging at-risk learners from their data and intervening on the flag improve grades, retention or completion?* [AI models can flag at-risk students early, according to a narrative review that does not show whether acting on the flags improves performance](../claims/ai-predictive-analytics-improves-academic-performance.md) [+M]
- *Can models built from attendance, grades and interaction data tell which learners are at risk, early enough to act, and do they hold up in a new term or institution?* Attendance, behavior, and course performance (the ABC indicators) reliably predict which secondary students are at risk of dropping out [+M]
- *Are at-risk predictions equally accurate for every student group, and do fairness fixes close the gap?* [Both prior performance flags and the machine learning algorithm are less accurate when predicting outcomes for students who are Black](../claims/ews-and-algorithm-less-accurate-black-students.md) [~M]

## Related Elements

- [Feedback](feedback.md)
- [Immediate Feedback](immediate-feedback.md)
- [Predictive-model approach using school and child welfare agency data to flag near-term academic risk](../research-methods/early-warning-indicator-construction.md)
- [Student-facing dashboard for online and distance education with selected features](student-facing-dashboard-online-distance-education.md)
- [Early Detection System (EDS) built on standardized HStatG administrative student data](hstatg-administrative-data-eds.md)

## Examples

- Purdue's Course Signals project — mined LMS, student-information-system, and gradebook data to give instructors near-real-time, color-coded risk indicators and suggested interventions, improving student help-seeking and retention when instructors acted on the signals
- Cognitive Tutors' "skill bars" — visual indicators of a student's inferred mastery of specific skills, later extended to communicate suspected misconceptions
- Social network analysis of discussion-forum interaction patterns to identify learners at risk of feeling isolated from the learning community
- [Use coordination-based indicators rather than inactivity alone to trigger alerts and adaptive interventions for struggling groups](../strategies/coordination-based-alert-strategy.md)
- [Use discussion analytics to alert instructors about students who may need more assistance](../strategies/instructor-alerts-from-discussion-analytics.md)
- [Use gaze-based automated strategy identification for teacher dashboards and personalized feedback in online statistics learning](../strategies/gaze-based-teacher-dashboards-feedback.md)
- [Engage teachers with predictive analytics dashboards to trigger timely interventions with students at risk](../strategies/teacher-engagement-with-pla-interventions.md)
- [Build APLE features that let students choose learning goals and receive indicator-based guidance, plus an early warning system for students at risk of failing](../strategies/goal-choice-features-and-early-warning-system.md)
- [Deploy analytical tools on learning platforms to detect learners exhibiting behaviours that may lead to failure or dropout and propose actions to recover them.](../strategies/deploy-analytical-tools-to-detect-at-risk-mooc-learners.md)
- [Use SNA visual analytics to monitor online discussions and guide teacher intervention](../strategies/sna-visual-analytics-monitoring-intervention-strategy.md)

## Key Sources
- Baker, R. S., & Inventado, P. S. (2016). Educational data mining and learning analytics: Potentials and possibilities for online education. In G. Veletsianos (Ed.), *Emergence and Innovation in Digital Learning* (pp. 83–98). AU Press. Republished in R. West (Ed.), *Foundations of Learning and Instructional Design Technology*. EdTech Books. [https://edtechbooks.org/lidtfoundations/educational_data_mining_and_learning_analytics](https://edtechbooks.org/lidtfoundations/educational_data_mining_and_learning_analytics)
- Baker, R., & Siemens, G. (2014). Educational data mining and learning analytics. In K. Sawyer (Ed.), *Cambridge Handbook of the Learning Sciences* (2nd ed., pp. 253–274). Cambridge University Press.
- Arnold, K. E., & Pistilli, M. D. (2012). Course signals at Purdue: Using learning analytics to increase student success. *Proceedings of the 2nd International Conference on Learning Analytics and Knowledge* (pp. 267–270). ACM.
