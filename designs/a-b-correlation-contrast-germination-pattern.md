---
type: design
id: a-b-correlation-contrast-germination-pattern
title: "Padrão de contraste de grupo A/B: alta correlação replicada versus variação aleatória deliberada"
description: Uma estrutura de nível de atividade em que duas alas do mesmo experimento são deliberadamente opostas na correlação.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: raul-guilherme-batista-mendes-2020
    resource: "https://arxiv.org/abs/2009.07271"
    title: "Raul Guilherme Batista Mendes. (2020). PRÁTICA DE FÍSICA EXPERIMENTAL: Aplicação do Método Científico no Estudo da Pandemia de COVID-19. https://arxiv.org/abs/2009.07271"
    author: Raul Guilherme Batista Mendes
---

# Padrão de contraste de grupo A/B: alta correlação replicada versus variação aleatória deliberada

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Uma estrutura de nível de atividade em que duas alas do mesmo experimento são deliberadamente opostas na correlação. O Grupo A padroniza cada condição entre os alunos para que as germinações 'ocorressem com alta correlação entre si', enquanto o Grupo B mantém a germinação possível, mas determina água, luz, tipo de feijão e densidade de plantio por feijão, 'que todas as germinações realizadas pelos alunos tenham a menor semelhanças possível (baixa correlação entre as germinações)'. A diferença resultante na distribuição de tempos de primeira folha entre a turma torna a correlação e a distribuição estatística visíveis.

## Design Implications

### Context
#### Requirements
- Vários alunos devem concluir o mesmo protocolo para que os dados agregados dos grupos A e B possam ser comparados
#### Constraints
- O Grupo B ainda deve adotar 'procedimentos que possibilitem a germinação de cada grão de feijão, não exceder na água e no calor absorvido'

### Target Learners
- estudantes de física do ensino médio

### Learning Goals
- entendendo como as condições controladas afetam a comparabilidade dos dados
- conectando correlação à forma de curva

### Claims
- Standardized Germination Conditions Expected Concentrated Timing [+M]
- [Bean Germination Curves Compared To Pandemic Curves](../claims/bean-germination-curves-compared-to-pandemic-curves.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Run the assigned wing** (experiment): [Experimentation](../elements/experimentation.md). Each learner germinates beans under their wing's protocol — Group A standardizes every condition across students while Group B varies water, light, bean type, and planting density per bean.
2. **Pool class data** (aggregate): [Data Analysis](../elements/data-analysis.md). The class completes the same protocol so the aggregated data of groups A and B can be compared.

## Related Designs
- 

## Examples
-

## Key Sources
- Raul Guilherme Batista Mendes. (2020). PRÁTICA DE FÍSICA EXPERIMENTAL: Aplicação do Método Científico no Estudo da Pandemia de COVID-19. https://arxiv.org/abs/2009.07271
