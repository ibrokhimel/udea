---
title: "Week 1: Project launch, 14 questions about your project"
module: ude4039cm
week: 1
type: week
sources:
  - raw/ude4039cm/01-project-launch-systematic-review-methods/project-questions.pptx.md
  - raw/ude4039cm/01-project-launch-systematic-review-methods/questions-about-project.docx.md
---

# Week 1: Project launch, "Think About Your Own Project"

The LMS folder is titled "Project launch & systematic review methods". It contains an 18-slide deck that walks through **14 questions** about a project, each with a worked example, and a Word file that lists the same 14 questions. The posted material contains nothing about systematic review methods. Slide citations "s.N" refer to (raw/ude4039cm/01-project-launch-systematic-review-methods/project-questions.pptx.md).

## How the session works (s.2)
1. **Choose a project** you own or care about (coursework build, start-up idea, club event, volunteering scheme). It can be real or imagined.
2. **Answer all 14 questions** in order.
3. **Build 8–10 slides**, grouped as definition, people, risk and delivery. Use one slide per group, not one per question.
4. **Present & defend**, and expect 2–3 challenge questions from peers.

**Running example: CampusCompass.** A mobile app that helps first-year students find rooms, timetabled classes and society events on a large campus. It is built by 5 students over one semester with a **£2,000** Students' Union innovation grant. (s.2)

## The 14 questions, with the key ideas

### Q1. Types of projects, by purpose (s.3)
| Type | What it is | Traits | Example |
|---|---|---|---|
| **Strategic** | New, innovative products/services/facilities to capture markets or meet long-term goals | Driven by opportunity; high uncertainty and high reward; sponsored at senior level | Launching an electric vehicle range |
| **Operational** | Improves current operations: cuts cost, boosts efficiency or quality | Driven by performance gaps; lower risk, measurable savings; owned by the function that benefits | Automating a warehouse process |
| **Compliance** | Done because it must be, to meet standards or regulations | Driven by law; non-negotiable deadline; failure brings penalties | A GDPR or fire-safety upgrade |

CampusCompass is mainly **strategic**, with a **compliance** strand (GDPR for location data). A project can sit in more than one category. Tip: *a project's purpose decides who sponsors it and how failure is judged.*

### Q2. Define your project (s.4)
A good definition covers five things: **Purpose** (what problem, for whom), **Scope** (in, and also out), **Deliverables** (what physically exists at the end), **Timeline** (start, milestones, finish), **Success criteria** (numbers that prove it worked). Write it as a paragraph you could say in 30 seconds.
Example: scope = iOS/Android app with indoor room search, timetable import and events. *Out of scope:* catering, parking, staff features. Deliverables: published app, admin web panel, user guide, final report. Timeline: 14 weeks (research wk 1–3, build 4–11, pilot 12–13, handover 14). Success: 400 downloads in month 1, room found in under 20 s, satisfaction above 4.0/5. Push for numbers: "students will be happier" is not a criterion.

### Q3. Classify your project (s.5)
Classify on these axes and give reasons: **Purpose** (strategic + compliance), **Domain** (IT/software + service design), **Approach** (Agile, 2-week sprints), **Scale** (small: 5 people, £2,000, one semester), **Funding** (grant, not-for-profit, internal client), **Complexity** ("complicated, not complex": the technology is known but user behaviour is not). One-line version: "a small, strategic, grant-funded, agile software project … low technical risk, high uncertainty about what users want." Why it matters: the type decides your method, documents and controls. Calling an agile project "waterfall" "will cost you three weeks". (The slide shows six axes; the speaker notes say "all five axes".)

### Q4. Dream project (s.6)
Think about **Scale** (no budget ceiling), **Impact** (whose life changes measurably) and **Legacy** (what exists in 10 years). Example: "One Campus, Every City", a national platform for every UK campus with offline maps, step-free routing and BSL guidance. It would reach 1.2 million students and reduce first-term dropout among disabled and international students. It needs 130 university partners, a team of about 30 and about £4 million over 3 years. **Naming the gap between the dream and reality honestly is part of a good answer.**

### Q5. Stakeholders and influencers: power/interest grid (s.7)
| | Low interest | High interest |
|---|---|---|
| **High power** | **Keep satisfied:** IT security, Data Protection Officer | **Manage closely:** SU sponsor, supervisor |
| **Low power** | **Monitor:** campus cafés, bus operator | **Keep informed:** first-years, society committees |

A **stakeholder** is *affected by* the project; an **influencer** *changes whether it survives*. For CampusCompass the key influencers are the SU sponsor (holds the grant), the DPO (can block location tracking) and two student reps (who sway 300 first-years). For each, state what they want, what they fear and how often you talk to them. Ask yourself who could kill the project with one email.

### Q6. Consequences of failure (s.8)
Four kinds: **Financial** (£2,000 unrecovered), **Time and people** (5 students × 14 weeks), **Reputation and trust** (SU less willing to fund again), **The original problem persists**. Define "not successful" first, using three degrees: **Late** (ships in week 18, misses freshers' week, value halves), **Reduced** (on time with room search only, still useful), **Abandoned** (nothing ships, zero salvage). Say which one you are protecting against.

### Q7. Assets to leverage (s.9)
Six kinds: **People and skills** (two members have shipped React Native apps); **Tools and technology** (free Figma, GitHub Education); **Data and knowledge** (Estates floor plans); **Relationships** (SU president, 40 society chairs); **Money and facilities** (£2,000, lab space, test devices); **Brand and trust** (university logo). An asset only counts if you can actually use it this semester, so name the person or licence. "Our motivation" is not an asset.

### Q8. Focus areas (s.10)
Effort should follow **risk and value, not comfort**. The team is strong at coding, so coding is not where the project will fail. User research 20% (biggest unknown), data and privacy 10% (non-negotiable), launch 15% (an app nobody downloads has failed). Name your top three focus areas and the risk each one reduces. (The full percentage chart was an image, so only these figures survived extraction.)

### Q9. Lessons from your last project (s.11)
| What went wrong | Specific action now |
|---|---|
| Scope grew weekly | Frozen backlog; new ideas go to v2, in writing |
| One person held all the knowledge | Pair on every critical component |
| Testing left to the end | Automated tests from sprint 1 |
| Decisions not written down | One-page decision log updated in the meeting |
| Client saw nothing until week 10 | Demo to first-years every 2 weeks |

Each lesson needs a **specific, checkable** action. "Communicate better" is not an action.

### Q10. Key decisions (s.12)
Wk 1 **Scope** (which 3 features in v1), Wk 3 **Technology** (native or cross-platform), Wk 4 **Data** (store location data at all?), Wk 8 **Trade-off** (cut scope or extend time), Wk 12 **Release** (pilot with 50 users or open launch). For each, say who decides and by when. The "hinge" decision was #3: they chose to store nothing and route on-device, giving a slightly worse product but a project that survives (no month-long data review).

### Q11. Team autonomy (s.13)
A scale from less to more autonomy: **Told** (decisions made for the team) → **Consulted** (team advises, sponsor decides) → **Delegated** (team decides within agreed limits) → **Autonomous** (team owns scope, method, budget). CampusCompass is **Delegated**: it chooses its own features, tools, hours and sprints, but cannot spend over £200, use the university brand or collect personal data without sign-off. Every sign-off is a queue, so more autonomy means more speed.

### Q12. Risk (s.14)
Score each risk as **likelihood × impact**, then choose a response:
| Risk | L | I | Response |
|---|---|---|---|
| Data-protection approval refused/delayed | Med | High | **Avoid**: never store personal location |
| Team member drops out | Med | High | **Reduce**: pairing, shared repo |
| Estates floor plans incomplete | High | Med | **Reduce**: survey 3 worst buildings in week 2 |
| Under 100 downloads | Med | Med | **Reduce**: society partnerships, freshers' stand |
| App store rejects build | Low | High | **Transfer**: submit in week 11, web version as fallback |

Give an **overall verdict**. Here it is *medium*: the exposure is approval and adoption, not code. Two risks could stop the project, so each has an owner and a weekly check. (Response types shown: avoid, reduce, transfer.)

### Q13. Personal passion (s.15)
Tell a **story**, not a value statement: "I got lost twice in my first week and missed a lab…". Be specific, connect your passion to a scope decision, and name what keeps you going.

### Q14. Accountability: RACI (s.16)
**R**esponsible (does the work) · **A**ccountable (answers for it; **only one per row**) · **C**onsulted · **I**nformed.
| Deliverable | Amir (PM) | Bea (Dev) | Chen (Dev) | Dami (UX) | Eva (QA) | SU Sponsor |
|---|---|---|---|---|---|---|
| User research report | A | I | I | R | C | I |
| App build: room search | A | R | R | C | C | I |
| Data-protection sign-off | R/A | C | I | I | I | C |
| Test plan & pilot | A | C | C | I | R | I |
| Launch campaign | C | I | I | R | I | A |
| Final report & handover | R/A | C | C | C | C | I |
Rule: if two people are accountable, nobody is.

## The presentation (s.17–18)
- Slides 1–3, **the project**: Q1–4. Slides 4–5, **the people**: Q5, 11, 14. Slides 6–7, **the risk**: Q6, 9, 12. Slides 8–10, **the plan**: Q7, 8, 10, 13.
- **Marked on:** clarity of the definition (could a stranger repeat it back?); evidence and numbers, not adjectives; honesty about risk and unknowns; how you handle challenge questions.
- **Three things that sink a presentation:** no scope boundary; a stakeholder list of nouns with no names or interests; claiming low risk.
- You cannot submit CampusCompass itself; it must be your own project. Write one sentence per question tonight. Take-away question: *if your project succeeds perfectly, what is different six months later?*

## Exercises in this week
1. Answer the 14 questions (listed in raw/ude4039cm/01-project-launch-systematic-review-methods/questions-about-project.docx.md) for a project of your own.
2. Build an 8–10 slide presentation using the s.17 grouping and present it at the next tutorial.

## Likely exam/quiz points
- Three project types by purpose (strategic, operational, compliance) with examples.
- Five parts of a project definition; success criteria must be numeric.
- Power/interest grid quadrants and actions; stakeholder vs influencer.
- Degrees of failure: late, reduced, abandoned.
- Autonomy scale: told, consulted, delegated, autonomous.
- Risk = likelihood × impact; responses avoid, reduce, transfer; give an overall verdict.
- RACI meanings; exactly one A per row.
