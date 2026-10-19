---
source_file: "UDE4001CM Software Design/02 TW 2/ude4001cm_software_design_presentation_1.pptx"
module: "UDE4001CM Software Design"
week: "02 TW 2"
type: pptx
info: "96 slides"
sha256: 4b328f71c856f23c0189eab0da6d07112955cc771e189573fd2e35b091bf2007
---

# ude4001cm_software_design_presentation_1.pptx



### Slide 1

- UDE4001CM – Software DesignLecture 1
- Khusanbek Gafurov, Msc.
- Fall, 2026

### Slide 2

- What is Requirement Analysis?
- Requirement Analysis is the systematic process of identifying, collecting, analyzing, documenting, and validating what a proposed information system must do to meet the needs of its users and organization.
- It answers a fundamental question:
- “What does the system need to do?”
- Rather than immediately deciding how the system will be built, requirements analysis focuses on understanding what the stakeholders actually need from the system.

### Slide 3

- Requirement Analysis
- Main Objectives
- Understand the business problem and organizational needs.
- Identify stakeholders and understand their expectations.
- Determine the system's functional requirements.
- Determine non-functional requirements, such as security, performance, usability, and reliability.
- Identify business rules, constraints, and assumptions.
- Remove ambiguity, contradictions, and unnecessary requirements.
- Establish a clear foundation for system design and development.

### Slide 4

- Why is Requirement Analysis Important?
- Poorly understood requirements can lead to:
- A system that does not solve the actual business problem.
- Missing or incorrect functionality.
- Increased development costs and delays.
- Frequent changes during development.
- User dissatisfaction.
- Project failure.
- A useful principle:
- The quality of the final system depends heavily on the quality of its requirements.

### Slide 5

- Proper Requirements Analysis example ACMS
- Example: Apartment Complex Management System
- A manager may initially say:
- “We need a system to manage apartments.”

### Slide 6

- Outcome of proper requirements analysis for ACMS
- Requirement analysis would investigate what these actually mean:
- What information about apartments must be stored?
- Who can register residents?
- How are maintenance fees calculated?
- How are payments recorded?
- Can residents submit maintenance requests?
- Who can view financial information?
- What reports are required?
- What security restrictions apply?
- The vague request is gradually transformed into clear, testable system requirements.

### Slide 7

- Key takeaway from requirements gathering
- Requirement Analysis transforms stakeholder needs and business problems into a clear, structured specification of what the information system should accomplish.

### Slide 8

- Requirements analysis ≠ solution
- For example:
- Requirement: “Residents should be able to receive notifications about unpaid maintenance fees.”
- Solution: “The system will send notifications through Telegram.”
- The first describes what is needed; the second describes how we might implement it.

### Slide 9

- What are Functional Requirements?
- Functional requirements describe what the system must do. They specify the services, functions, processes, and behaviors that the information system must provide to its users.
- They answer the question:
- “What functions must the system perform?”
- Functional requirements usually describe interactions between users and the system, as well as how the system should respond to particular events or inputs.

### Slide 10

- Examples of Functional Requirements for ACMS
- The system shall allow residents to register and log in.
- The system shall allow managers to add, update, and remove apartment records.
- The system shall allow residents to submit maintenance requests.
- The system shall calculate monthly maintenance fees.
- The system shall record resident payments.
- The system shall generate payment and maintenance reports.
- The system shall notify residents when a payment is overdue.
- The system shall allow managers to assign maintenance requests to employees.

### Slide 11

- Characteristics of Good Functional Requirements
- A good functional requirement should be:
- Clear — easy to understand.
- Specific — describes one identifiable function.
- Unambiguous — should not have multiple interpretations.
- Testable — it should be possible to verify whether the requirement has been satisfied.
- Necessary — it should contribute to the system's purpose.
- Consistent — it should not contradict other requirements.
- Traceable — it should be possible to connect the requirement to a business need or stakeholder.

### Slide 12

- Functional requirement format and example
- Functional requirements are often written using:
- “The system shall + action.”
- Examples:
- The system shall allow residents to submit maintenance requests.
- The system shall generate a monthly payment report.
- The system shall allow administrators to deactivate user accounts.
- Using “shall” helps distinguish a mandatory system requirement from a suggestion or optional feature.

### Slide 13

- Functional Requirement vs. Business Requirement
- It is useful to distinguish these:
- Business requirement:
- The apartment complex needs to improve maintenance request management.
- Functional requirement:
- The system shall allow residents to submit and track maintenance requests online.
- The business requirement explains the organizational need, while the functional requirement translates that need into a system function.

### Slide 14

- What are Non-Functional Requirements?
- Non-functional requirements (NFRs) define the quality attributes, performance characteristics, constraints, and operational conditions of an information system.
- They answer questions such as:
- “How well should the system perform?”
- “What qualities should the system have?”
- “What constraints must the system satisfy?”
- Unlike functional requirements, they generally do not describe a specific business function. Instead, they establish standards and conditions that the system must meet.

### Slide 15

- Examples of Non-Functional Requirements for ACMS
- The system shall load the dashboard within 2 seconds under normal conditions.
- The system shall be available 99.5% of the time each month.
- User passwords shall be stored using secure hashing.
- Only authorized managers shall be able to access financial reports.
- The system shall support at least 500 concurrent users.
- The interface shall be usable on desktop and mobile devices.
- The system shall automatically back up the database every 24 hours.
- The system shall be compatible with the organization's supported web browsers.

### Slide 16

- Major Categories of Non-Functional Requirements
| Category | Focus | Example |
| Performance | Speed and response time | Page loads within 2 seconds |
| Security | Protection of data and access | Only authorized users can access financial data |
| Reliability | Consistent and dependable operation | System recovers from failures |
| Availability | How often the system is operational | 99.5% monthly availability |
| Usability | Ease of learning and using the system | New users can complete registration easily |
| Scalability | Ability to handle growth | Supports increasing numbers of residents |
| Maintainability | Ease of modification and maintenance | Components can be updated independently |
| Compatibility | Ability to operate with other systems/devices | Works with supported browsers |
| Accessibility | Usability for people with disabilities | Interface supports keyboard navigation |
| Compliance | Following laws, regulations, or policies | Personal data handled according to applicable regulations |

### Slide 17

- Functional vs. Non-Functional Requirements
| Functional Requirement | Non-Functional Requirement |
| Describes what the system does | Describes how well it does it |
| Focuses on system functionality | Focuses on quality and constraints |
| Usually describes an action or process | Usually describes a measurable quality |
| Example: Submit a maintenance request | Example: Request submission should complete within 2 seconds |
- Functional = WHAT 				             Non-Functional = HOW WELL / UNDER WHAT CONDITIONS

### Slide 18

- Important: Make NFRs Measurable
- A weak non-functional requirement:
- “The system should be fast.” Incorrect!
- A better requirement:
- “The system shall display the resident dashboard within 2 seconds for 95% of requests under normal operating conditions.” Correct!
- A good NFR should preferably be specific and measurable, so that it can later be tested and verified.

### Slide 19

- What are User Requirements?
- User requirements describe the services, capabilities, and qualities that users expect from an information system.
- They are written from the user's perspective and focus on what users need to accomplish, rather than on technical implementation details.
- They answer the question:
- “What does the user need the system to help them accomplish?”
- User requirements serve as a bridge between business needs and more detailed system requirements.

### Slide 20

- Example from ACMS
- The resident should be able to log into the system.
- The resident should be able to view their monthly maintenance fees.
- The resident should be able to make a payment online.
- The resident should be able to submit a maintenance request.
- The resident should be able to track the status of their request.
- The resident should receive notifications about important updates.

### Slide 21

- Characteristics of Good User Requirements
- Understandable — users and stakeholders can easily understand them.
- Relevant — directly related to a user's goals or business needs.
- Concise — avoid unnecessary technical detail.
- Unambiguous — have a clear interpretation.
- Complete — cover important user needs.
- Prioritized — distinguish essential requirements from desirable ones.
- Verifiable — it should eventually be possible to determine whether the requirement has been satisfied.

### Slide 22

- Who Provides User Requirements?
- User requirements can come from different stakeholders, including:
- End users
- Managers
- Customers
- Administrators
- Business owners
- External stakeholders
- Regulatory or compliance representatives

### Slide 23

- Few examples of user requirements for ACMS
- Resident: “I need to see whether my maintenance request has been resolved.”
- Manager: “I need to assign maintenance requests to employees.”
- Maintenance employee: “I need to see the tasks assigned to me.”
- All three requirements contribute to the same overall system.

### Slide 24

- What are System Requirements?
- System requirements are detailed descriptions of the functions, services, behaviors, constraints, and quality attributes that an information system must satisfy.
- They translate high-level user requirements into specifications that can be understood and used by system designers, developers, testers, and other technical stakeholders.
- They answer the question:
- “What exactly must the system provide or do to satisfy the identified requirements?”

### Slide 25

- Example: Apartment Complex Management System
- User Requirement:
- “Residents should be able to report maintenance problems.”
- This is understandable to a user but does not provide enough detail for development.
- It can be translated into system requirements:
- The system shall provide a maintenance request form.
- The form shall allow the resident to enter a description of the problem.
- The system shall allow the resident to select a request category.
- The system shall allow the resident to attach photographs.
- The system shall generate a unique request ID after submission.
- The system shall record the submission date and time.
- The system shall assign the request an initial status of “Submitted.”
- The system shall notify the property manager when a new request is submitted.
- The system requirements are therefore more specific, detailed, and testable.

### Slide 26

- System requirements can cover both functional and non-functional aspects.
- Functional system requirements
- User authentication
- Data entry and validation
- Calculations
- Searching and filtering
- Report generation
- Notifications
- Data processing
- Integration with other systems
- Non-functional system requirements
- Performance
- Security
- Reliability
- Availability
- Usability
- Scalability
- Maintainability
- Compatibility

### Slide 27

- Characteristics of Good System Requirements
- Specific — describes exactly what is required.
- Unambiguous — has only one reasonable interpretation.
- Complete — contains the necessary information.
- Consistent — does not conflict with other requirements.
- Feasible — can realistically be implemented.
- Testable — can be verified through testing or inspection.
- Traceable — can be linked back to a user or business requirement.
- Prioritized — its importance is identified.

### Slide 28

| User Requirement | System Requirement |
| High-level | Detailed |
| Written for users/stakeholders | Written for technical and development teams |
| Focuses on user goals | Specifies system behavior |
| Less technical | More precise and technical |
| May contain some ambiguity | Should be unambiguous |
| Example: “Residents can pay fees online.” | Example: “The system shall allow authenticated residents to submit an online payment using supported payment methods.” |

### Slide 29

- Requirements Elicitation Techniques aka Observational Study
- Requirements elicitation is the process of collecting information from stakeholders and the existing business environment to discover and understand system requirements.
- A systems analyst needs to investigate:
- What users currently do
- What problems they experience
- What information they need
- What processes currently exist
- What improvements they expect
- What rules and constraints the organization follows
- The goal is to discover what the system should accomplish before deciding how it should be designed.

### Slide 30

- Common Requirements Elicitation Techniques
- 1. Interviews
- The analyst directly communicates with stakeholders to gather detailed information.
- 2. Questionnaires / Surveys
- A structured set of questions distributed to a large number of users or stakeholders.
- 3. Observation
- 4. Document Analysis
- 5. Focus groups

### Slide 31

- Interviews
- The analyst directly communicates with stakeholders to gather detailed information.
- Useful for:
- Understanding individual needs
- Exploring complex processes
- Asking follow-up questions
- Discovering problems and expectations
- Example:
- Interview an apartment manager:
- “How do you currently record maintenance requests?”
- “What problems occur when assigning requests to employees?”

### Slide 32

- Interviews pros and cons
- Advantages:
- Detailed information
- Immediate clarification
- Allows follow-up questions
- Limitations:
- Time-consuming
- Responses may be subjective
- Interviewees may forget or omit information

### Slide 33

- Questionnaires / Surveys
- A structured set of questions distributed to a large number of users or stakeholders.
- Useful for:
- Collecting opinions from many people
- Identifying common problems
- Quantitative analysis
- Reaching geographically distributed users
- Example:
- Residents could be asked:
- “How satisfied are you with the current maintenance request process?”
- “Which method would you prefer for submitting a maintenance request?”

### Slide 34

- Questionnaires / Surveys Pros and Cons
- Advantages:
- Can reach many respondents
- Relatively inexpensive
- Easy to compare responses
- Limitations:
- Limited opportunity for follow-up
- Questions can be misunderstood
- Response rates may be low

### Slide 35

- Observation
- What is Observation?
- Observation involves watching users perform their actual tasks in their normal working environment.
- Instead of asking:
- “How do you process a payment?”
- the analyst observes the employee actually processing a payment.
- This can reveal details that users may:
- Forget to mention
- Consider too obvious to explain
- Perform automatically
- Be unaware that they are doing

### Slide 36

- Apartment Complex Management System Observation Example
- An analyst observes a property manager handling a maintenance request.
- The analyst may discover that the manager:
- Receives a Telegram message from a resident.
- Writes the request into a spreadsheet.
- Calls a maintenance employee.
- Updates another document.
- Contacts the resident later by phone.
- Manually changes the request status.
- The manager may simply say:
- “I record maintenance requests and assign them to employees.”
- Observation reveals the actual workflow and potentially unnecessary manual steps.

### Slide 37

- Observation Pros and Cons
- Advantages
- Shows the actual process, not just the reported process.
- Reveals hidden activities and workarounds.
- Helps identify inefficiencies.
- Provides context about the working environment.
- Limitations
- Can be time-consuming.
- Users may behave differently when being observed.
- Some activities may not occur during the observation period.
- The analyst may misinterpret what they see.

### Slide 38

- What is Document Analysis?
- The analyst examines existing organizational documents and records to understand current processes, information, and business rules.
- Forms
- Reports
- Invoices
- Spreadsheets
- User manuals
- Existing system documentation

### Slide 39

- What is a Focus Group?
- A focus group is a structured discussion involving a small group of stakeholders led by a facilitator.
- For example:
- 8–10 apartment residents discuss their experiences with the current maintenance system.
- The analyst can discover:
- Common problems
- Different user expectations
- Suggested improvements
- Areas of disagreement
- Advantage: Multiple perspectives can be gathered simultaneously.
- Limitation: Dominant participants may influence the discussion and quieter participants may contribute less.

### Slide 40

- Combining Elicitation Techniques
- No Single Technique Is Sufficient
- Different techniques reveal different types of information.
| Technique | Particularly Useful For |
| Interviews | Detailed individual perspectives |
| Questionnaires | Large numbers of users |
| Observation | Actual workflows and behavior |
| Document Analysis | Existing data and business procedures |
| Focus Groups | Opinions and group perspectives |
| Workshops | Collaboration and requirement agreement |
| Prototyping | Discovering interface and usability needs |
| Brainstorming | Generating ideas and possible requirements |
| Existing System Analysis | Understanding current systems and problems |

### Slide 41

- What are Data Requirements?
- Data requirements specify the information that an information system must collect, store, process, maintain, and provide to its users.
- They answer questions such as:
- “What data does the system need?”
- “Where does the data come from?”
- “How should it be stored and organized?”
- “Who needs to access it?”
- Data requirements provide an important foundation for database design and data modeling.

### Slide 42

- What Do Data Requirements Identify?
- Data entities — the major objects about which information is maintained.
- Data attributes — properties describing those entities.
- Relationships — how different data entities are connected.
- Data sources — where information originates.
- Data inputs — information entered into the system.
- Data outputs — information produced by the system.
- Data validation rules — requirements that ensure data is accurate and valid.
- Data retention — how long information should be maintained.
- Data security — who can access or modify particular information.

### Slide 43

- Example from ACMS
- Apartment Data
- Possible attributes include:
- Apartment ID
- Apartment number
- Floor
- Area
- Number of rooms
- Apartment status
- Resident Data
- Possible attributes include:
- Resident ID
- Full name
- Phone number
- Email
- Apartment ID
- Move-in date

### Slide 44

- Example from ACMS
- Payment Data
- Possible attributes include:
- Payment ID
- Resident ID
- Amount
- Payment date
- Payment period
- Payment status
- Payment method
- Maintenance Request Data
- Possible attributes include:
- Request ID
- Resident ID
- Apartment ID
- Request category
- Description
- Submission date
- Assigned employee
- Status
- Completion date

### Slide 45

- Data Requirements vs. Functional Requirements
| Functional Requirement | Data Requirement |
| What the system must do | What information the system must manage |
| Describes processes/actions | Describes information |
| “The system shall record payments.” | “The system shall store payment ID, amount, date, and payment method.” |
| “The system shall generate a payment report.” | “The report shall use resident and payment data.” |

### Slide 46

- Data Validation Requirements
- Data requirements should also define rules for acceptable data.
- Examples:
- Phone number must follow an accepted format.
- Email address must be valid.
- Payment amount must be greater than zero.
- Apartment number must exist in the system.
- A maintenance request must contain a description.
- Payment date cannot be in an invalid format.
- A resident cannot be assigned to a non-existent apartment.
- These rules help ensure data quality and integrity.

### Slide 47

- Data Security Requirements
- Some data may be sensitive and therefore require restrictions.
- For example:
- Resident:
- Can view their own payment information.
- Manager:
- Can view payment information for all apartments.
- Maintenance employee:
- Can view maintenance requests but does not need access to residents' financial information.
- Therefore, data requirements should consider:
- Who can view data?
- Who can create data?
- Who can modify data?
- Who can delete data?
- What data should be protected?

### Slide 48

- Data Requirements and Data Modeling
- Once data requirements have been identified, the analyst can begin representing the data structurally.
- For example:
- Resident → lives in → Apartment
- Resident → makes → Payment
- Resident → submits → Maintenance Request
- These relationships can later be represented using an:
- Entity-Relationship Diagram (ERD)
- The ERD can then serve as a foundation for database design.

### Slide 49

- What is an Executive Summary?
- An Executive Summary is a brief, high-level overview of a report, proposal, analysis, or project that presents its most important information for decision-makers.
- Its purpose is to allow a reader—particularly a manager, executive, client, or decision-maker—to understand the purpose, key findings, major issues, and recommendations without reading the entire document.
- An executive summary summarizes the most important information—not every piece of information in the report.

### Slide 50

- Why is an Executive Summary Important?
- An executive summary allows them to quickly understand:
- What is the project about?
- Why is it needed?
- What problem does it address?
- What are the major findings?
- What are the expected benefits?
- What are the major risks or constraints?
- What does the analyst recommend?
- What decision or action is required?

### Slide 51

- Typical Contents of Executive Summary
- 1. Background / Context
- Briefly explain the organization and the situation that led to the project.
- 2. Problem or Opportunity
- Identify the main business problem or opportunity.
- 3. Proposed System / Project
- Briefly describe what is being proposed.
- 4. Key Findings
- Summarize the most important results of the analysis.
- 5. Benefits
- Explain the expected organizational or business benefits.
- 6. Costs and Resources
- Provide a high-level overview of expected costs, resources, or investment.
- 7. Risks and Constraints
- Mention significant risks, limitations, or concerns.
- 8. Recommendation
- State the analyst's recommended course of action.
- 9. Decision Required
- Explain what management needs to approve, reject, or decide.

### Slide 52

- Characteristics of a Good Executive Summary
- Concise
- Clear
- Accurate
- Objective
- Self-contained
- Focused on decision-relevant information
- Written for non-technical decision-makers

### Slide 53

- What is a Problem Statement?
- A problem statement is a concise and structured description of the current problem, its causes or context, and its impact on the organization or stakeholders.
- It should describe the current situation, rather than prematurely proposing a solution.
- A good problem statement answers:
- What is happening?
- Why is it a problem?
- Who is affected?
- What is the impact?

### Slide 54

- ACMS Problem Statement Example
- The apartment complex currently relies on manual and fragmented methods to manage resident information, maintenance requests, and payments. This results in duplicated or inconsistent information, delayed processing, difficulty tracking requests and payments, and increased administrative workload. Residents and management therefore lack a centralized and reliable way to access and manage important apartment-related information.

### Slide 55

- Characteristics of a Good Problem Statement
- Clear — easy to understand.
- Specific — focuses on a defined problem.
- Evidence-based — supported by observations, interviews, documents, or data.
- Objective — describes the situation without exaggeration.
- Focused on the current state — explains what is happening now.
- Stakeholder-oriented — identifies who is affected.
- Solution-neutral — does not assume a particular technology or solution.
- Relevant — demonstrates why the problem matters.

### Slide 56

- What is Feasibility Analysis?
- Feasibility analysis is the process of evaluating whether a proposed information system or project is practical, achievable, and worthwhile before significant resources are committed.
- It helps management answer:
- “Should we proceed with this project?”
- A feasibility study examines the project from several perspectives:
- Economic Feasibility — Can we afford it, and is it financially worthwhile?
- Technical Feasibility — Can we build and operate it with available technology and expertise?
- Operational Feasibility — Will it work within the organization's environment and be accepted by users?
- Schedule Feasibility — Can it be completed within the required timeframe?

### Slide 57

- What is Economic Feasibility?
- Economic feasibility evaluates whether the financial benefits of a proposed system justify its costs.
- It answers:
- “Is the project financially worthwhile?”

### Slide 58

- Economic feasibility Costs
- Development Costs
- Software development
- Hardware
- Database infrastructure
- Development tools
- Implementation Costs
- Data migration
- Installation
- Training
- System deployment
- Ongoing Costs
- Maintenance
- Hosting
- Software licenses
- Technical support
- Upgrades

### Slide 59

- Economic feasibility Potential Benefits
- Tangible benefits:
- Reduced labor costs
- Reduced paperwork
- Reduced errors
- Increased revenue
- Lower operating expenses
- Intangible benefits:
- Improved customer satisfaction
- Better decision-making
- Improved organizational image
- Increased employee satisfaction

### Slide 60

- What is Technical Feasibility?
- Technical feasibility evaluates whether the organization has—or can obtain—the technology, infrastructure, expertise, and technical resources necessary to develop, implement, and maintain the system.
- It answers:
- “Can we technically build and operate the system?”

### Slide 61

- Areas to Consider in Technical Feasibility
- Hardware requirements
- Software and development platforms
- Database technology
- Network infrastructure
- Cloud or server infrastructure
- System integration
- Security technology
- Technical expertise
- Availability of developers and IT personnel
- Scalability
- Compatibility with existing systems

### Slide 62

- What is Operational Feasibility?
- Operational feasibility evaluates whether the proposed system will work effectively within the organization's existing operations and whether users are willing and able to adopt it.
- It answers:
- “Will the system actually work in the real organization?”

### Slide 63

- Key Questions in Operational Feasibility
- Will users accept the new system?
- Does it fit existing business processes?
- Will employees require training?
- Will the system improve rather than disrupt operations?
- Are organizational policies compatible with the system?
- Is management supportive?
- Are users prepared for the change?
- Can the organization maintain the new processes?

### Slide 64

- What is Schedule Feasibility?
- Schedule feasibility evaluates whether the project can be completed within the required timeframe.
- It answers:
- “Can we complete the project on time?”

### Slide 65

- Factors to Consider in Schedule Feasibility
- Project scope
- Number of developers
- Complexity of requirements
- Availability of resources
- Development methodology
- Dependencies
- Testing requirements
- Training and deployment
- Potential technical risks
- Required delivery date

### Slide 66

- Comparing the Four Feasibilities
| Feasibility | Main Question | Focus |
| Economic | Is it worth the money? | Costs and benefits |
| Technical | Can we build it? | Technology and expertise |
| Operational | Will it work in practice? | Users and organization |
| Schedule | Can we finish on time? | Time and resources |

### Slide 67

- What are Design Principles?
- Design principles are fundamental guidelines that help systems analysts and designers create information systems that are usable, effective, efficient, reliable, maintainable, and aligned with organizational needs.
- They help answer:
- “How should the system be designed to effectively satisfy its requirements?”
- Good system design should consider not only the technology, but also users, business processes, activities, different design scenarios, and the environment in which the system will be deployed.

### Slide 68

- Key Design Principles
- User-centered design — design around the needs and abilities of users.
- Simplicity — avoid unnecessary complexity.
- Consistency — similar functions should behave and appear consistently.
- Efficiency — minimize unnecessary steps and effort.
- Security — protect data and system functionality.
- Accessibility — accommodate users with different abilities.
- Flexibility — allow the system to adapt to changing requirements.
- Maintainability — make the system easier to modify and support.
- Scalability — allow the system to accommodate future growth.

### Slide 69

- What is Project Scope?
- Project scope defines the boundaries of a project by specifying what the project will include, what it will deliver, and what is explicitly outside the project's responsibility.
- It answers the fundamental questions:
- “What will the project cover?”
- “What will the system provide?”
- “What is outside the project?”
- A clearly defined scope helps ensure that everyone involved has a shared understanding of the project's objectives and boundaries.

### Slide 70

- Why is Project Scope Important?
- A well-defined scope helps to:
- Establish clear project boundaries.
- Prevent unnecessary or uncontrolled work.
- Identify the major features and functions to be developed.
- Clarify stakeholder expectations.
- Estimate resources, costs, and time.
- Support feasibility analysis.
- Provide a basis for project planning.
- Reduce misunderstandings between stakeholders and developers.
- Provide a reference for evaluating whether the project has been completed successfully.

### Slide 71

- Scope Creep
- Scope creep occurs when additional requirements, features, or activities are gradually added to a project without appropriate evaluation of their impact on cost, time, and resources.

### Slide 72

- Scope Creep Example in ACMS
- For example:
- Original project: Apartment Management System
- Initially includes:
- Resident management
- Payment management
- Maintenance requests
- Reporting
- Later stakeholders request:
- Parking management
- Visitor management
- Security camera integration
- Gym booking
- Smart-home control
- Mobile application
- AI chatbot

### Slide 73

- To avoid Scope Creep
- Each feature may be useful, but continuously adding features can make the project larger, more expensive, and more difficult to complete.
- A good idea is not necessarily part of the current project scope.

### Slide 74

- In-Scope vs. Out-of-Scope ACMS
- In scope
- Resident registration
- Apartment records
- Monthly fee calculation
- Payment recording
- Maintenance requests
- Request status tracking
- Management reports
- Out of scope
- Physical building security
- Installation of security cameras
- Electricity infrastructure management
- Smart-home automation
- External accounting system replacement

### Slide 75

- In-Scope vs. Out-of-Scope CANVAS
- In scope
- Student registration
- Course enrollment
- Class schedules
- Assignment submission
- Grade management
- Instructor course management
- Academic reports
- Out of scope
- University payroll
- Human resources management
- Campus security
- Library management
- Physical classroom management

### Slide 76

- Defining a Good Project Scope
- Clear
- Specific
- Realistic
- Measurable
- Achievable
- Aligned with project objectives
- Agreed upon by stakeholders
- Documented
- Controlled throughout the project

### Slide 77

- What is a Context Diagram?
- A Context Diagram is a high-level representation of an information system that shows the system as a single process and illustrates how it interacts with external entities through data flows.
- It provides a “big picture” view of the system without showing its internal processes or database structure.
- It answers:
- “Who or what interacts with the system, and what information flows between them?”

### Slide 78

- Main components of Context diagram
- 1. The System
- The entire proposed system is represented as one single process.
- For example:
- Apartment Complex Management System
- The internal functions—payments, residents, maintenance, reports, etc.—are not shown separately.

### Slide 79

- Main components of Context diagram
- 2. External Entities
- External entities are people, organizations, systems, or devices outside the system boundary that interact with the system.
- Examples:
- Residents
- Property Manager
- Maintenance Employees
- Bank / Payment Gateway
- Government Agency
- External Accounting System
- An external entity can be:
- Person → Organization → Another Information System → External Device

### Slide 80

- Main components of Context diagram
- 3. Data Flows
- Data flows represent information moving between an external entity and the system.
- Examples:
- Resident → System
- Registration information
- Payment information
- Maintenance request
- System → Resident
- Payment confirmation
- Maintenance status
- Notifications
- The arrows should indicate the direction of information flow.

### Slide 81

- What a Context Diagram Does NOT Show
- A context diagram intentionally provides a high-level view.
- It normally does not show:
- Detailed internal processes
- Sub-processes
- Database tables
- ER diagrams
- Internal algorithms
- Detailed user interfaces
- Programming logic
- Internal data stores

### Slide 82

- Context Diagram Example
- https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR_0-LjV9cRSk8o7HsZaSipp4bYUh-k_47IUjL5cRfhzi-_zV3jHZPv5Lwu&s=10

### Slide 83

- Context Diagram Example
- https://webusupload.apowersoft.info/gitmind/wp-content/uploads/2020/08/online-ordering-diagram.jpg

### Slide 84

- Data Flow Diagrams (DFD)
- Definition
- A Data Flow Diagram (DFD) is a graphical representation of how data moves through an information system, showing the processes that transform data, the data stores that hold data, external entities that interact with the system, and the data flows between them.
- Central Question
- “How does data move through the system, and how is it transformed?”
- A DFD focuses on data movement and processing, rather than program logic or database structure.

### Slide 85

- Why Use a DFD?
- DFDs help analysts:
- Understand how information moves through a business process
- Identify what data enters and leaves the system
- Identify processes that transform data
- Identify where data is stored
- Discover missing or unnecessary data flows
- Communicate system behavior with non-technical stakeholders
- Provide a bridge between requirements analysis and system design

### Slide 86

- Four Main Components of a DFD
| Component | Meaning | Apartment Example |
| External Entity | Source or destination of data outside the system/process being modeled | Resident |
| Process | Transforms incoming data into outgoing data | Process Payment |
| Data Flow | Movement of data between components | Payment Details |
| Data Store | Place where data is stored | Payment Records |

### Slide 87

- DFD vs Flowchart
| DFD | Flowchart |
| Focuses on data movement | Focuses on process/control flow |
| Shows where data comes from and goes | Shows sequence of activities/decisions |
| Shows data stores | Usually doesn't emphasize data stores |
| Uses data flows | Uses control/process arrows |
| Useful for system analysis | Useful for describing procedures/algorithms |
| Answers “How does data move?” | Answers “What happens next?” |

### Slide 88

- DFD vs ER Diagram
| DFD | ER Diagram |
| Shows data movement and processing | Shows data structure |
| Shows processes | Shows entities |
| Shows data flows | Shows relationships |
| Shows logical data stores | Shows attributes |
| Focuses on system processes | Focuses on database/data model |

### Slide 89

- DFD Hotel Management System Example
- https://images.wondershare.com/edrawmax/article2023/hotel-management-system/dfd-for-hotel-management-system.png

### Slide 90

- Use Case Description
- Definition
- A Use Case Description is a structured textual explanation of how an actor interacts with an information system to achieve a specific goal.
- While a Use Case Diagram gives us a visual overview of actors and use cases, the Use Case Description explains what actually happens during the interaction.
- Central Question
- “How does the user interact with the system to accomplish a goal?”

### Slide 91

- Why Use Case Descriptions?
- A Use Case Description helps analysts:
- Describe system behavior in detail
- Understand user-system interaction
- Identify normal and alternative scenarios
- Identify exceptions and errors
- Clarify functional requirements
- Provide information for system design and testing
- Serve as a bridge between requirements and system behavior

### Slide 92

- Main Elements of a Use Case Description
| Element | Description |
| Use Case Name | Name of the functionality |
| ID | Unique identifier |
| Primary Actor | Main user initiating the use case |
| Goal | What the actor wants to accomplish |
| Trigger | Event that starts the use case |
| Preconditions | What must be true before it starts |
| Postconditions | What should be true after successful completion |
| Main Success Scenario | Normal sequence of interactions |
| Alternative Flows | Other valid paths |
| Exception Flows | Errors or abnormal situations |
| Business Rules | Rules that constrain the process |
| Special Requirements | Relevant security, performance, usability, etc. |

### Slide 93

- Use Case: Submit Maintenance Request ACMS
- ID: UC-03
- Primary Actor: Resident
- Goal: Submit a maintenance problem for their apartment.
- Trigger: Resident wants to report a maintenance problem.
- Preconditions
- Resident is registered.
- Resident is logged into the system.
- Resident is associated with an apartment.
- Postconditions
- Maintenance request is recorded.
- Unique request ID is generated.
- Request status is set to Submitted.
- Property manager can view the request.

### Slide 94

- Use Case Description vs Use Case Diagram
- Use Case Diagram
- Provides the visual overview.
- It tells us:
- Who interacts with the system and what goals/functions they have.
- Use Case Description
- Provides the detailed scenario.
- It tells us:
- How does that interaction actually happen?

### Slide 95

- https://landing.moqups.com/img/templates/diagrams/uml-use-case-diagram.png
- https://figures.semanticscholar.org/719a1c2e894ea10e38d4ed6124577a829efb307b/4-Table2-1.png

### Slide 96

- Class exercise:
- Use case diagram for the ACMS
- Use case description for the ACMS
- https://t3.ftcdn.net/jpg/16/78/14/46/360_F_1678144609_83UGK8Wg2OdGoSGhGDPG8yAemGR6IPd9.jpg