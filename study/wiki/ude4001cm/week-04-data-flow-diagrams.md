---
title: "Week 4: Data Flow Diagrams (DFD) and the Spotify DFD practice"
module: ude4001cm
week: 4
type: week
sources:
  - raw/ude4001cm/04-tw-4/tw4-software-design.pptx.md
  - raw/ude4001cm/04-tw-4/tw4-software-design-dfd-practice.pdf.md
---

# Week 4: Data Flow Diagrams (DFD)

(Week 3 had no files on the LMS.) Week 4 has a 26-slide lecture, "Software Design – DFD", by Khusanbek Gafurov, and a 5-page **Spotify DFD practice** PDF. Slide citations "s.N" refer to (raw/ude4001cm/04-tw-4/tw4-software-design.pptx.md). The first DFD intro is in [ude4001cm/week-02-feasibility-scope-and-modelling](week-02-feasibility-scope-and-modelling.md).

## 1. What is a DFD? (s.2–3)
A **Data Flow Diagram** is a graphical representation of how data **enters** a system, how the system **processes** it, where the data is **stored**, and where it **goes**. It is about data movement, **not** program code, screens or physical hardware. (s.2)

ACMS example: Resident → submits maintenance request → System → stores request → Maintenance Staff receives request. (s.3)

## 2. The four components (s.4, s.16)
| Component | Meaning | ACMS example |
|---|---|---|
| **External entity** | A person or system outside the system | Resident |
| **Process** | An activity that transforms data | Submit Maintenance Request |
| **Data flow** | Data moving between components | Maintenance Request |
| **Data store** | A place where data is stored | Maintenance Requests |

Slide 16 shows the symbols: a **process** box with a number (e.g. "1.1") and a process name, a **data store** labelled with its name, and an **external entity** labelled with its name. The exact shapes are not visible in the text extraction. (s.16)

**Four questions to ask about any DFD (s.5):** 1) Who provides the data? (external entity, e.g. Resident) 2) What process uses it? (process) 3) What data is produced or moved? (data flow, e.g. Request) 4) Where is it stored? (data store, e.g. Database)

## 3. Worked example: ACMS, step by step (s.6–15)
**System description (s.6):** "Residents can register in the system. They can submit maintenance requests for their apartments. The property manager reviews the requests and assigns them to maintenance staff. Maintenance staff update the status of requests. The system stores resident information, apartment information, payment information, and maintenance requests."

**Step 1: find the external entities (s.7–8).** Ask who interacts with the system but is outside it: **Resident, Manager, Maintenance Staff**. Rule: an external entity sends data to the system, receives data from it, or both. The Resident sends registration info, maintenance requests and payment info, and gets back confirmations, payment receipts and request status.

**Step 2: find the processes (s.9–11).** Ask what the system does with the data, and **look at the verbs** in the description: register resident, submit maintenance request, review request, assign request, update request status, process payment. Simplified into:
- 1.0 Manage Residents
- 2.0 Manage Maintenance Requests
- 3.0 Manage Payments

**Naming rule (s.11):** a process name = **verb + noun**. Good: "Manage Residents", "Process Payment", "Register Resident". Bad: "Resident", "Payment", "Database".

**Step 3: find the data flows (s.12).** What information moves?
- Resident → Registration Information → Manage Residents
- Resident → Maintenance Request → Manage Maintenance Requests
- Manage Maintenance Requests → Request Status → Resident
- Property Manager → Assigned Work → Manage Maintenance Requests
- Maintenance Staff → Status Update → Manage Maintenance Requests

**Step 4: find the data stores (s.13).** Where is information kept? Resident Database, Apartment Database, Payment Records, Maintenance Request Records. E.g. Manage Residents → Resident Information → Resident Database; Manage Maintenance Requests → Maintenance Request → Maintenance Request Database.

**Summary (s.14–15):**
- Entities: Resident, Property Manager, Maintenance Staff
- Processes: Manage Residents, Manage Maintenance Requests, Manage Payments
- Stores: Resident Database, Apartment Database, Payment Records, Maintenance Request Records
- Flows: Registration Information, Maintenance Request, Request Status, Assignment Information, Status Update, Payment Information, Payment Receipt

## 4. Order of construction (s.17)
0. System description → 1. Identify external entities → 2. Identify processes → 3. Identify data stores → 4. Identify data flows → 5. Connect the components.
(Note the order: stores come before flows here, while the worked example on s.12–13 did flows first.)

## 5. Context diagram vs DFD (s.18–19)
- **Context diagram:** the whole system is **one process** (e.g. Resident → Apartment Management System → Resident), with no internal processing. It answers: who interacts with the system and what information crosses the **system boundary**? (s.18)
- **DFD (Level 0):** we "open" the system and show its major processes, e.g. 1.0 Manage Residents, 2.0 Manage Apartments, 3.0 Manage Maintenance, 4.0 Manage Payments. (s.19)

## 6. Five common mistakes (s.20–24)
| # | Mistake | Wrong | Correct |
|---|---|---|---|
| 1 | Using an **action** as a data flow label | Resident → *Submit Request* → System | Resident → *Maintenance Request* → System (flows are named with **nouns**, i.e. data) |
| 2 | Connecting **two external entities** directly | Resident → Maintenance Staff | Resident → Maintenance Request → Process → Work Assignment → Maintenance Staff (data should pass through a process) |
| 3 | Connecting an **external entity directly to a data store** | Resident → Resident Database | Resident → Registration Information → Manage Residents → Resident Information → Resident Database (entities don't manipulate the database directly in a logical DFD) |
| 4 | **Process with no input** | Process Payment → Payment Database (where did the data come from?) | Resident → Payment Information → Process Payment → Payment Records |
| 5 | **Process with no output** | Resident → Registration Information → Register Resident (nothing comes out) | Also add Register Resident → Registration Confirmation → Resident |

## 7. Spotify DFD practice (PDF)
**Scenario (p.2):** the Spotify Music Streaming System lets users **register, log in, search** songs/artists/albums, **stream** music, **create and manage playlists**, and get **personalised recommendations**. It retrieves music information from the music database, streams audio, and stores user information, playlists and **listening history**. It analyses listening activity and preferences for recommendations. It manages **Premium subscriptions** via an external **payment gateway** (process payments, update subscription status). **Artists/content providers** supply music files and metadata; **advertisers** provide ads for eligible users. (raw/ude4001cm/04-tw-4/tw4-software-design-dfd-practice.pdf.md)

Pages 3–5 show three drafts of the diagram. Only the text labels survived extraction, so the arrows and their directions cannot be read:

- **Draft 1 (p.3):** entities User, Artist, Payment gateway, Advertiser. Processes 1.1 Register user, 1.2 Process requests, 1.3 Manage streams, 1.4 Process payments. Stores: Music, Streams, Payment, Ads.
- **Draft 2 (p.4):** processes 1.1 Manage user, 1.2 Search music, 1.3 Stream music, 1.4 Manage playlist, 1.5 Manage recommendations, 1.6 Manage subscriptions. Stores: Music, Streams, Subscriptions, Recommendations, User, Playlist, Listening history.
- **Final (p.5):** processes 1.1 Process history, 1.2 Search music, 1.3 Manage user, 1.4 Manage subscriptions, 1.5 Manage recommendations, 1.6 Stream music, 1.7 Manage playlist. The same stores (Recommendations shown as "Recomms data"). Data-flow labels: User info, User data, Search input, Search output, Payment request, Subs info, Ads info, History info, Playlist info, Stream data, Stream source, Recomm input, Recomm data, List history.

(raw/ude4001cm/04-tw-4/tw4-software-design-dfd-practice.pdf.md)

What the drafts teach: the first draft has vague processes ("Process requests", "Manage streams"). The later drafts split them into one verb+noun process per function in the description, and add a data store for each kind of stored data (users, playlists, listening history, subscriptions, recommendations). This reading is an interpretation of the label changes.

## Exercises in this week
1. **Online Library System (s.25–26):** "A student searches for books using the library system. The system displays available books. The student can request an available book. The librarian reviews borrowing requests and approves or rejects them. The system stores student information, book information, and borrowing records." Identify A) external entities, B) processes, C) data stores, D) data flows. Then draw 1) a **Context Diagram** and 2) a **Level 0 DFD**. (No model answer was provided.)
2. **Spotify DFD practice:** build a DFD from the Spotify description. Pages 3–5 of the PDF show the instructor's versions. (raw/ude4001cm/04-tw-4/tw4-software-design-dfd-practice.pdf.md)

## Likely exam/quiz points
- DFD definition: data movement, not code, screens or hardware.
- Four components with examples; process naming = verb + noun; data flows named as data (nouns).
- Find processes by looking at the **verbs** in a description.
- Construction order (s.17).
- Context diagram = one process + external entities + boundary flows; Level 0 = major numbered processes.
- The five mistakes: action as flow, entity↔entity, entity↔store, process with no input, process with no output.
- Given a short scenario (library, Spotify), list entities, processes, stores and flows.
