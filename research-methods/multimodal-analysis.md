---
type: research-method
id: multimodal-analysis
moved_from: [theory/multimodal-analysis-cyberlearning-method]
aliases: [multimodal-classroom-video-analysis-for-teacherstudent-interaction-detection]
title: Multimodal analysis
description: "Multimodal analysis is one of three methodological advances the report highlights, defined as \"Integrating multiple streams of data, such as audio, video, eye gaze, sensors, and clickstream data.\" The introduction elaborates it as \"the study of learning with data streams that include physical moveme"
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: roschelle-2017
    resource: "https://digitalpromise.dspacedirect.org/items/dafbe585-c0f8-4693-bde8-a6d847a58aad"
    title: "Roschelle, J., Martin, W., Ahn, J. & Schank, P. (Eds.). (2017). Cyberlearning Community Report: The State of Cyberlearning and the Future of Learning With Technology. Menlo Park CA: SRI International. https://digitalpromise.dspacedirect.org/items/dafbe585-c0f8-4693-bde8-a6d847a58aad"
    author: "Roschelle, J., Martin, W., Ahn, J. & Schank, P. (Eds.)"
  - id: hur-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030"
    title: "Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D'Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030"
    author: "Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D'Angelo, C., & Bosch, N"
---

# Multimodal analysis

> **Research Method** · [All research methods](index.md)
> **Evidence** · 14 claims (14 for) · 6 studies (4 associational, 2 design), `q2`–`q3` · 0 of 6 report an effect size · 14 claims rest on one study

## Description
Multimodal analysis is one of three methodological advances the report highlights, defined as "Integrating multiple streams of data, such as audio, video, eye gaze, sensors, and clickstream data." The introduction elaborates it as "the study of learning with data streams that include physical movement, sound, and logs from interactions with technology (as well as more traditional observations)." The report presents the Connected Worlds exhibit at the New York Hall of Science, which enables embodied learning in an immersive sensor-rich space, as a research site where scientists are pushing the frontiers of multimodal analytics.

## Accounts
<!-- How each source describes or uses the method -->
- **Multimodal analysis: studying learning with multiple integrated data streams**: Multimodal analysis is one of three methodological advances the report highlights, defined as "Integrating multiple streams of data, such as audio, video, eye gaze, sensors, and clickstream data." The introduction elaborates it as "the study of learning with data streams that include physical movement, sound, and logs from interactions with technology (as well as more traditional observations)." The report presents the Connected Worlds exhibit at the New York Hall of Science, which enables embodied learning in an immersive sensor-rich space, as a research site where scientists are pushing the frontiers of multimodal analytics. (Roschelle et al. (2017))
- **AI-based speech processing pipeline for multi-teacher classroom audio**: An automated pipeline for analysing team-teaching talk: multi-channel headset recordings are processed with a weighted fusion of spectral masking and ECAPA-TDNN speaker-embedding-based masking to reduce cross-channel interference, transcribed with WhisperX, and used to extract 88 acoustic features with openSMILE from fixed 1-second segments. Quality was verified via word error rate: "The WER decreased from158%before cross-talk mitigation to21%after processing, which is considered acceptable". Standardised features were reduced by Varimax-rotated PCA into five rotated components explaining 58% of cumulative variance. (Yuchen Liu et al. (2026))
- **EEG-fNIRS bimodal complementarity framework for attention quantification**: The article's attention modeling framework rests on the complementary strengths of EEG and fNIRS. EEG offers millisecond-level temporal resolution sensitive to rapid stimulus changes but is susceptible to motion artifacts, while fNIRS suffers hemodynamic latency yet provides region-level spatial specificity and greater tolerance to movement. As the authors state, "EEG primarily contributes high-temporal-resolution neural dynamics, whereas fNIRS provides complementary region-level spatial information over the targeted cortical regions." These complementary properties motivate the bimodal input, with fused features feeding a DDQN that outputs high, medium, or low attention levels. (Shixian Zhou et al. (2026))
- **Multimodal pipeline for detecting and analyzing teacher–student group interactions in classroom video**: A computational pipeline combining three modalities from high school mathematics classroom videos: OpenPose pose estimation with Euclidean-distance tracking postprocessing and group boundary boxes, openSMILE eGeMAPS acoustic/prosodic features (88 features), and WhisperX word-level transcripts aligned to detected windows. A pose-based heuristic flags teacher–group interactions using vertical dominance and proximity with 10-second smoothing and a 10-second minimum episode length. An on-premises Mistral large language model classified transcript snippets for question-asking, confusion, need for help, and math talk. (Hur et al. (2026))
- **Two-approach multi-modal learning analytics technique linking behavioral clusters to learning outcomes (Approach A backward, Approach B forward)**: This technique builds behavioral profiles of dyads by clustering teams on multi-modal behaviors (log, video, audio features) and then relating behavioral clusters to learning and performance outcomes. Approach A connects "the learning outcomes back to the behaviors observed during the learning process", while Approach B is "a forward approach as it helps to move from multi-modal behaviors to learning outcomes". Approach B was designed to detect multiple behavioral profiles for the same learning profile, which Approach A's one-cluster-one-profile assumption cannot do; it succeeded where Approach A found no significantly discriminating behavior between its cluster pairs. (Jauwairia Nasir et al. (2021))
- **Five emergent multimodality interaction themes characterize collaborative problem-solving across stages**: The multimodal analysis surfaced five emergent interaction themes showing participants' collaborative patterns in different problem-solving stages and their different strategies. These themes capture how learners orchestrate actions on virtual objects, gestures, body movements, and speech together — for example, action on objects first followed by reasoning through language. The themes are derived from the systematic coding and episode-building of the recorded VR sessions. (Wen Huang et al. (2023))
- **Four types of collaborative learning process data for analyzing individual participation**: The review synthesizes the process data used to analyze individual participation into four categories: oral conversational data (N = 28 studies, mostly co-located), textual input data (N = 18, almost all online), log data from CSCL platforms (N = 20, the most common in online settings), and nonverbal physical data (N = 14) including gestures, eye gazing, touch, and electrodermal activity. Fourteen studies employed multimodal data, most combining oral conversation data and nonverbal physical data, which the review says captured "a more comprehensive view of participation." The mapping of data types to participation forms is summarized in the study's Fig. 3. (Shihui Feng (2025))
- **Macro–meso–micro multimodal analysis framework combining classroom interaction coding with second-by-second cardiac stress measurement**: The article develops a three-level analytical framework: macro-level overviews of communicative activities, meso-level visualisation of situational stress across the lesson, and micro-level second-by-second analysis of critical incidents combining discourse analysis with stress data. The authors state that "the methodological contribution of this research lies in the combination of both physiological (i.e., cardiac data) and multimodal interactional data (i.e., eye tracking, video, audio)." Stress is operationalised via the ASV derived from HRV, applying an approach from psychotherapist settings to an authentic learning environment. (Lehesvuori et al. (2026))
- **Multimodal medical-simulation coding scheme combining behavioral, SRL and SSRL codes**: A composite coding scheme used to code leaders' behaviors and regulation strategies in recorded CRM simulations. As the article describes it, "Our coding scheme included codes for: 1) behaviors (posture and gestures, facial expression, and vocalics) and 2) regulation strategies, including SRL and SSRL which were then modified to fit a medically based research context." It nests subordinate codes under superordinate codes with definitions and medical-context examples, borrows established SRL and SSRL codes, and was refined with input from researchers, simulation educators and medical doctors. Three trained raters reached Cohen's Kappas of 0.71 to 0.82 before deliberation and perfect agreement after deliberation. (Moreno et al. (2024))
- **Multimodal EDA collection and SCR extraction protocol for simulation research**: The study collected electrodermal activity with Empatica E4 wristbands worn on participants' non-dominant hand throughout simulations. Raw EDA was preprocessed in MATLAB's Ledalab package using a 30 Hz Butterworth low-pass filter, with artifacts removed via linear interpolation. Skin conductance responses were extracted using continuous decomposition analysis with "a threshold of 0.05 μS to identify SCRs," a 3-second delay to account for perception-to-response latency, and quantification with a 5-second moving window and 1-second step. The final physiological measure was average peaks per segment (APPS) computed per participant per simulation phase. (Moreno et al. (2025))
- **MAET: multimodal analysis for embodied technologies as a research method**: MAET is a research method adapted from multimodal analysis for embodied, interactive educational technologies where learners collaborate. It tracks "learners' gestures, actions on physical and virtual objects, whole body movements and positions, and their talk moves" over time and space. Its distinguishing affordance is alignment with embodied cognition theories, valuing action itself as a conceptual tool, unlike social semiotics, conversation analysis, or multimodal (inter)action analysis approaches. (Walkington et al. (2024))
- **MMLA Pipeline — an open-source workflow for collection, storage, annotation, analysis and exploitation of multimodal learning data**: The Multimodal Learning Analytics Pipeline [36] is "a workflow for the collection, storage, annotation, analysis and exploitation of multimodal data for supporting learning". The study used three open-source components: the Multimodal Learning Hub for synchronised multi-sensor recording into MLT session files, the Visual Inspection Tool for manual and semi-automatic annotation of psychomotor tasks, and the MLT data format storing time-synchronised sensor JSON plus video. The authors believe the method "can be used as road map for the general identification of learners mistakes using multimodal data in authentic training procedures". (Di Mitri Daniele et al. (2019))
- **Multimodal social semiotics and the Grammar of Visual Design as a lens for recognising students' semiotic work**: Multimodal social semiotics (MMSS) provides a framework for analysis of multimodal texts with a view to interest, identities, and relations of power, construing students' text production as sign-making through transformation of available semiotic resources. The Grammar of Visual Design operationalises Halliday's ideational, interpersonal and textual metafunctions as dimensions of representation, interaction and composition, with devices such as offer/demand gaze, validity markers and Given-New information value. In this study these dimensions structured the assessment criteria and organised the thematic analysis of peer and teacher assessment. (Ørevik (2023))

### Claims
- [High-experience team teachers show higher voice-quality/spectral-structure and greater loudness-dynamics components than low-experience teachers across spatial pedagogy behavioural categories](../claims/experience-differences-team-teaching-acoustics.md) [+M]
- [Teacher talk differs acoustically by student cohort: undergraduate classes show higher loudness-dynamics components while postgraduate classes show higher spectral-slope and voice-quality components](../claims/cohort-differences-team-teaching-acoustics.md) [+M]
- [Collaborative tasks elicit higher loudness-dynamics components in team-teacher talk than individual tasks, which show higher spectral-slope and voice-quality components](../claims/task-design-differences-team-teaching-acoustics.md) [+M]
- [A DDQN-based attention quantification model trained on multimodal EEG-fNIRS features produces predicted attention levels at one-second temporal resolution](../claims/ddqn-multimodal-attention-quantification-accurate-stable.md) [+M]
- [Among 32 dyads in an open-ended collaborative tabletop task, three behavioral clusters split into two learning (gainer) profiles and one non-learning profile despite similar task performance](../claims/three-multimodal-collaborative-learning-profiles.md) [+M]
- [Speech activity and speech overlap distinguish gainer dyads from non-gainer Silent Wanderers across both gainer profiles](../claims/speech-overlap-distinguishes-gainers-from-non-gainers.md) [+M]
- [The two gainer profiles differ in problem-solving strategy: Expressive Explorers enact global exploration with reflection on past solutions, Calm Tinkerers enact local exploration with in-the-moment correction](../claims/global-versus-local-exploration-strategies-gainers.md) [+M]
- [Calm Tinkerers display significantly lower negative valence and arousal than Silent Wanderers, while Expressive Explorers show high arousal and negative valence similar to Silent Wanderers](../claims/affect-distinguishes-calm-tinkerers-from-silent-wanderers.md) [+M]
- [Students' situational stress (ASV) values were elevated during periods when students were engaged in tasks at the whiteboard](../claims/asv-elevated-whiteboard-presentations.md) [+M]
- [Distinct situational stress changes co-occurred with conflict situations while presenting and communicating mathematical problems](../claims/stress-peaks-cooccur-conflict-presenting.md) [+M]
- [SRL 'Execution' strategy codes differ between the 'Beginning' and both the 'Escalation' and 'Peak' segments of medical simulations](../claims/execution-codes-differ-across-segments.md) [+M]
- [SSRL 'Facilitation' codes differ between the 'Beginning' and both the 'Escalation' and 'Peak' segments of medical simulations](../claims/facilitation-codes-differ-across-segments.md) [+M]
- [Peer and teacher/researcher assessment of upper secondary students' multimodal persuasive texts largely coincide, with differences mainly in interactional nuances](../claims/peer-teacher-agreement-multimodal-assessment.md) [+M]
- [Peers valued ease of understanding and identification with their own age group as crucial for persuasion, while the teacher/researcher team particularly valued enacted demand](../claims/peer-identification-crucial-persuasion.md) [+M]

## Related Research Methods

- [Automated computer-vision analysis of gaze and proxemics from classroom video](automated-computer-vision-analysis-of-gaze-and-proxemics-from-classroom-video.md)
- [Co-referencing typology and coding scheme for analyzing collaborative interaction around external representations](co-referencing-typology-and-coding-scheme-for-analyzing-collaborative-interaction-around-e.md)
- [Interaction geography](interaction-geography.md)
- [Interactional Ethnography and dialogic intervisualizing](interactional-ethnography-and-dialogic-intervisualizing.md)
- [Lonchamp's three-level integration of dialog, knowledge, and action analysis for dual-interaction CSCL environments](lonchamps-three-level-integration-of-dialog-knowledge-and-action-analysis-for-dual-interac.md)
- [Multi-angle video capture for human–material analysis](multi-angle-video-capture-for-humanmaterial-analysis.md)
- [Eye-tracking research paradigm for studying professional vision and teacher expertise](eye-tracking-research-paradigm-for-studying-professional-vision-and-teacher-expertise.md)
- [NISPI (Nonverbal Indexes of Students' Physical Interactivity) framework](nispi-nonverbal-indexes-of-students-physical-interactivity-framework.md)
- [Quantitative motion-capture and eye-tracking analysis of medical skill proficiency](quantitative-motion-capture-and-eye-tracking-analysis-of-medical-skill-proficiency.md)

## Key Sources
- Roschelle, J., Martin, W., Ahn, J. & Schank, P. (Eds.). (2017). Cyberlearning Community Report: The State of Cyberlearning and the Future of Learning With Technology. Menlo Park CA: SRI International. https://digitalpromise.dspacedirect.org/items/dafbe585-c0f8-4693-bde8-a6d847a58aad
- Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D'Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030
<!-- merged 2026-10-10 from theories/multimodal-analysis-cyberlearning-method ("Multimodal analysis: studying learning with multiple integrated data streams"), misfiled as a theorie and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- Yuchen Liu, Roberto Martinez-Maldonado, Riordan Alfredo, Paola Mejia-Domenzain, Dwi Rahayu, and Sadia Nawaz. (2026). AI-Driven Analytics of Team-Teaching Talk: Acoustic Patterns across Experience, Cohorts and the Learning Design. https://arxiv.org/abs/2606.09831
- Shixian Zhou, Minghuan Shen, Xiaolin Wen, Zijun Qiu, Yongliang Jiang, Xiangyang Wu, Fei Wu, Yong Wang, and Zhiguang Zhou. (2026). SAVVY: Student Attention Visualization for Video-based Learning Analysis. arXiv. https://arxiv.org/abs/2607.29413
- Jauwairia Nasir, Aditi Kothiyal, Barbara Bruno, Pierre Dillenbourg. (2021). Many are the ways to learn identifying multi-modal behavioral profiles of collaborative learning in constructivist activities. Intern. J. Comput.-Support. Collab. Learn (2021) 16:485–523. https://doi.org/10.1007/s11412-021-09358-2
- Wen Huang, Candace Walkington, Mitchell J. Nathan. (2023). Coordinating modalities of mathematical collaboration in shared VR environments. Intern. J. Comput.-Support. Collab. Learn. https://doi.org/10.1007/s11412-023-09397-x
- Shihui Feng, Ziyi Wei. (2025). The CoMPAS Framework for Modeling Individual Participation in Collaborative Learning Processes: a Systematic Review. Intern. J. Comput.-Support. Collab. Learn. https://doi.org/10.1007/s11412-025-09450-x
- Lehesvuori, S., Järvinen, M., Lämsä, J., Heilala, V., Hämäläinen, R. (2026). Exploring interconnections between communicative activities, situational stress reactions and cognitive engagement in undergraduate mathematics lesson. Instructional Science. https://doi.org/10.1007/s11251-026-09786-3
- Moreno, M., Patino Melo, L., Grewal, K., Matin, N., Azher, S., & Harley, J.M. (2024). Analyzing Multimodal Data to Understand Medical Trainees' Regulation Strategies and Physiological Responses in High-Fidelity Medical Simulation Scenarios. Metacognition and Learning, 19, 1161–1213. https://doi.org/10.1007/s11409-024-09403-z
- Moreno, M., Grewal, K., Cutumisu, M., & Harley, J.M. (2025). Employing Machine Learning to Predict Medical Trainees’ Psychophysiological Responses, Self- and Socially-Shared Regulated Learning Strategies While Completing Medical Simulations. Education Psychology Review, 37 (70), 1-29. https://doi.org/10.1007/s10648-025-10044-0
- Walkington, C., Nathan, M. J., Huang, W., Hunnicutt, J., & Washington, J. (2024). Multimodal analysis of interaction data from embodied education technologies. Education Tech Research Dev, 72, 2565–2584. https://doi.org/10.1007/s11423-023-10254-9
- Di Mitri Daniele, Schneider Jan, Specht Marcus, Drachsler Hendrik. (2019). Detecting Mistakes in CPR Training with Multimodal Data and Neural Networks. Sensors (Basel, Switzerland). https://doi.org/10.3390/s19143099
- Ørevik, S. (2023). Assessing Students' Multimodal Texts in the Subject of English: Synthesising Peers' and Teachers' Recognition of Semiotic Work. Designs for Learning, 15(1), 44–57. https://doi.org/10.16993/dfl.216

# Multimodal analysis: studying learning with multiple integrated data streams

> **Theory** · [All theories](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 review), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Multimodal analysis is one of three methodological advances the report highlights, defined as "Integrating multiple streams of data, such as audio, video, eye gaze, sensors, and clickstream data." The introduction elaborates it as "the study of learning with data streams that include physical movement, sound, and logs from interactions with technology (as well as more traditional observations)." The report presents the Connected Worlds exhibit at the New York Hall of Science, which enables embodied learning in an immersive sensor-rich space, as a research site where scientists are pushing the frontiers of multimodal analytics.

## Design Implications

### Context
#### Requirements
- Data collection infrastructure capable of capturing multiple synchronized streams such as movement, sound, and interaction logs
#### Constraints
- The report notes wearable cameras used to capture learning on the move often produce unreliable audio records, odd perspectives, and vast amounts of video data to process

### Target Learners
- museum visitors, children, and multigenerational learner groups

### Target Learning Objectives
- embodied learning, scientific understanding of ecosystems and phenomena

### Claims


## Related Theories

- [Definitional framework of five modalities in MMCA research](../theories/mmca-definitional-framework-five-modalities.md)
- [Analytic agency framework: three stages of data analysis (exploration, interpretation, confirmation), each classified as primarily human-led or computer-led](../theories/analytic-agency-framework-three-stages.md)

## Examples

- [Multimodal pipeline for detecting and analyzing teacher–student group interactions in classroom video](multimodal-analysis.md)
- [Proposed MMLA design for maritime simulation combining body sensors, eye-tracking, and speech recognition](../elements/mmla-design-body-sensors-eye-tracking-speech-recognition-maritime.md)

## Key Sources
- Roschelle, J., Martin, W., Ahn, J. & Schank, P. (Eds.). (2017). Cyberlearning Community Report: The State of Cyberlearning and the Future of Learning With Technology. Menlo Park CA: SRI International. https://digitalpromise.dspacedirect.org/items/dafbe585-c0f8-4693-bde8-a6d847a58aad
-->

<!-- merged 2026-10-17 from research-methods/multimodal-classroom-video-analysis-for-teacherstudent-interaction-detection ("Multimodal classroom-video analysis for teacher–student interaction detection"), thin research-method page folded into the method it is a variant of (maintainer, 2026-10-17): its body as it stood. Its bullets this page lacked were added above.

# Multimodal classroom-video analysis for teacher–student interaction detection

> **Research Method** · [All research methods](index.md)
> **Evidence** · no claims cited

## Description
A computational pipeline combining three modalities from high school mathematics classroom videos: OpenPose pose estimation with Euclidean-distance tracking postprocessing and group boundary boxes, openSMILE eGeMAPS acoustic/prosodic features (88 features), and WhisperX word-level transcripts aligned to detected windows. A pose-based heuristic flags teacher–group interactions using vertical dominance and proximity with 10-second smoothing and a 10-second minimum episode length. An on-premises Mistral large language model classified transcript snippets for question-asking, confusion, need for help, and math talk.

## Accounts
<!- - How each source describes or uses the method - ->
- **Multimodal pipeline for detecting and analyzing teacher–student group interactions in classroom video**: A computational pipeline combining three modalities from high school mathematics classroom videos: OpenPose pose estimation with Euclidean-distance tracking postprocessing and group boundary boxes, openSMILE eGeMAPS acoustic/prosodic features (88 features), and WhisperX word-level transcripts aligned to detected windows. A pose-based heuristic flags teacher–group interactions using vertical dominance and proximity with 10-second smoothing and a 10-second minimum episode length. An on-premises Mistral large language model classified transcript snippets for question-asking, confusion, need for help, and math talk. (Hur et al. (2026))

### Claims

## Related Research Methods
-

## Key Sources
- Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D'Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030

<!- - merged 2026-10-10 from elements/multimodal-teacher-group-interaction-pipeline ("Multimodal pipeline for detecting and analyzing teacher–student group interactions in classroom video"), misfiled as a element and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.

# Multimodal pipeline for detecting and analyzing teacher–student group interactions in classroom video

> **Element** · [All elements](index.md)
> **Evidence** · 6 claims (5 for, 1 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
A computational pipeline combining three modalities from high school mathematics classroom videos: OpenPose pose estimation with Euclidean-distance tracking postprocessing and group boundary boxes, openSMILE eGeMAPS acoustic/prosodic features (88 features), and WhisperX word-level transcripts aligned to detected windows. A pose-based heuristic flags teacher–group interactions using vertical dominance and proximity with 10-second smoothing and a 10-second minimum episode length. An on-premises Mistral large language model classified transcript snippets for question-asking, confusion, need for help, and math talk.

## Design Implications

### Context
#### Requirements
- Videos with sufficient visibility of target groups; group-level audio recorders placed at table centers; groups of at least three students mostly unobscured and discrete from other groups
#### Constraints
- The detector's heuristic assumes teachers stand while students sit; it systematically missed interactions where the teacher stood outside the group boundary box or was visually obscured or crouching

### Target Learners
- High school mathematics students in small groups (data context); education researchers as pipeline users

### Target Learning Goals
- Detecting and analyzing teacher–student group interactions to understand responsive pedagogy

### Affordances
- [Analytic Agency Framework Three Stages](../theories/analytic-agency-framework-three-stages.md)

## Claims


## Related Elements
- 

## Examples
-

## Key Sources
- Hur, P., Palaguachi, C., Machaka, N., Krist, C., Dyer, E. B., D'Angelo, C., & Bosch, N. (2026). A Framework for Considering Exploration, Interpretation, and Confirmation During Data Analysis: Computationally Assisted Analysis of Teacher–Group Interactions. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/1030
- ->
-->
