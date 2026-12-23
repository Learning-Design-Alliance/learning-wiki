---
type: design
id: frame-based-comfyui-inpainting-video-workflow
title: Frame-based ComfyUI inpainting workflow for AI background enhancement of lecture videos
description: "An eleven-step workflow that applies generative AI exclusively to still frames extracted from source video: frame extraction at HD resolution, masking of presenter versus background regions, background replacement usi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: abdelmohsen-2026
    resource: "https://doi.org/10.1038/s41598-026-39961-y"
    title: "Abdelmohsen, A., Elshehawy, N., Abdel Razek, M., Badawy, R., Sharaf, S., Abdelmohsen, O., Abdelmohsen, H. & Abdelmohsen, M. (2026). Educational impact and cost efficiency of AI-enhanced videos in pediatric surgery training: a quasi-experimental study. Scientific Reports. https://doi.org/10.1038/s41598-026-39961-y"
    author: "Abdelmohsen, A., Elshehawy, N., Abdel Razek, M., Badawy, R., Sharaf, S., Abdelmohsen, O., Abdelmohsen, H. & Abdelmohsen, M"
---

# Frame-based ComfyUI inpainting workflow for AI background enhancement of lecture videos

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
An eleven-step workflow that applies generative AI exclusively to still frames extracted from source video: frame extraction at HD resolution, masking of presenter versus background regions, background replacement using "FLUX.1-Fill (inpainting) and FLUX.1-dev" models in ComfyUI with outpainting, overlay assembly and central masking in DaVinci Resolve, and gradient feathering. GGUF Q8 quantization enabled operation on a consumer-grade laptop with 6GB VRAM. All AI-generated visuals underwent board-certified pediatric surgeon review.

## Design Implications

### Context
#### Requirements
- Consumer-grade hardware with quantized models (GGUF Q8) plus DaVinci Resolve for assembly; expert review of all AI-generated visual elements
#### Constraints
- AI processing was strictly limited to background enhancement; no alterations to presenter facial features, body proportions, gestures, voice, or speech content; the intervention evaluated lecture-based videos, not operative or procedural video instruction

### Target Learners
- medical students years 3–5
- pediatric surgery residents

### Learning Goals
- pediatric surgery topic knowledge (functional constipation, undescended testes, bowel management, hypospadias, ureteropelvic junction obstruction)

### Claims
- [Ai Enhanced Videos Higher Educational Clarity](../claims/ai-enhanced-videos-higher-educational-clarity.md) [+M]
- [Ai Enhanced Videos Higher Knowledge Acquisition](../claims/ai-enhanced-videos-higher-knowledge-acquisition.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Abdelmohsen, A., Elshehawy, N., Abdel Razek, M., Badawy, R., Sharaf, S., Abdelmohsen, O., Abdelmohsen, H. & Abdelmohsen, M. (2026). Educational impact and cost efficiency of AI-enhanced videos in pediatric surgery training: a quasi-experimental study. Scientific Reports. https://doi.org/10.1038/s41598-026-39961-y
