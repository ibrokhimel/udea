---
title: "UDE4001CM Software Design: Module Overview"
module: ude4001cm
week: null
type: overview
sources:
  - raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md
  - raw/ude4001cm/01-tw-1/ude4001cm-software-design.pdf.md
  - raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md
  - raw/ude4001cm/04-tw-4/tw4-software-design.pptx.md
---

# UDE4001CM Software Design: Overview

## At a glance
| Item | Detail |
|---|---|
| Module code | UDE4001CM |
| Level | 4 (first year) |
| Teacher | Khusanbek Gafurov, MSc (named on the Week 2 and Week 4 slides) |
| Semester | Fall 2026 |
| Learning credits | 20 |
| Assessment credits | 10 (the other 10 go to the ITB project module UDE4039CM) |
| ECTS | 5 |
| Total study hours (nominal) | 200; but the delivery table only lists 100 hours (see below) |
| Teaching weeks | 12 |
| Pre-requisites | Standard course entry requirements |
| Assessment | 1-hour end-of-term online test (quiz), 10 credits |

(raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md; teacher from raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md, slide 1)

## Aims (what the module is for)
The module teaches the concepts of building software-based systems and the design principles used in industry. It is a practical guide to the software development process and its tools and techniques. Its focus is **modern iterative process models** using modelling methods and tools, covering:
- requirements engineering and analysis,
- architectural style and detailed design with **design patterns**,
- implementation and testing,
- an overview of project management within a defined process model,
- social, professional, legal and ethical standards and transferable professional skills.

(raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md)

## Intended learning outcomes
On completion you should be able to:
1. Understand and apply appropriate concepts, tools and techniques to each stage of software development.
2. Understand and apply design patterns to software components when developing new software.
3. Show understanding of project planning, working to deadlines, and the professional/interpersonal and communication skills needed for software production.
4. Show a clear understanding of software-based systems and apply general principles in modelling software solutions.
5. Show awareness of, and ability to apply, social, professional, legal and ethical standards (laws and professional codes of conduct).

The end-of-term test covers **all five** outcomes. (raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md)

## Indicative content (topics the module may cover over 12 weeks)
- **Agile development:** Scrum, user stories and story mapping, Kanban boards, burndown charts.
- **Programming:** unit and integration testing.
- **Design patterns:** creational (factory, proxy, singleton) and structural (adaptor, decorator). *(Grouping exactly as written in the descriptor.)*
- **Version control:** Git, local and remote repositories, Git shell commands.
- **In-process communication:** building custom modules to encapsulate business logic; test-driven development.
- **Out-of-process communication:** using existing APIs to add functionality (see the Week 1 API demo).
- **Usability:** basic usability testing.
- **Modelling tools:** UML, class diagrams, entity-relationship diagrams.
- **Ethics:** basic ethics.

(raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md)

## Teaching hours
| Activity | Hours | Share |
|---|---|---|
| Lecture | 24 | 24% |
| Seminar | 36 | 36% |
| Self-guided | 40 | 40% |
| **Total** | **100** | 100% |

Why only 100 and not 200? Because this module has only 10 assessment credits; the other 10 are assessed by UDE4039CM (ITB Activity Led Learning Project 1). All semester modules together still add up to 600 hours. Teaching uses lectures, labs, online activities and group work, plus guided reading and self-study; formative (practice) assessment prepares you for the summative test. (raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md)

## Assessment
- **Tst (Applied Core), 10 credits:** a **1-hour end-of-term online quiz**, covering learning outcomes 1–5.
- **Re-assessment:** a new test.
- **Pass requirement:** test ≥ 40% **and** module mark ≥ 40%.
- **Also:** the content of this module is assessed through the ITB project, see [ude4039cm/overview](../ude4039cm/overview.md) and [ude4039cm/assessments](../ude4039cm/assessments.md).

Details: [ude4001cm/assessments](assessments.md). (raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md)

## Reading list (Recommended Reading; no Essential Reading is listed)
1. Allbee, B. (2018) *Hands-On Software Engineering with Python: Move beyond basic programming and construct reliable and efficient software with complex code*. Packt Publishing.
2. Cole, R. and Scotcher, E. (2015) *Brilliant Agile Project Management: A Practical Guide to Using Agile, Scrum and Kanban*. Pearson Business, 1st ed.
3. Cottrell, S. (2013) *The Study Skills Handbook*. Palgrave Macmillan, 4th ed.
4. Cottrell, S. (2015) *Skills for Success: Personal Development and Employability*. Palgrave Macmillan, 3rd ed.

Required equipment: none. Special features: none. (raw/ude4001cm/module-info/ude4001cm-software-design.pdf.md)

## Weeks
| Week | Topic | Page |
|---|---|---|
| 1 | Module intro + "Nearby Places Finder" web demo (HTML/JS + PHP + Geoapify API) | [ude4001cm/week-01-nearby-places-api-demo](week-01-nearby-places-api-demo.md) |
| 2 | Lecture 1: Requirements analysis (functional, non-functional, user, system, data requirements; elicitation) | [ude4001cm/week-02-requirements-analysis](week-02-requirements-analysis.md) |
| 2 | Lecture 1 (cont.): executive summary, problem statement, feasibility, design principles, scope, context diagrams, DFDs, use case descriptions | [ude4001cm/week-02-feasibility-scope-and-modelling](week-02-feasibility-scope-and-modelling.md) |
| 2 | Deitel ATM case study (Java code) | [ude4001cm/week-02-atm-case-study](week-02-atm-case-study.md) |
| 3 | No files were posted on the LMS for Week 3 | none |
| 4 | Data Flow Diagrams (DFD) + Spotify DFD practice | [ude4001cm/week-04-data-flow-diagrams](week-04-data-flow-diagrams.md) |

## Running example you will see everywhere
Most lecture examples use the **Apartment Complex Management System (ACMS)**: residents register, pay maintenance fees and submit maintenance requests; a property manager assigns requests to maintenance staff. Learn this example well because the class exercises (use case diagram/description, DFDs) are built on it. (raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md; raw/ude4001cm/04-tw-4/tw4-software-design.pptx.md)
