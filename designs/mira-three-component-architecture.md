---
type: design
id: mira-three-component-architecture
title: MIRA three-component containerised architecture (web application, workflow engine, telescope-control service)
description: "The article states that \"MIRA is organised as three independent, containerised components: a web application, a workflow engine, and a telescope-control service.\" The web application (SvelteKit, SQLite via Drizzle) ha..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: pedersen-2026
    resource: "https://arxiv.org/abs/2607.14801"
    title: "Pedersen, P. P., Garcia, L., Alimi, M., Degen, D., Lienhard, F., and Queloz, D. (2026). MIRA: a data management and education platform connecting students to robotic telescopes. https://arxiv.org/abs/2607.14801"
    author: Pedersen, P. P., Garcia, L., Alimi, M., Degen, D., Lienhard, F., and Queloz, D
---

# MIRA three-component containerised architecture (web application, workflow engine, telescope-control service)

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article states that "MIRA is organised as three independent, containerised components: a web application, a workflow engine, and a telescope-control service." The web application (SvelteKit, SQLite via Drizzle) handles plan drafting, review, authentication and archive browsing with role-based permissions; the workflow engine (Apache Airflow DAGs on a Celery worker) performs scheduling, reduction and derived products asynchronously; and the telescope-control service (Astra over ASCOM Alpaca) executes schedules and reports status. Components exchange schedules, metadata and FITS files through a shared data volume and API callbacks, decoupling educational logic from low-level hardware control.

## Design Implications

### Context
#### Requirements
- A shared data volume through which the workflow engine passes plans and FITS products to Astra
- API callbacks from the telescope-control service to trigger automated data reduction
#### Constraints
- SQLite is currently used for simplicity, though Drizzle supports alternative engines such as PostgreSQL and MySQL

### Target Learners
- Swiss secondary-school students
- ETH Zurich undergraduates

### Learning Goals
- Supporting mentor-guided learning while automating routine observatory operations for larger student cohorts

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Plan drafting** (draft): [Application](../elements/application.md). The learner drafts an observation plan in the web application.
2. **Plan review** (review): no wiki element named. The drafted plan goes through review under mentor guidance before it is accepted.
3. **Scheduling and execution** (execute): no wiki element named. The workflow engine schedules the plan and the telescope-control service executes it.
4. **Automated reduction** (process): no wiki element named. Observations are automatically reduced into FITS products without learner intervention.
5. **Archive browsing** (explore): [Hypertext Navigation](../elements/hypertext-navigation.md). The learner browses the archive of plans and FITS products in the web application.

## Related Designs
- Mira Robotic Astronomy Education Platform

## Examples
-

## Key Sources
- Pedersen, P. P., Garcia, L., Alimi, M., Degen, D., Lienhard, F., and Queloz, D. (2026). MIRA: a data management and education platform connecting students to robotic telescopes. https://arxiv.org/abs/2607.14801
