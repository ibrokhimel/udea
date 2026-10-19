---
title: "Week 2 (part 1): Requirements Analysis"
module: ude4001cm
week: 2
type: week
sources:
  - raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md
  - raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pdf.md
---

# Week 2 (part 1): Requirements Analysis

Week 2 has a 96-slide "Lecture 1" by Khusanbek Gafurov (Fall 2026) plus the Java ATM case study. The .pptx and .pdf are the same deck. This page covers slides 2–48 (requirements). Slides 49–96 are in [ude4001cm/week-02-feasibility-scope-and-modelling](week-02-feasibility-scope-and-modelling.md); the code is in [ude4001cm/week-02-atm-case-study](week-02-atm-case-study.md).
All citations below are to `raw/ude4001cm/02-tw-2/ude4001cm-software-design-presentation-1.pptx.md` (slide numbers given as "s.N").

Running example: **ACMS = Apartment Complex Management System.**

## 1. What is requirement analysis? (s.2–8)
**Definition:** the systematic process of **identifying, collecting, analysing, documenting and validating** what a proposed information system must do to meet the needs of its users and organisation. It answers **"What does the system need to do?"**, not *how* it will be built. (s.2)

**Main objectives (s.3):**
- Understand the business problem and organisational needs.
- Identify stakeholders and their expectations.
- Determine functional requirements.
- Determine non-functional requirements (security, performance, usability, reliability).
- Identify business rules, constraints and assumptions.
- Remove ambiguity, contradictions and unnecessary requirements.
- Establish a clear foundation for design and development.

**Why it matters (s.4):** poor requirements lead to a system that does not solve the real problem, missing/incorrect functions, higher cost and delays, frequent changes, user dissatisfaction, project failure. Principle: *the quality of the final system depends heavily on the quality of its requirements.*

**ACMS example (s.5–6):** the manager says "We need a system to manage apartments." Analysis asks: what apartment data is stored? who can register residents? how are maintenance fees calculated? how are payments recorded? can residents submit maintenance requests? who can see financial information? what reports? what security restrictions? The vague request becomes **clear, testable requirements**.

**Key takeaway (s.7):** requirement analysis turns stakeholder needs and business problems into a clear, structured specification of what the system should accomplish.

**Requirement ≠ solution (s.8):**
- Requirement: "Residents should be able to receive notifications about unpaid maintenance fees." (WHAT)
- Solution: "The system will send notifications through Telegram." (HOW)

## 2. Functional requirements (s.9–13)
**Definition:** what the system **must do**: the services, functions, processes and behaviours it provides. Question: "What functions must the system perform?" They usually describe user–system interactions and how the system responds to events/inputs. (s.9)

**ACMS examples (s.10):** the system shall allow residents to register and log in; allow managers to add/update/remove apartment records; allow residents to submit maintenance requests; calculate monthly maintenance fees; record payments; generate payment and maintenance reports; notify residents when a payment is overdue; allow managers to assign requests to employees.

**Good functional requirements are (s.11):** Clear, Specific (one function), Unambiguous, **Testable**, Necessary, Consistent (no contradictions), Traceable (linked to a business need/stakeholder).

**Format (s.12):** "**The system shall + action**." "Shall" marks a *mandatory* requirement, not a suggestion. E.g. "The system shall generate a monthly payment report." "The system shall allow administrators to deactivate user accounts."

**Business vs functional requirement (s.13):**
- Business: "The apartment complex needs to improve maintenance request management." (organisational need)
- Functional: "The system shall allow residents to submit and track maintenance requests online." (system function)

## 3. Non-functional requirements (NFRs) (s.14–18)
**Definition:** quality attributes, performance characteristics, constraints and operating conditions of the system. Questions: "How well should it perform?", "What qualities?", "What constraints?" They do not describe a business function; they set standards the system must meet. (s.14)

**ACMS examples (s.15):** dashboard loads within 2 s under normal conditions; 99.5% monthly availability; passwords stored with secure hashing; only authorised managers access financial reports; at least 500 concurrent users; usable on desktop and mobile; automatic database backup every 24 h; compatible with supported browsers.

**Categories (s.16):**
| Category | Focus | Example |
|---|---|---|
| Performance | Speed, response time | Page loads within 2 s |
| Security | Protecting data and access | Only authorised users see financial data |
| Reliability | Consistent, dependable operation | Recovers from failures |
| Availability | How often operational | 99.5% monthly |
| Usability | Ease of learning/use | New users register easily |
| Scalability | Handling growth | More residents supported |
| Maintainability | Ease of modification | Components updated independently |
| Compatibility | Works with other systems/devices | Supported browsers |
| Accessibility | Usable by people with disabilities | Keyboard navigation |
| Compliance | Laws, regulations, policies | Personal data handled per regulations |

**Functional vs non-functional (s.17):** Functional = **WHAT** (an action/process, e.g. submit a maintenance request). Non-functional = **HOW WELL / UNDER WHAT CONDITIONS** (a measurable quality, e.g. submission completes within 2 s).

**Make NFRs measurable (s.18):** weak: "The system should be fast." Better: "The system shall display the resident dashboard within 2 seconds for 95% of requests under normal operating conditions." Measurable means it can be tested and verified.

## 4. User requirements (s.19–23)
**Definition:** the services, capabilities and qualities users expect, written **from the user's perspective**, without technical detail. Question: "What does the user need the system to help them accomplish?" They bridge business needs and detailed system requirements. (s.19)

**ACMS examples (s.20):** the resident should be able to log in; view monthly fees; pay online; submit a maintenance request; track its status; receive notifications.

**Good user requirements are (s.21):** Understandable, Relevant, Concise, Unambiguous, Complete, **Prioritised** (essential vs desirable), Verifiable.

**Who provides them (s.22):** end users, managers, customers, administrators, business owners, external stakeholders, regulatory/compliance representatives.

**Examples by stakeholder (s.23):** Resident: "I need to see whether my maintenance request has been resolved." Manager: "I need to assign maintenance requests to employees." Maintenance employee: "I need to see the tasks assigned to me."

## 5. System requirements (s.24–28)
**Definition:** detailed descriptions of functions, services, behaviours, constraints and quality attributes the system must satisfy; they translate user requirements into specifications for designers, developers and testers. Question: "What exactly must the system provide or do?" (s.24)

**Worked example (s.25):** user requirement "Residents should be able to report maintenance problems" becomes: the system shall provide a maintenance request form; let the resident enter a description; select a category; attach photographs; generate a unique request ID; record date and time; set initial status "Submitted"; notify the property manager.

**They cover both kinds (s.26):** functional (authentication, data entry and validation, calculations, searching/filtering, reports, notifications, data processing, integration) and non-functional (performance, security, reliability, availability, usability, scalability, maintainability, compatibility).

**Good system requirements are (s.27):** Specific, Unambiguous, Complete, Consistent, **Feasible**, Testable, Traceable, Prioritised.

**User vs system requirement (s.28):**
| User requirement | System requirement |
|---|---|
| High-level | Detailed |
| For users/stakeholders | For technical/dev teams |
| User goals | System behaviour |
| Less technical | More precise and technical |
| May be somewhat ambiguous | Should be unambiguous |
| "Residents can pay fees online." | "The system shall allow authenticated residents to submit an online payment using supported payment methods." |

## 6. Requirements elicitation (s.29–40)
**Definition:** collecting information from stakeholders and the existing business environment to discover requirements (the slide title also calls it "Observational Study"). The analyst investigates what users currently do, their problems, information needs, existing processes, expected improvements, and organisational rules/constraints. Goal: know *what* before deciding *how*. (s.29)

| Technique | What it is | Advantages | Limitations |
|---|---|---|---|
| **Interviews** (s.31–32) | Analyst talks directly to stakeholders. E.g. ask the manager "How do you currently record maintenance requests?" | Detailed info, immediate clarification, follow-up questions | Time-consuming, subjective answers, people forget/omit things |
| **Questionnaires / surveys** (s.33–34) | Structured questions to many people. E.g. "How satisfied are you with the current maintenance request process?" | Reach many, cheap, easy to compare; good for quantitative analysis and distributed users | Little follow-up, questions misunderstood, low response rates |
| **Observation** (s.35–37) | Watch users do real tasks in their normal environment | Shows the *actual* process, hidden activities and workarounds, inefficiencies, context | Time-consuming, people act differently when watched (s.37), some activities may not happen during observation, analyst may misinterpret |
| **Document analysis** (s.38) | Examine existing forms, reports, invoices, spreadsheets, user manuals, system documentation | Reveals current processes, data and business rules | (none listed) |
| **Focus group** (s.39) | Facilitated discussion with a small group, e.g. 8–10 residents | Many perspectives at once: common problems, different expectations, ideas, disagreements | Dominant participants sway it; quiet ones contribute less |

**Observation example (s.36):** the manager says "I record maintenance requests and assign them to employees", but observation shows: receives a Telegram message → writes it into a spreadsheet → calls an employee → updates another document → phones the resident later → changes the status manually. Observation reveals the real workflow and unnecessary manual steps. Users may forget, think things too obvious, do them automatically, or be unaware of them. (s.35–36)

**Combine techniques: no single one is sufficient (s.40):** interviews → individual detail; questionnaires → many users; observation → real workflows; document analysis → existing data/procedures; focus groups → group opinions; **workshops** → collaboration and agreement; **prototyping** → interface/usability needs; **brainstorming** → generating ideas; **existing system analysis** → current systems and problems.

## 7. Data requirements (s.41–48)
**Definition:** the information the system must **collect, store, process, maintain and provide**. Questions: what data? where from? how stored/organised? who accesses it? They are the foundation for database design and data modelling. (s.41)

**They identify (s.42):** data **entities** (major objects), **attributes** (properties), **relationships**, data **sources**, **inputs**, **outputs**, **validation rules**, **retention** (how long kept), **security** (who can access/modify).

**ACMS entities and attributes (s.43–44):**
- Apartment: ID, number, floor, area, number of rooms, status.
- Resident: ID, full name, phone, email, apartment ID, move-in date.
- Payment: ID, resident ID, amount, date, period, status, method.
- Maintenance request: ID, resident ID, apartment ID, category, description, submission date, assigned employee, status, completion date.

**Data vs functional requirement (s.45):** "The system shall record payments." (functional) vs "The system shall store payment ID, amount, date, and payment method." (data). "The system shall generate a payment report." vs "The report shall use resident and payment data."

**Validation rules (s.46):** valid phone format; valid email; payment amount > 0; apartment number must exist; request must have a description; payment date in a valid format; no resident assigned to a non-existent apartment. These protect data quality and integrity.

**Data security (s.47):** resident sees only their own payments; manager sees all payments; maintenance employee sees requests but not residents' finances. Ask: who can view / create / modify / delete? what must be protected?

**To data modelling (s.48):** Resident *lives in* Apartment; Resident *makes* Payment; Resident *submits* Maintenance Request. These relationships go into an **Entity-Relationship Diagram (ERD)**, the base for database design.

## Exercises in this week
- Class exercise (s.96): draw a **use case diagram** and write a **use case description** for the ACMS (see [ude4001cm/week-02-feasibility-scope-and-modelling](week-02-feasibility-scope-and-modelling.md)).
- Study the ATM case study code: [ude4001cm/week-02-atm-case-study](week-02-atm-case-study.md).

## Likely exam/quiz points
- Definition of requirement analysis; it answers "what", not "how"; requirement vs solution.
- Functional = WHAT; non-functional = HOW WELL / UNDER WHAT CONDITIONS. Classify given statements.
- "The system shall…" format and why "shall".
- The 10 NFR categories with an example each; rewrite a vague NFR to be measurable.
- Characteristics lists (functional: clear, specific, unambiguous, testable, necessary, consistent, traceable).
- Business vs functional; user vs system requirements (table s.28).
- Five elicitation techniques with one advantage and limitation each; why observation finds hidden steps.
- Data requirements: entities, attributes, relationships, validation, security; leads to an ERD.
