---
type: strategy
id: read_aloud_with_highlighting
title: Read Aloud with Highlighting
description: Read aloud features, often combined with word and sentence highlighting, provide auditory support while reading digital text.
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-29
---

# Read Aloud with Highlighting

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 8 studies (5 causal, 1 quant-synthesis, 1 review, 1 theoretical), `q1`–`q3` · 2 of 8 report an effect size

## Description
Read aloud (text-to-speech) features present digital text aurally while synchronized highlighting marks the word or sentence currently being spoken. The learner simultaneously sees and hears the text, receiving decoding support, attention guidance, and multisensory input. This is a common accessibility feature in digital reading environments and a [UDL](../principles/universal-design-for-learning.md) means of providing multiple representations of content.

## Design Implications

Simultaneous audio and visual presentation of text supports learners whose decoding is slow or effortful, freeing working memory for comprehension [Automatic word recognition frees resources for comprehension.](../claims/automatic-word-recognition-frees-resources-for-comprehension.md) [+W]. Highlighting serves an attention-guiding function, keeping the learner's gaze aligned with the spoken word and reducing place-loss in longer passages [~M]. The approach draws on dual coding: pairing auditory and visual channels can strengthen encoding, but only when both channels carry the same essential content rather than redundant decoration [Decorative illustrations do not improve learning.](../claims/seductive-details-effect.md) [-W].

### Context
#### Requirements
- Digital text in a format the read aloud tool can parse (avoid image-only scans)
- Accurate, natural-sounding speech synthesis; highlighting synchronized at word or sentence level
- Adjustable reading rate — fluent readers benefit from faster rates, struggling decoders from slower ones
- Headphones or speakers for classroom use

#### Constraints
- Poor speech synthesis quality (robotic prosody, mispronunciation) can model inaccurate decoding and impede comprehension [~M]
- Highlighting that lags or misaligns with audio forces attention-splitting between two streams, adding extraneous load rather than reducing it [~M]
- For proficient readers, simultaneous audio can be redundant and slow, reducing efficiency without comprehension gains [~M]
- Less suitable for content requiring sustained close analysis of text structure (e.g., poetry, dense argumentation), where pacing control matters more than auditory support

#### Implementation Variability
- Word-level vs. sentence-level highlighting: word-level supports decoding; sentence-level better supports fluency and meaning-making
- Learner-controlled playback (pause, replay, rate) outperforms fixed-rate playback because it supports self-regulation of pace
- Can be delivered as a universal tool (available to all) or as a targeted [accommodation](../elements/accommodations.md) in assessment settings — the latter requires policy clarity about what the accommodation is intended to bypass (decoding) versus measure (comprehension)

### Target Learners
- Students with decoding difficulties or dyslexia, for whom bimodal presentation improves comprehension over reading alone [+M]
- Learners with visual impairments or reading fatigue
- English language learners, who benefit from hearing pronunciation while seeing spelling
- Early readers still building automatic word recognition [Automatic word recognition frees resources for comprehension.](../claims/automatic-word-recognition-frees-resources-for-comprehension.md) [+W]
- Less beneficial for proficient readers with strong decoding, who typically read faster silently

### Target Learning Goals
- Comprehension of grade-level text when decoding is a barrier
- Fluency development through modeled prosody
- Vocabulary acquisition: connecting spoken forms, spellings, and meanings
- Access (not remediation): enabling participation with content above independent reading level

### Instructions
1. Select digital text at the learner's comprehension level, even if above their independent decoding level.
2. Configure the tool: choose a natural voice, set a comfortable rate, and select word- or sentence-level highlighting based on whether the goal is decoding support or comprehension.
3. Model use explicitly ([Direct Instruction](../elements/direct-instruction.md)): demonstrate starting playback, following the highlight, pausing, and replaying an unclear sentence.
4. Pair with active engagement — have learners [annotate](../principles/annotating.md) or answer questions during or after listening, rather than passively following along.
5. Fade support as decoding improves, shifting to silent reading with the read aloud available on demand.

## Related Strategies

- [Audiobooks](../elements/audiobooks.md) — audio-only counterpart; lacks the visual anchoring that supports decoding
- [Annotating](../principles/annotating.md) — active engagement layered on top of supported reading
- [Chunking](../principles/chunking.md) — segmenting text into readable units complements sentence-level highlighting
- [Provide university accommodations and comprehension support for students with poor reading comprehension](university-reading-accommodations-strategy.md)
- [Provide a sonified HUDF alternative for visually impaired students alongside the visualization](hudf-sonification-visually-impaired-accommodation.md)
- [Investigate mobile reading applications with highlighted text, model readings and voice recognition](future-mobile-reading-apps-highlighted-text-voice-recognition.md)

## Examples
- **Microsoft Edge Immersive Reader** — read aloud with word highlighting, syllable splitting, and picture dictionary; widely used in schools.
- **Texthelp Read&Write for Google Chrome** — toolbar-based text-to-speech with color-coded sentence and word highlighting across web pages and Google Docs.
- **iPad Spoken Content / Chromebook Select-to-Speak** — built-in operating system accessibility features with highlighting options.
- **Learning Ally** — human-narrated audiobooks with synced text for students with reading disabilities.

## Key Sources
- Montali, J., & Lewandowski, L. (1996). Bimodal reading: Benefits of a talking computer for average and less skilled readers. *Journal of Learning Disabilities, 29*(3), 271–279. [doi:10.1177/002221949602900305](https://doi.org/10.1177/002221949602900305)
- Paivio, A. (1990). *Mental representations: A dual coding approach*. Oxford University Press. [doi:10.1093/acprof:oso/9780195066661.001.0001](https://doi.org/10.1093/acprof:oso/9780195066661.001.0001)
- Rose, D. H., & Meyer, A. (2002). *Teaching every student in the digital age: Universal design for learning*. ASCD.
- National Reading Panel (2000). *Teaching children to read: An evidence-based assessment of the scientific research literature on reading and its implications for reading instruction*. National Institute of Child Health and Human Development.