---
source_file: "UDE4001CM Software Design/04 TW 4/tw4_software_design.pptx"
module: "UDE4001CM Software Design"
week: "04 TW 4"
type: pptx
info: "26 slides"
sha256: 48608eaeee08c2ec3076c0c9684689d709b93ee41b0ccd456154ce16d94b7833
---

# tw4_software_design.pptx



### Slide 1

- Software DesignDFD
- Khusanbek Gafurov, Msc.
- Fall, 2026

### Slide 2

- What is a DFD?
- A Data Flow Diagram (DFD) is a graphical representation of:
- How data enters a system, how the system processes it, where the data is stored, and where the data goes.
- A DFD focuses on data movement, not program code, screens, or physical hardware.

### Slide 3

- What is a DFD? Example
- For example, in an Apartment Complex Management System:
- Resident -> submits maintenance request -> System -> stores request -> Maintenance Staff receives request
- The DFD allows us to visualize this movement.

### Slide 4

- The Four Basic Components
| Component | Meaning | Example ACMS |
| External Entity | Person/system outside the system | Resident |
| Process | Activity that transforms data | Submit Maintenance Request |
| Data Flow | Data moving between components | Maintenance Request |
| Data Store | Place where data is stored | Maintenance Requests |

### Slide 5

- A simple conceptual picture
- Think of every DFD as four questions:
- 1. Who provides the data?
- 2. What process uses it?
- 3. What data is produced or moved?
- 4. Where is the data stored?
- External Entity
- Resident
- Process
- Process Data
- Data Flow
- Request
- Data Store
- Database

### Slide 6

- Apartment Complex Management System
- Residents can register in the system. They can submit maintenance requests for their apartments. The property manager reviews the requests and assigns them to maintenance staff. Maintenance staff update the status of requests. The system stores resident information, apartment information, payment information, and maintenance requests.
- Let’s analyze the description

### Slide 7

- Step 1 — Find the External Entities
- Who interacts with the system but is outside the system itself?
- From our example:
- Resident
- Manager
- Maintenance Staff
- These are external entities.
- Important rule
- An external entity:
- sends data to the system, or
- receives data from the system, or
- does both.

### Slide 8

- ACMS Example
- Resident -> System
- The resident sends:
- registration information
- maintenance request
- payment information
- The system sends back:
- confirmation
- payment receipt
- request status

### Slide 9

- Step 2 — Find the Processes
- Now ask yourself:
- What does the system actually do with the data?
- Look at the verbs in the system description.
- For example:
- register resident
- submit maintenance request
- review request
- assign request
- update request status
- process payment
- These activities become processes.

### Slide 10

- Processes
- We can simplify them:
- 1.0 Manage Residents
- 2.0 Manage Maintenance Requests
- 3.0 Manage Payments

### Slide 11

- Notice something important
- Good:
- Manage Residents
- Process Payment
- Register Resident
- Bad:
- Resident
- Payment
- Database
- Processes should normally be named with a verb + noun.

### Slide 12

- Step 3 — Find the Data Flows
- What information is moving between the entity and the process?
- For example:
- Resident -> Registration Information -> Manage Residents
- Resident -> Maintenance Request -> Manage Maintenance Requests
- Manage Maintenance Requests -> Request Status -> Resident
- Property Manager -> Assigned Work -> Manage Maintenance Requests
- Maintenance Staff -> Status Update -> Manage Maintenance Requests

### Slide 13

- Step 4 — Find the Data Stores
- Where does the system keep the information?
- From ACMS:
- Resident Database
- Apartment Database
- Payment Records
- Maintenance Request Records
- These become data stores.
- For example:
- Manage Residents -> Resident Information -> Resident Database
- And:
- Manage Maintenance Requests -> Maintenance Request -> Maintenance Request Database

### Slide 14

- DFD Analysis Summary
- External entities
- Resident
- Property Manager
- Maintenance Staff
- Processes
- Manage Residents
- Manage Maintenance Requests
- Manage Payments

### Slide 15

- DFD Analysis Summary
- Data stores
- Resident Database
- Apartment Database
- Payment Records
- Maintenance Request Records
- Data flows
- Registration Information
- Maintenance Request
- Request Status
- Assignment Information
- Status Update
- Payment Information
- Payment Receipt

### Slide 16

- Components of the DFD
- Process
- Data Store
- External entity
- 1.1
- Process name
- Data store name
- Ext Entity name

### Slide 17

- Common order of DFD construction
- 0. System description
- 1. Identify external entities
- 2. Identify processes
- 3. Identify data stores
- 4. Identify data flows
- 5. Connect the components

### Slide 18

- Context Diagram vs DFD
- Context Diagram
- The entire system is represented as one process.
- For example:
- Resident -> Apartment Management System -> Resident
- There is no detailed internal processing.
- The Context Diagram answers:
- Who interacts with the system and what information crosses the system boundary?

### Slide 19

- Context Diagram vs DFD
- With DFD we open the system and show its major processes.
- Instead of:
- Apartment Management System
- we describe it in more detailed as:
- 1.0 Manage Residents
- 2.0 Manage Apartments
- 3.0 Manage Maintenance
- 4.0 Manage Payments

### Slide 20

- Common DFD construction mistakes
- Mistake 1 — Using actions as data flows:
- Resident -> Submit Request -> System Wrong!
- Resident -> Maintenance Request -> System Correct!

### Slide 21

- Common DFD construction mistakes
- Mistake 2 — Connecting two external entities directly
- Resident -> Maintenance Staff
- In a system DFD, data should normally pass through a process.
- Better approach:
- Resident -> Maintenance Request -> Process -> Work Assignment -> Maintenance Staff

### Slide 22

- Common DFD construction mistakes
- Mistake 3 — Connecting an external entity directly to a data store
- Resident -> Resident Database
- The external entity shouldn't directly manipulate the database in a logical DFD.
- Better approach:
- Resident -> Registration Information -> Manage Residents -> Resident Information -> Resident Database

### Slide 23

- Common DFD construction mistakes
- Mistake 4 — Process with no input
- A process should generally have data entering it.
- For example:
- Process Payment -> Payment Database
- But where did the payment information come from?
- Better approach:
- Resident -> Payment Information -> Process Payment -> Payment Records

### Slide 24

- Common DFD construction mistakes
- Mistake 5 — Process with no output
- Similarly:
- Resident → Registration Information → Register Resident
- And nothing comes out.
- Ask yourself:
- "What does the system produce after registration?"
- For example:
- Register Resident → Registration Confirmation → Resident

### Slide 25

- Classroom exercise
- Online Library System
- A student searches for books using the library system. The system displays available books. The student can request an available book. The librarian reviews borrowing requests and approves or rejects them. The system stores student information, book information, and borrowing records.

### Slide 26

- A. External entities
- Who interacts with the system?
- B. Processes
- What does the system do?
- C. Data stores
- What information must be stored?
- D. Data flows
- What information moves between them?
- Let’s create:
- 1. Context Diagram
- and afterwards:
- 2. Level 0 DFD