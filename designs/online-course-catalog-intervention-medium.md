---
type: design
id: online-course-catalog-intervention-medium
title: Online course catalog as a research instrument and scalable intervention medium
description: An online course catalog is a campus-wide platform storing official course information, used here both as a data source and as an intervention delivery medium.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: chen-2022
    resource: "https://www.google.com/search?q=%22Reflection+on+Purpose+Changes+Students%27+Academic+Interests%22"
    title: "Chen, Y., Iyer, P., & Kizilcec, R. F. (2022). Reflection on Purpose Changes Students' Academic Interests: A Scalable Intervention in an Online Course Catalog. https://www.google.com/search?q=%22Reflection+on+Purpose+Changes+Students%27+Academic+Interests%22"
    author: "Chen, Y., Iyer, P., & Kizilcec, R. F"
---

# Online course catalog as a research instrument and scalable intervention medium

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (5 for, 1 against) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
An online course catalog is a campus-wide platform storing official course information, used here both as a data source and as an intervention delivery medium. The article notes it "can incorporate randomized experiments to identify causal relationships during academic decision making with high statistical power and at a low cost", and that search queries' open-ended nature provides "an authentic representation of the areas that students are interested in". The platform collected 7,500 search queries from over 4,000 participants during the study year.

## Design Implications

### Context
#### Requirements
- University-wide access and log data merged with registrar demographics via hashed student IDs
#### Constraints
- Students consider less than 2% of university courses listed on an online course catalog, per cited prior work
- The topic model is limited in capturing the full range of topics due to its reliance on term co-occurrence

### Target Learners
- undergraduate, graduate, and professional students at a large university

### Learning Goals
- course exploration and interest-driven course selection

### Claims

- [Purpose-reflection interventions do not affect whether students return to the course catalog platform](../claims/purpose-prompt-no-return-effect.md) [+W]
- [Purpose-reflection prompts reduce students' likelihood of searching a course catalog, especially among new users](../claims/purpose-prompt-reduces-catalog-searching.md) [-W]
- [Purpose interventions primarily affect new catalog users, with existing users showing only a marginal social-change increase under the self-transcendent condition](../claims/purpose-prompt-new-user-scope.md) [+W]
- [Self-interest and self-transcendent purpose interventions produced similar outcomes, with students in the sample not distinguishing the two kinds of purpose](../claims/purpose-variants-similar-outcomes.md) [+W]
- [Purpose-reflection prompts increase causal thinking in students' search queries](../claims/purpose-prompt-causal-thinking.md) [+W]
- [Purpose interventions shift new users' interest areas toward creative arts and social change and away from computer and data science, without affecting business interest](../claims/purpose-prompt-interest-area-shift-new-users.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Purpose-reflection prompt** (priming): no wiki element named. Reflect on self-interested or self-transcendent purpose before searching the catalog.
2. **Open-ended catalog search** (exploration): no wiki element named. Enter open-ended search queries that authentically represent the areas they are interested in.
3. **Interest-driven course selection** (decision): [Decision-Making](../elements/decision-making.md). Use the official course information surfaced to make interest-driven course selections.

## Related Designs
- 

## Examples
-

## Key Sources
- Chen, Y., Iyer, P., & Kizilcec, R. F. (2022). Reflection on Purpose Changes Students' Academic Interests: A Scalable Intervention in an Online Course Catalog. https://www.google.com/search?q=%22Reflection+on+Purpose+Changes+Students%27+Academic+Interests%22
