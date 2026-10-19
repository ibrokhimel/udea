---
title: "Week 4 (Part 2): Scheduling, Operations Control, TQM, Supply Chains, Cases and Q&A"
module: ude4051cm
week: 4
type: week
sources:
  - raw/ude4051cm/04-week-4/-d2-ca-chapter-4.pdf.md
  - raw/ude4051cm/04-week-4/lecture-4.pptx.md
  - raw/ude4051cm/04-week-4/study-notes.pdf.md
  - raw/ude4051cm/04-week-4/-9a5-0-case-study.pdf.md
  - raw/ude4051cm/04-week-4/discussion-questions.pdf.md
  - raw/ude4051cm/04-week-4/e-tutorial-4.pptx.md
  - raw/ude4051cm/04-week-4/self-study-questions.pdf.md
---

# Week 4 (Part 2): Scheduling, Control, TQM, Supply Chains, Cases

Module: [ude4051cm/overview](overview.md) · **Part 1:** [ude4051cm/week-04-operations-management](week-04-operations-management.md) · Next: [ude4051cm/week-05-organizational-structure](week-05-organizational-structure.md)
*(Below, `raw/.../` = `raw/ude4051cm/04-week-4/`; "ch." = `-d2-ca-chapter-4.pdf.md`.)*

## 7. Operations scheduling (Obj. 7-5)
**Operations scheduling** identifies when specific activities will occur. There are four kinds (ch. pp.14–17):
1. **Master operations schedule**: "the game plan". It shows **which products will be produced, and when**, in upcoming periods (weeks or months ahead), then how much of each major resource (materials, staff, equipment) will be needed, so resources can be acquired on time.
   - *Logan Aluminum* (Fig 7.9): weekly tons of each coil type over 60 weeks, 300,000+ tons in total (e.g. coil TC016: 1,500 / 2,500 / 2,100 / 600 tons in successive listed weeks).
   - *Service example: regional food retailer* (Fig 7.10): planned stores per quarter over two years (17, 17, 18, 19, 20, 20, 21, 22), staffing (1,360 rising to 1,827), fresh vegetables (204 to 260 tons), canned goods (73,950 to 90,200 case loads). Used to plan hiring and training, food purchases and financing, and store construction.
2. **Detailed schedules**: **daily work assignments** with **start and stop times** for jobs at each workstation. They allow last-minute adjustments using customer orders and equipment status (Logan staff need coil locations and stages daily).
3. **Staff schedules**: who and how many employees will work, and when, on each shift for the coming days or months. They balance employees' needs with efficiency and cost, following demand peaks and troughs. Software such as **ABS Visual Staff Scheduler PRO** handles multi-shift, part-time and full-time staff, holidays and absences.
4. **Project schedules**: coordinate large-scale projects (building a new business, redesigning a product) using **Gantt** and **PERT** charts.

### Gantt chart
**Gantt chart** (named after **Henry Gantt**): a production schedule that breaks a large project into the **steps** to be performed and specifies the **time required** for each. The project manager (1) lists all activities, (2) estimates the time for each, (3) records progress on the chart, and (4) checks progress against the time scale. If ahead, staff may move to another project; if behind, add workers or delay completion.

**Fig 7.11, classroom renovation** (weekly scale 4/13 → 6/22; current date **11 May**). Activities:
- **A** Get funding approval
- **B** Remove chairs and tables
- **C** Buy new floor tiles
- **D** Move tables and chairs to carpentry shop
- **E** Remove old floor tiles
- **F** Install new tiles
- **G** Rework tables and chairs
- **H** Return tables and chairs
- **I** Reinstall tables and chairs

Some steps can **run in parallel** (D during C and E); others can't (**A must finish before anything starts**). **Step E is behind schedule**: it should have been finished before the current date (ch. pp.16–17; lecture slide 29).

### PERT chart and critical path
**PERT (Program Evaluation and Review Technique) chart**: a schedule that shows the **sequence** of activities (as arrows), their **time requirements**, and the **critical path**, the **most time-consuming set of activities** for completing the project.

Classroom example (Fig 7.12) durations from the lecture notes:

| Activity | Duration |
|---|---|
| A | 1 week |
| B | ½ week |
| C | 3 weeks |
| D | (not stated in the extracted notes) |
| E | ½ week |
| F | 2 weeks |
| G | 6 weeks |
| H | ½ week |
| I | 1 week |

H can't start until G and F are both finished. **Critical path = A → B → D → G → H → I = 9.5 weeks.** Any delay on these activities delays the whole project, so managers watch them and reassign workers or equipment if they slip (ch. p.17). *Arithmetic check: A 1 + B ½ + G 6 + H ½ + I 1 = 9 weeks, which suggests D takes ½ week to give 9.5. D's time is not legible in the extracted figure.*

> **Portfolio tip:** your Gantt chart task (10%) must show milestones, tasks and timelines, resource allocation and risk considerations ([ude4051cm/assessments](assessments.md)). Use the Gantt method above, and identify a critical path for your launch.

## 8. Operations control (Obj. 7-6)
**Operations control**: monitoring production performance by **comparing results with plans and schedules** and taking **corrective action** when needed. **Follow-up**: checking that production decisions are being implemented. There are **two key activities: materials management and quality control.** Both ensure schedules are met and products delivered in the right quantity and quality (ch. pp.17–18).

### Materials management
**Materials management**: the process by which managers plan, organize and control the flow of materials from sources of supply through distribution of finished goods. Materials are typically **50–75%** of total product cost for manufacturers. **Five activities:**
1. **Supplier selection**: finding and choosing suppliers; evaluating them, negotiating terms, maintaining good buyer-seller relations.
2. **Purchasing**: acquiring the materials and services needed to produce products (most large firms have purchasing departments).
3. **Transportation**: moving resources to the producer and finished goods to customers.
4. **Warehousing**: storing incoming materials and finished goods for distribution.
5. **Inventory control**: receiving, storing, handling and counting all raw materials, partly finished goods and finished goods. Enough stock to meet schedules, but avoid expensive excess.

- **Lean production system** (pioneered by **Toyota**): smooth production flows that avoid inefficiencies, **eliminate unnecessary inventories** and **continuously improve** processes.
- **Just-in-time (JIT) production**: a type of lean system that brings materials together **at the precise moment** each production stage needs them, not before. Goods in process drop to almost nothing, cutting inventory cost and storage space and replacing stop-and-go with smooth flow; disruptions become visible and get fixed fast.
- **Inventory in services:** UPS delivers 18m packages a day, tracking 542 aircraft and 104,926 vehicles. In high-contact services the key "inventory" is **information**: about offerings, clients and their interests, activities and schedules. **Collette Vacations** (150+ escorted tours, 50+ countries, 100+ tour managers) must keep this information accurate and accessible (ch. pp.18–19).

### Quality control
**Quality control**: taking action to ensure operations produce goods or services that meet **specific quality standards**. First set standards and measurements. At a **bank**, supervisors observe tellers periodically against a **checklist**, review results with them and confirm or correct performance. Monitoring customer encounters and **training customer-relationship skills** keeps airlines and hotels from losing customers (ch. pp.19–20).

## 9. Quality improvement and TQM (Obj. 7-7)
**Controlling vs building in quality:** inspecting products and monitoring service as it happens isn't enough. Firms must **build quality in from the start**: "**do it right the first time**", rather than relying on inspection to catch mistakes. *St Luke's Hospital, Kansas City* uses employee teams to continuously redesign treatments and procedures to eliminate the sources of problems. All employees take part (ch. p.20).

**Quality-productivity connection:**
- **Productivity**: the amount of output produced compared with the resources used to produce it. Produce more with fewer resources and productivity rises.
- **National labour productivity = GDP for the year ÷ total labour hours worked for the year.** Labour is used because hours are well recorded. 2015: **U.S. $64.12** per hour; Norway $86.61; Ireland $71.31; Belgium $60.17; South Korea $26.83 (lowest of 20).
- Productivity covers **quantity and quality**: if output is poor quality, consumers reject it, GDP suffers and productivity falls. Quality means **fitness for use**, offering the features customers want (ch. pp.20–21).

**Total quality management (TQM)**: all the activities involved in getting **high-quality goods and services into the marketplace**. The study notes call it a **customer-driven culture**, including internally serving "**internal customers**" (other departments). It starts with **leadership** and a desire for **continuous improvement** of processes and products, and considers customers, suppliers and employees. Steps:
1. Evaluate the **costs of poor quality**.
2. Identify the **sources** of poor quality.
3. Assign **responsibility** for corrections.
4. Ensure those responsible act.

- **Costs of poor quality:** **Toyota** recalled 24m+ cars 2009–2013 (sticking pedals, stalling engines), costing billions and damaging its image. **Mortgage banking**: poor lending standards, inflated values and falsified incomes led to foreclosures, a weak economy, unemployment and lost savings.
- **Quality ownership**: the principle that quality belongs to **each person who creates it** while doing a job. The backbone and biggest challenge of TQM is motivating all employees and suppliers, using training, encouragement, teamwork and pay linked to quality. *St Luke's* gives every employee a **balanced scorecard** (fast recovery, ≥94% patient satisfaction, rooms cleaned while the patient is at X-ray, a good ROI and bond rating) and won the **Malcolm Baldrige National Quality Award** (ch. pp.21–22; study notes p.3).
- **"Leaner Operations Restore Balance in the Airline Industry" box:** the 2011 fuel spike and disasters pushed airlines to unbundle (baggage fees) and improve operations (fuel-efficient **Boeing 787**; **chip-embedded luggage tags**). Delta's 2016 mission-control outage ran only about a third of its 6,000 flights. United plans **$4.8bn** of cuts by 2020 (ch. p.21).

### Tools for TQM
- **Competitive product analysis**: analysing a competitor's products to identify desirable improvements (Canon dismantling a Xerox copier).
- Statistical analysis of product data; customer satisfaction surveys.
- The five most common tools:
  1. **Value-added analysis**: evaluating all work activities, material flows and paperwork for the value they add for customers. It reveals waste that can be cut without hurting service.
  2. **Quality improvement teams**: collaborative groups of employees from various work areas who meet to solve shared production problems. Modelled on Japanese **quality circles**; they organize their own work and pick leaders.
  3. **Getting closer to the customer** (named in the chapter; its detail is missing from the scan).
  4. **ISO series**: **ISO 9000** certifies that a factory, lab or office meets the quality-management standards of the **International Organization for Standardization**. 160+ countries use it as a national standard, with nearly 1m certificates issued. It shows documented procedures for testing, training, record-keeping and fixing defects, so the firm makes products "exactly the same today as yesterday and tomorrow" and cross-border partners are assured of quality. **ISO 14000** certifies improved **environmental performance**: an environmental management system plan, identifying hazardous wastes and plans for their treatment and disposal.
  5. **Business process reengineering**: the fundamental rethinking and **radical redesign** of business processes, starting from scratch, for dramatic improvements in cost, quality, service and speed. Example: **CAT** reengineered payments and financing with better equipment, retraining and customer access to databases (ch. pp.22–23; lecture slides 39–41).

## 10. Adding value through supply chains (Obj. 7-8)
- **Supply chain (value chain)**: the flow of information, materials and services that starts with raw-materials suppliers and continues adding value through other stages in the network of firms until the product reaches the end customer.
- **Baked goods chain (Fig 7.13):** farmer (grain) → co-op grain storage → flour miller → baking company (rolls, bread) → distributor → grocery stores → consumers. Packaging chain: forester (wood) → pulp maker → paper factory → bakery packager. **Each stage adds value**, and a failure at any link can be disastrous for the whole chain.
- **Traditional strategy vs supply chain strategy:** traditional strategies manage companies as **individual firms**, each focusing on its own inputs and outputs, which limits performance. The **supply chain strategy** holds that members gain competitive advantage by working as a **coordinated unit**: each looks after its own interests but works closely with suppliers and customers throughout the chain. Better coordination gives fresher baked goods at lower prices.
- **Supply chain management (SCM)**: looking at the **chain as a whole** to improve overall flow through the system of companies. Customers get better value, so every member gains. **Dell** shares long-term plans and real-time sales data with suppliers online. Customer orders automatically update factory schedules, which flow up to parts suppliers and their suppliers, so everyone makes only what's needed. Result: low prices, and shipping turnaround in **hours, not days**.
- **Reengineering supply chains**: smoother, accurate information flow cuts unwanted inventory and transport, avoids delays, shortens supply times, and gives faster deliveries at lower cost.
- **Outsourcing**: paying suppliers and distributors to perform certain business processes or provide materials or services. It **expands supply chains** and moved jobs to China, Mexico and India, but created new SCM jobs. **Maytag** built global operations expertise before opening a Mexican fridge plant and sourcing from Daewoo and Samsung (Korea). Headquarters in Newton, Iowa stays in near-constant contact on redesigns, cross-border rules and scheduling against U.S. demand.
- **"Too Good to Waste" box:** the FAO (2013) found about **one-third** of all food is wasted or lost while 870m people go hungry. **54%** of the waste happens in production, post-harvest handling and storage; "downstream" retail and consumer waste is higher in developed economies. The key is SCM: predictive analytics, donating or diverting surpluses, educating consumers on "best-before" dates. The UN goal is to halve per-capita retail and consumer food waste by 2030 (ch. pp.23–25; lecture slides 6, 42).

## 11. End-of-chapter cases (raw/.../-9a5-0-case-study.pdf.md)
### Case A: Cheesecake Factory (7-23 to 7-27). *Answers drawn from chapter.*
- **7-23 Define and measure restaurant quality?** Quality is "characteristics … that bear on its ability to satisfy stated or implied needs", with two dimensions: **performance** (taste, freshness, presentation) and **consistency** (the same dish every time, every location). Measures: head-cook checks, **order times against target** (the "red flags"), customer satisfaction surveys, health inspection results. Remember **quality of work vs quality of service** (a perfect dish served late still disappoints).
- **7-24 Service, goods, or both?** **Both**: it produces goods (food, factory-made cheesecakes) and service (high-contact dining). For quality control, the service side needs monitoring of customer encounters and staff training; the goods side uses checks and standard recipes. Operations: the kitchen uses a **product (same-steps) layout** and production-line methods, while the dining room is a **high-contact system** needing location, timing and interpersonal skills.
- **7-25 How would process flowcharts help methods improvement?** Document each step (order → prep → cook → check → serve), material movements and work at each stage, then find **waste, delays and bottlenecks** (stations stacking up red flags) and redesign, as with the hotel checkout. Information wanted: step sequence, time per step, waiting points, handoffs, which steps add value.
- **7-26** Research task: find a restaurant chain with poor quality ratings and its causes.
- **7-27 Overcoming a poor health inspection?** Opinion. Use TQM ideas: find the source of the problem, assign responsibility, retrain staff (quality ownership), re-inspect, and publicise corrective action.

### Case B: Telecommuting at Yahoo (7-28 to 7-32)
**Summary:** in early 2013 Yahoo CEO **Marissa Mayer** banned working exclusively from home. Gallup (2016): **43%** of U.S. employees work from home at least partly (39% in 2012).
- **For** telecommuting: a Stanford study found **+13% productivity** for call-centre home workers, more satisfaction, less turnover; home workers work up to 7 hours more a week, with less absenteeism, no commute and fewer co-worker distractions.
- **Against:** some dislike working alone; face-to-face contact produces better ideas; home distractions; abuse; some on-site time improves customer-service problem solving.
- Mayer judged quality and productivity unacceptable. She checked **VPN log-in frequency** and concluded staff weren't checking in enough. A Bank of America call-centre study found close-knit, mingling teams were most productive. Conclusion: it is **situational**, not "one size fits all".
- **7-28 Define quality for Yahoo?** Quality as **fitness for use / satisfying stated or implied needs** of customers (and internal customers, per TQM), i.e. the speed and quality of work output, not just presence. Mayer: "speed and quality are often sacrificed when we work from home."
- **7-29 Is VPN log-in frequency a good measure?** Weak: it measures **activity, not output or quality**. The chapter defines productivity as output compared with resources used, covering quantity and quality. Better measures: output per hour or employee, project milestones met, error and defect rates, customer satisfaction, response times.
- **7-30 / 7-31** Research tasks: choose jobs suited to telecommuting (e.g. low-contact, independent tasks) vs office-based (high-contact, collaborative problem solving). Link to low- and high-contact systems.
- **7-32** Personal view.

## 12. Review / discussion questions (raw/.../discussion-questions.pdf.md; tutorial slide 3). *Answers drawn from chapter.*
- **Meaning of operations and sector growth?** All activities making goods and services for customers. Services are now about 89% of jobs and more than 65% of GDP, while 11% of workers in goods produce about 32% of GDP; China leads global manufacturing (§3).
- **Three utilities, and service vs goods?** Form, time, place. Services: customer interaction; intangible and unstorable; customer present; intangibles count for quality (§4).
- **Different strategies, different capabilities?** Toyota quality, Save-A-Lot low cost, 3M flexibility, FedEx dependability, each with matching operations characteristics (§5).
- **Factors in operations planning?** Capacity, location, layout, quality, methods (§6).
- **Four schedules?** Master, detailed, staff, project (§7).
- **Two control activities?** Materials management and quality control (§8).
- **TQM activities and objectives?** Leadership plus continuous improvement; evaluate the cost of poor quality → identify sources → assign responsibility → ensure action; quality ownership; tools (value-added analysis, teams, ISO, BPR, getting close to the customer). Objective: customer-satisfying goods and services and better service to internal customers (§9).
- **Supply chain vs traditional?** Coordinated unit and whole-chain view vs individual firms (§10).
- **How managers do materials management activities?** Supplier selection (evaluate, negotiate, keep relationships), purchasing (purchasing departments), transportation, warehousing, inventory control (enough but not excess; JIT).
- **Quality control at a bank and at a fast-food restaurant?** Bank: supervisors observe tellers against a checklist, then review and correct. Fast food: set standards (cook times, temperatures, order accuracy), monitor encounters, train customer-relationship skills, and check output before serving (as Cheesecake Factory's head cook does).
- **Controlling quality vs building it in?** Control means inspecting or monitoring output and correcting mistakes after the fact. Building in means designing products and processes so the job is done right the first time, removing the sources of problems (St Luke's teams; TQM).

## 13. Tutorial 4 (raw/.../e-tutorial-4.pptx.md)
**Team exercise "Calculating the cost of conscience":** Ruth, quality director at an appliance maker, finds some redesigned refrigerator **compressors run louder than expected but still cool properly**. Options: (1) wait for complaints and fix each one; (2) **Ruth's plan**: contact *all* buyers, book home visits and replace compressors (30 minutes, food stays cold), which is costly but fits the high-quality image; (3) make customers pay part of the cost, since the units meet the cooling function and will last longer. Follow-ups:
- **7-16** What would you want as a customer, and as an investor?
- **7-17** How might the VP of operations see it differently?
- **7-18** Best option short-term vs long-term? *(Hint from the chapter: the cost of poor quality and Toyota's recall damage; reputation for a high-quality strategy.)*
- **7-19** How could it have been avoided? *(Build quality in at the design stage, quality planning, testing.)*

**Continuing team exercise ("Building a business"), apply to your own venture:** 7-11 service vs goods aspects; 7-12 aligning operations capabilities with strategy, the mission statement and quality controls; 7-13 key operations characteristics; 7-14 where TQM matters; 7-15 supply chain concerns. *This maps directly onto the portfolio.*

## 14. Self-study tasks (raw/.../self-study-questions.pdf.md)
1. Draw a **process flowchart** for enrolling in classes at your school and explain how you'd use it for **methods improvement**.
2. **7-10** Interview the manager of a local service business (restaurant, salon) about the major decisions in planning its service operations (capacity, location, layout, quality, methods; scheduling).

## 15. Likely test and portfolio points
- Definitions: operations, operations management, utility (**form, time, place**), operations process, make-to-order vs make-to-stock, low vs high contact.
- **Four ways services differ from goods**; quality of work vs quality of service.
- **Table 7.1/7.2**: four strategies and capabilities (Toyota, Save-A-Lot, 3M, FedEx).
- **Five planning areas**; **three layouts** with examples; **performance vs consistency**; process flowchart and hotel checkout.
- **Four schedules**; **Gantt vs PERT**; **critical path** (A-B-D-G-H-I = 9.5 weeks).
- **Operations control** = materials management (5 activities, lean, JIT) + quality control.
- Productivity formula (GDP ÷ labour hours); TQM, quality ownership; tools (competitive product analysis, value-added analysis, quality circles, ISO 9000/14000, BPR).
- Supply chain, SCM vs traditional, Dell; outsourcing.
- **Portfolio:** supply-chain context for the poster (LO1); Gantt chart with milestones, resources and risks (LO3).
