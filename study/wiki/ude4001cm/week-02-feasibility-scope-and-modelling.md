---
title: "Week 2 (part 2): Executive summary, problem statement, feasibility, scope, context diagrams, DFDs, use cases"
module: ude4001cm
week: 2
type: week
sources:
  - raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md
  - raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pdf.md
---

# Week 2 (part 2): From analysis documents to models

Continues Lecture 1 (slides 49–96). Part 1 is [ude4001cm/week-02-requirements-analysis](week-02-requirements-analysis.md). All citations: `raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md` (slide "s.N").

## 1. Executive summary (s.49–52)
**Definition:** a brief, high-level overview of a report, proposal, analysis or project that presents the most important information for **decision-makers**, so a manager/executive/client can understand purpose, key findings, major issues and recommendations **without reading the whole document**. It summarises the most important information, not everything. (s.49)

It lets readers quickly see (s.50): what the project is about; why needed; what problem; major findings; expected benefits; major risks/constraints; the analyst's recommendation; what decision/action is required.

**Typical contents, in order (s.51):**
1. Background / context
2. Problem or opportunity
3. Proposed system / project
4. Key findings
5. Benefits
6. Costs and resources (high-level)
7. Risks and constraints
8. Recommendation
9. Decision required (what management must approve, reject or decide)

**Good executive summary (s.52):** concise, clear, accurate, objective, **self-contained**, focused on decision-relevant information, written for non-technical decision-makers.

## 2. Problem statement (s.53–55)
**Definition:** a concise, structured description of the **current problem**, its causes or context, and its impact on the organisation/stakeholders. It describes the current situation and must **not prematurely propose a solution**. It answers: What is happening? Why is it a problem? Who is affected? What is the impact? (s.53)

**ACMS example (s.54):** "The apartment complex currently relies on manual and fragmented methods to manage resident information, maintenance requests, and payments. This results in duplicated or inconsistent information, delayed processing, difficulty tracking requests and payments, and increased administrative workload. Residents and management therefore lack a centralized and reliable way to access and manage important apartment-related information."

**Good problem statement (s.55):** clear; specific; **evidence-based** (from observations, interviews, documents, data); objective (no exaggeration); focused on the current state; stakeholder-oriented; **solution-neutral** (no assumed technology); relevant.

## 3. Feasibility analysis (s.56–66)
**Definition:** evaluating whether a proposed system/project is **practical, achievable and worthwhile** before significant resources are committed. Management question: "Should we proceed with this project?" (s.56)

| Feasibility | Main question | Focus |
|---|---|---|
| **Economic** | Is it worth the money? | Costs and benefits |
| **Technical** | Can we build it? | Technology and expertise |
| **Operational** | Will it work in practice? | Users and organisation |
| **Schedule** | Can we finish on time? | Time and resources |
(s.66)

**Economic feasibility (s.57–59):** do financial benefits justify costs?
- *Development costs:* software development, hardware, database infrastructure, development tools.
- *Implementation costs:* data migration, installation, training, deployment.
- *Ongoing costs:* maintenance, hosting, licences, technical support, upgrades.
- *Tangible benefits:* reduced labour costs, less paperwork, fewer errors, more revenue, lower operating expenses.
- *Intangible benefits:* customer satisfaction, better decision-making, organisational image, employee satisfaction.

**Technical feasibility (s.60–61):** does the organisation have (or can it get) the technology, infrastructure, expertise and resources to develop, implement and maintain it? Consider: hardware; software and platforms; database technology; network; cloud/server infrastructure; system integration; security technology; technical expertise; availability of developers/IT staff; scalability; compatibility with existing systems.

**Operational feasibility (s.62–63):** will it work in the organisation's real operations and will users adopt it? Questions: will users accept it? does it fit existing processes? is training needed? will it improve rather than disrupt? are policies compatible? is management supportive? are users ready for change? can the organisation maintain the new processes?

**Schedule feasibility (s.64–65):** can it be done in the required time? Factors: scope, number of developers, requirement complexity, resource availability, methodology, dependencies, testing, training and deployment, technical risks, required delivery date.

## 4. Design principles (s.67–68)
**Definition:** fundamental guidelines for creating systems that are usable, effective, efficient, reliable, maintainable and aligned with organisational needs. Question: "How should the system be designed to effectively satisfy its requirements?" Good design considers users, business processes, activities, design scenarios and the deployment environment, not only technology. (s.67)

**Key principles (s.68):** user-centred design; simplicity; consistency (similar functions look and behave alike); efficiency (fewer unnecessary steps); security; accessibility; flexibility (adapt to changing requirements); maintainability; scalability.

## 5. Project scope and scope creep (s.69–76)
**Scope definition:** the boundaries of a project: what it includes, what it delivers, and what is **explicitly outside** it. Questions: What will the project cover? What will the system provide? What is outside? (s.69)

**Why scope matters (s.70):** clear boundaries; prevents uncontrolled work; identifies main features; clarifies expectations; supports estimating resources/cost/time; supports feasibility; basis for planning; fewer misunderstandings; a reference for judging completion.

**Scope creep (s.71):** additional requirements, features or activities are gradually added **without evaluating their impact on cost, time and resources**.
- ACMS example (s.72): originally resident management, payments, maintenance requests, reporting. Later requests: parking, visitor management, security cameras, gym booking, smart-home control, mobile app, AI chatbot.
- Lesson (s.73): each feature may be useful, but continuous additions make the project bigger, costlier and harder to finish. *A good idea is not necessarily part of the current scope.*

**In/out of scope examples (s.74–75):**
| System | In scope | Out of scope |
|---|---|---|
| ACMS | Resident registration, apartment records, monthly fee calculation, payment recording, maintenance requests, request status tracking, management reports | Physical building security, installing cameras, electricity infrastructure, smart-home automation, replacing the external accounting system |
| Canvas (LMS) | Student registration, course enrolment, schedules, assignment submission, grade management, instructor course management, academic reports | Payroll, HR, campus security, library management, physical classroom management |

**Good scope (s.76):** clear, specific, realistic, measurable, achievable, aligned with objectives, agreed by stakeholders, documented, controlled throughout.

## 6. Context diagram (s.77–83)
**Definition:** a high-level picture that shows the **whole system as one single process** and how it interacts with **external entities** through **data flows**. The "big picture", with no internal processes or database structure. Question: "Who or what interacts with the system, and what information flows between them?" (s.77)

**Components:**
1. **The system** as one process, e.g. "Apartment Complex Management System"; internal functions (payments, residents…) are not shown separately. (s.78)
2. **External entities:** people, organisations, other systems or devices **outside the system boundary**: residents, property manager, maintenance employees, bank/payment gateway, government agency, external accounting system. (s.79)
3. **Data flows:** arrows showing direction of information. Resident → System: registration info, payment info, maintenance request. System → Resident: payment confirmation, maintenance status, notifications. (s.80)

**Does NOT show (s.81):** detailed internal processes, sub-processes, database tables, ER diagrams, algorithms, detailed UIs, programming logic, internal data stores.
Slides 82–83 show example images (links only; the images are not available as text).

## 7. Data Flow Diagram (DFD), first look (s.84–89)
**Definition:** a graphical representation of how data moves through a system, showing the **processes** that transform data, **data stores** that hold it, **external entities** that interact with it, and the **data flows** between them. Central question: "How does data move through the system, and how is it transformed?" It is about data movement, not program logic or database structure. (s.84)

**Why use a DFD (s.85):** understand information movement; see what enters/leaves; find transforming processes; find where data is stored; discover missing or unnecessary flows; communicate with non-technical stakeholders; bridge analysis and design.

**Four components (s.86):** External entity (Resident), Process (Process Payment), Data flow (Payment Details), Data store (Payment Records).

| DFD | Flowchart (s.87) |
|---|---|
| Data movement | Process/control flow |
| Where data comes from/goes | Sequence of activities/decisions |
| Shows data stores | Usually doesn't emphasise stores |
| Data flows | Control arrows |
| System analysis | Procedures/algorithms |
| "How does data move?" | "What happens next?" |

| DFD | ER diagram (s.88) |
|---|---|
| Data movement and processing | Data structure |
| Processes | Entities |
| Data flows | Relationships |
| Logical data stores | Attributes |
| System processes | Database/data model |

Slide 89 links a hotel management DFD image. Full DFD method: [ude4001cm/week-04-data-flow-diagrams](week-04-data-flow-diagrams.md).

## 8. Use case description (s.90–95)
**Definition:** a structured **textual** explanation of how an **actor** interacts with the system to achieve a specific **goal**. The use case *diagram* gives the visual overview; the *description* explains what actually happens. Question: "How does the user interact with the system to accomplish a goal?" (s.90)

**Why (s.91):** detail system behaviour; understand interaction; identify normal and alternative scenarios; identify exceptions/errors; clarify functional requirements; inform design and testing; bridge requirements and behaviour.

**Elements (s.92):** Use case name; ID; Primary actor; Goal; Trigger (event that starts it); **Preconditions** (true before); **Postconditions** (true after success); **Main success scenario** (normal steps); **Alternative flows** (other valid paths); **Exception flows** (errors); Business rules; Special requirements (security, performance, usability…).

**ACMS example: Submit Maintenance Request (s.93)**
- ID: UC-03. Primary actor: Resident. Goal: submit a maintenance problem for their apartment. Trigger: resident wants to report a problem.
- Preconditions: resident is registered, logged in, and associated with an apartment.
- Postconditions: request recorded; unique request ID generated; status set to Submitted; property manager can view it.
(The slide does not list the main scenario or alternative flows.)

**Diagram vs description (s.94):** diagram = visual overview of *who* interacts and *what* goals they have; description = detailed scenario of *how* the interaction happens. Slide 95 links example images.

## Exercises in this week
- **Class exercise (s.96):** (1) draw a **use case diagram** for the ACMS; (2) write a **use case description** for the ACMS (use the element list in s.92 and UC-03 as a model).

## Likely exam/quiz points
- Nine typical sections of an executive summary; it is self-contained and for non-technical decision-makers.
- A problem statement is solution-neutral and evidence-based; four questions it answers.
- Four feasibility types with their one-line questions; classify costs (development/implementation/ongoing) and benefits (tangible/intangible).
- Nine design principles.
- Scope vs scope creep; in/out-of-scope judgement; "a good idea is not necessarily in scope".
- Context diagram: system as one process; what it does not show.
- Four DFD components; DFD vs flowchart vs ERD.
- Use case description elements; preconditions vs postconditions; alternative vs exception flows; diagram vs description.
