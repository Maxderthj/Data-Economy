# Cross-case analysis 2: How do organizations in B2C retail change due to the adoption of AI & data science?

Second, independent analysis of the 20 coded cases · as of 2026-12-28 · draft: the coding and the decisions behind it still need the confirmation of the group

Cases are named by their ID (`01-REWE` is the HOLMES pilot, `03-REWE` the AI ovens, `03-JD.com` the warehouse robots, `04-JD.com` the service chatbot). "x of n" counts cases in this sample only. (C) marks a company figure, (V) a vendor figure.

## 1 Answer in brief

**Answer.** In these 20 cases, AI and data science change how work is done and who or what takes routine decisions. The most frequent form is that a routine decision, check or first contact passes from people to an AI system, while people take the exceptions and the work that is left. In 12 cases the change reaches a whole process or more: nine redesigned processes, one redesigned process with suppliers and two new offerings to other organizations. Redesigned processes appear only where the output of the AI takes effect by default, not where the AI informs or proposes. The precondition named most often is work on data and systems. New roles, rules for AI use, changed targets and effects on jobs are hardly mentioned. This is a gap in the sources, not proof that nothing changed; new AI units and posts are partly reported for the company as a whole, outside the coded application. Nearly all reported effects come from the companies or their vendors. The cases were chosen because they document change: they show forms of change, not how common or how deep it is in retail.

**Main findings**

| No. | Finding | Cases | Strength |
| --- | --- | --- | --- |
| 1 | A redesigned process goes with AI whose output takes effect by default. No case in which the AI only informs or proposes reaches that level. | 9 of 12 against 0 of 7 | moderate |
| 2 | Customer-facing AI does not stand out: AI for front-line staff and planners reaches the process level at least as often. | 7 of 12 against 2 of 5 | moderate |
| 3 | Bought AI does not go with shallower change than AI that is built, co-developed or acquired. New offerings and the redesigned supplier process appear only with owned AI. | process level: 5 of 8 against 4 of 12 | moderate; tentative for the second sentence |
| 4 | Work changes inside existing jobs. The sources hardly report new roles, moves to other jobs or effects on the number of jobs and hours. | tasks shift 13, new roles 2, redeployment 0, workforce effect 2 of 20 | strong, as a statement about what is reported |
| 5 | Work on data and systems is the most frequent precondition, and it is reported more often where the change is deep. Governance rules and changed targets appear once each. | 14 of 20; 10 of 12 against 2 of 5 | tentative |
| 6 | A dedicated AI unit is reported only where the company owns the AI, never with vendor products or co-development. | 5 of 10 against 0 of 10 | tentative |
| 7 | Two opposite movements run side by side: routine decisions move into a centrally kept model, and access to data and knowledge opens to more people. | 6 and 3 cases | tentative |
| 8 | Sources report benefits far more readily than problems. All cases without a named challenge are cases without an independent source. | benefit 18, no challenge 8 of 20 | moderate |

## 2 Basis and approach

**Material.** Twenty AI applications of retailers, five in each of four areas of customer and operations management (Oosthuizen et al., 2021). Each case is coded on nine dimensions and a case profile, based on passages in 1 to 5 sources. Two blind codings by the same AI model agreed in 168 of 180 values; a person decided the disputed ones. This shows that the rules work in a stable way, not that every value is right.

**Terms.** The *level of change* (C1) says how far a change reaches: single steps in an unchanged process (task level), functions or systems coupled in one flow (internal integration), a new sequence or decision logic (process level), new processes with suppliers (network redesign), or a new service or revenue stream (offering). The *human role* (U2) says how far the AI acts in its task. "Output takes effect by default" joins its two highest values: the AI acts and people can supervise or override, or the AI acts without review.

**Approach.** All counts come from `count.py` or are sums of its cells. Sections 4 to 6 follow the analysis plan of the group, section 7 reads the cases as wholes. Patterns were tested without the pilot 01-REWE, without low-confidence values, and without cases in which one passage carries both sides of a relation (flag "same passage as …", or the same quote for both values).

**Evidence.** Eight cases have at least one independent source, that is, one that neither the company nor its vendor or partner wrote and that does not only repeat them. Six cases rest on a single source. The level of change is a low-confidence value in 01-Otto, 02-ShopRite, 03-Zalando and 04-Michaels, the human role in 01-Rossmann, 02-GUESS, 02-Kotsovolos and 03-Coupang.

**Labels.** *Strong*: most cases that could show the pattern do, no counterexample is unexplained, and low-confidence values do not carry it. *Moderate*: it survives most tests but has a known weakness. *Tentative*: a suggestion that needs more cases.

## 3 The 20 cases at a glance

| Case | What the AI does | What changed in the organization | Who says so |
| --- | --- | --- | --- |
| 01-Kroger | The data unit 84.51° analyzes loyalty data and supplies insights and target audiences | Data, insights and advertising are sold to brands as a business of its own; clients can work in self-service; nothing on Kroger's own staff | Trade press (2), company (2), vendor (1) |
| 01-Otto | Internal chat assistant writes texts, creates images and answers questions | Open to all employees; "a new way of working" without named tasks; guidelines and prompt training | Company manager as co-author of an academic interview |
| 01-REWE (pilot) | HOLMES detects from till receipts which items are missing on the shelf | Store staff work with a list and report whether the AI was right | Company magazine (2) |
| 01-Rossmann | Answers support requests of store staff, prepares and routes cases | An app replaced phone support; service agents get prepared cases; three knowledge managers keep the content | Trade press interview; company; trade press repeating the company |
| 01-Tchibo | Platform of AI assistants, among them one that answers data questions in plain language | Departments analyze data themselves and maintain the documentation the AI needs; AI champions | Development partner; trade press (2, before the launch) |
| 02-ALDI-SÜD | Computes order quantities, store allocation, reallocation and markdowns for special buys | Decisions centralized and the product life cycle standardized; stores decide on small leftovers within a budget; new loss targets | Company staff in an academic journal; company |
| 02-GUESS | Forecasts demand and sets store allocation and replenishment | From fixed store clusters and manual adjustment to calculation per item, store and day | Vendor (3, one an interview with the company); analyst abstract (independent) |
| 02-Kotsovolos | Forecasts demand, sets inventory targets and daily replenishment | Planners handle exceptions instead of spreadsheets; store reports to headquarters on stock issues fell by 95% (V, undated page) | Vendor (1) |
| 02-Shoeby | Predicts sales per item and store; stock limits in the ERP system (the central business software) adjust automatically | From stock limits fixed for the season to limits that follow demand; merchandisers can override and set rules | Vendor (2) |
| 02-ShopRite | Robot scans shelves and detects missing, misplaced and mispriced items | The robot replaces manual shelf audits; staff work with ranked task lists | Vendor (2); trade press (3, two independent by author) |
| 03-Coupang | Predicts how many truck slots a supplier needs | The estimate moved from the suppliers to Coupang's model | Company engineering blog (1) |
| 03-JD.com | Algorithms steer robots that bring shelves to packers | Picking sequence reversed; workers stay at stations and pack | University magazine, whose researchers co-developed the algorithms; news media on the context |
| 03-REWE | Store ovens recognize the tray and start the right program | Program choice and loading check moved from staff to the oven, along one standard; data are held centrally | Trade press, based on the project lead |
| 03-Sams-Club | Cameras match the cart with the payment at the exit | About half of the shoppers leave without a manual check (C, 2024); door staff are said to help shoppers instead | Trade press (2), both repeating the company |
| 03-Zalando | Robots pick single items and place them into the sorter | "Simple processes" are delegated to robots; what staff do now is not said | Company; trade press (2) repeating it |
| 04-Best-Buy | Voice and chat assistants solve customers' technical problems | Routine contacts go to the assistant, complex ones to staff | Vendor (1) |
| 04-JD.com | Chatbot answers customers and reacts to their emotion | The service tool became a product for other organizations; the AI team grew from 10 to 300 people (C, 2021); nothing on JD's own service staff | Company (1) |
| 04-Michaels | Writes marketing messages for email, SMS and Facebook | AI has entered copywriting; effects on marketing staff are not reported | Vendor; consultancy repeating it |
| 04-Ocado | Sorts customer emails by topic, tone and priority | Sorting moved from staff to the AI; staff still answer the emails | Company (2), trade press, news media |
| 04-bonprix | Suggests a clothing size on the product page | No change for staff reported | Company; trade press (2) repeating it |

## 4 The grid: four areas and nine dimensions

Number of cases per value. In U4, C2 and C4 a case can count for several values. Values with zero cases in all areas are named below the table.

| Dimension | 1 Knowledge and insight (n=5) | 2 Inventory (n=5) | 3 Operations (n=5) | 4 Customer engagement (n=5) | All (n=20) |
| --- | --- | --- | --- | --- | --- |
| T1 AI function | Analyze 2, Generate 2, Recognize 1 | Recommend 3, Predict 1, Recognize 1 | Act physically 3, Predict 1, Recognize 1 | Generate 3, Predict 1, Recognize 1 | Generate 5, Recognize 4, Predict 3, Recommend 3, Act physically 3, Analyze 2 |
| T2 Sourcing | In-house 2, Acquired 1, Co-development 1, Vendor 1 | Vendor 4, In-house 1 | In-house 2, Vendor 2, Co-development 1 | In-house 4, Vendor 1 | In-house 9, Vendor 8, Co-development 2, Acquired 1 |
| U1 Primary user | Front-line 2, Planners 2, Suppliers 1 | Planners 3, Front-line 2 | Front-line 2, Customers 1, Suppliers 1, No direct user 1 | Customers 4, Front-line 1 | Front-line 7, Customers 5, Planners 5, Suppliers 2, No direct user 1 |
| U2 Human role | Informs 2, Proposes 2, Acts without review 1 | Acts with supervision 3, Proposes 1, Acts without review 1 | Acts without review 3, Proposes 1, Acts with supervision 1 | Acts without review 3, Proposes 1, not reported 1 | Acts without review 8, Proposes 5, Acts with supervision 4, Informs 2, not reported 1 |
| U3 Maturity | Live 3, Partial 1, Pilot 1 | Live 3, Partial 2 | Partial 3, Live 2 | Live 4, Partial 1 | Live 12, Partial 7, Pilot 1 |
| U4 Value logic | Complementarity 4, Automation 2, Personalization 1, Innovation 1, Selling data 1 | Automation 5, Complementarity 3 | Automation 5, Complementarity 1 | Automation 3, Personalization 3, Complementarity 3, Innovation 1 | Automation 15, Complementarity 11, Personalization 4, Innovation 2, Selling data 1 |
| C1 Level of change | Task 2, Integration 1, Process 1, Offering 1 | Process 4, Integration 1 | Process 3, Task 1, Network 1 | Task 2, Process 1, Offering 1, not reported 1 | Process 9, Task 5, Integration 2, Offering 2, Network 1, not reported 1 |
| C2 Roles (profile) | Tasks shift 3, New roles 2, none reported 2 | Tasks shift 5 | Tasks shift 3, none reported 2 | Tasks shift 2, none reported 3 | Tasks shift 13, New roles 2, none reported 7 |
| C4 Enablers | Data 4, Joint team 4, AI unit 2, Training 2, Governance 1 | Data 5, Joint team 2, Training 1, Changed targets 1 | Data 3, Joint team 3, none reported 1 | AI unit 3, Data 2, Joint team 2, none reported 1 | Data 14, Joint team 11, AI unit 5, Training 3, Governance 1, Changed targets 1, none reported 2 |

*Joint team* = cross-functional or partner team, *Data* = data and system foundation. Never coded: scaled back or stopped (U3), no direct work change (C1), redeployment and reskilling (C2).

**What stands out.** Area 2 is the most uniform. All five cases have automation as value logic, a data and system foundation and shifting tasks, and four of five reach the process level. Area 1 is the most varied in its level of change, and the only area with new roles. Area 4 says least about work: three of five cases report no role change. Generative AI occurs in areas 1 and 4 only (three and two cases).

**What the selection explains.** The areas are defined by purpose, so they nearly fix who uses the AI and what it produces: robots in operations, order quantities in inventory, customers in customer engagement. These differences are not findings, nor is the lack of stopped projects. Only the enablers and the level of change can differ in an informative way, and with five cases per area one case moves the picture.

## 5 The four areas

**Area 1, knowledge and insight management.** AI gives people information they had to search, ask for or calculate before. Four of five cases aim at people and AI complementing each other. The change is small where a tool is added to existing work (01-Otto, 01-REWE) and larger where it replaces a channel. In 01-Rossmann, store staff used to report problems by phone. Now they use an app that scans images, recognizes products and forwards prepared cases to service agents (Bremmer 2026, p. 2). At first only about 54% of the results were right. The company then had service descriptions rewritten, let AI turn about 3,000 old tickets into knowledge articles, and had support staff check them; the rate rose to about 95% (C, 2026; pp. 4–5). Three knowledge managers now work only on this content (p. 3). Work falls away at one point and appears at another. What happened to jobs in support stays open.

**Area 2, inventory management.** Quantities, prices or shelf checks no longer depend on rules of thumb, spreadsheets or walks through the store. 02-ALDI-SÜD is the most detailed case. Before 2021, distribution centers and stores managed special buys by best-practice rules, without an integrated database (Tschan et al. 2025, p. 3). Models built in-house now set order quantities, allocation and regular markdowns centrally. At the same time stores received a budget of their own for marking down small leftover stock (p. 3), so central control and local responsibility grew together. The objective changed too: personnel cost became part of the profit calculation behind stock decisions, and loss targets were defined to improve cooperation between buying and store operations (p. 3). The company reports 29.1% lower markdown and disposal losses per year (p. 9) and over 6.4% fewer working hours per store than in 2020, an exceptional pandemic year (p. 8; both C, 2025).

**Area 3, operations optimization.** Machines or models take over a physical step, a check or an estimate. In 03-REWE staff used to choose the baking program. A camera test in 2016 showed an error rate of 65% (C), although the managers had assumed that training was enough (Klopsch 2024, p. 2). Now the oven recognizes the tray, starts the program and refuses to bake a wrong combination (pp. 3, 6). Staff need no prior knowledge (p. 6) but can still operate the oven by hand (p. 5). The standard for good baking has moved from the person at the oven to one definition for all connected stores. The project lead reports that the error rate fell by 20% in the first month (C, 2024; p. 3; unclear whether relative or in percentage points).

**Area 4, customer engagement.** Change is visible for customers and hardly visible inside the company. 04-bonprix and 04-Michaels report no change for staff, and 04-JD.com describes a product for others, not its own service work. 04-Ocado is the best documented case. Staff used to read each email, judge its urgency and pass it on (Donnelly 2016, p. 2). A model built in-house now tags topic, tone and priority, and staff answer the emails (Voica 2016, pp. 5–6). The yardstick was existing practice: does the model behave "in the same way a human would" (Donnelly 2016, p. 3)? The work moved, but the process kept its logic, and the case is coded at task level. Three departments built the application together (Voica 2016, p. 6). No source gives a measured effect.

## 6 The relations

### 6.1 Division of labor: does it matter how far the AI acts on its own? (U2 → C1)

| Human role | Task | Integration | Process | Network | Offering | not reported |
| --- | --- | --- | --- | --- | --- | --- |
| AI informs (2) | 01-REWE | – | – | – | 01-Kroger | – |
| AI proposes, human decides (5) | 01-Otto | 01-Tchibo, 02-ShopRite | – | 03-Coupang | – | 04-bonprix |
| AI acts, human supervises (4) | – | – | 02-ALDI-SÜD, 02-Kotsovolos, 02-Shoeby, 03-REWE | – | – | – |
| AI acts without review (8) | 03-Zalando, 04-Ocado | – | 01-Rossmann, 02-GUESS, 03-JD.com, 03-Sams-Club, 04-Best-Buy | – | 04-JD.com | – |
| not reported (1) | 04-Michaels | – | – | – | – | – |

**Yes, for the redesign of processes.** All nine process-level cases are cases in which the output of the AI takes effect by default (9 of 12). None of the seven cases in which the AI informs or proposes is at that level. It is the clearest relation in the data, but not a scale on which more autonomy means more depth: 03-Coupang and 01-Kroger reach higher levels although the AI only proposes or informs. In both, the users sit in other organizations.

**Counterexamples** are 03-Zalando, 04-Ocado and 04-JD.com: the AI acts, but no redesigned process is reported. In 04-Ocado the AI repeats an existing step. In 03-Zalando the sources do not describe the work before the robots. In 04-JD.com they are silent on the company's own service. Acting AI is therefore not sufficient.

**Trivial reason.** The two dimensions are close by definition: a redesigned decision logic nearly implies that the AI takes over a decision. This applies to 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby and 03-REWE, less to 01-Rossmann, 03-JD.com, 03-Sams-Club and 04-Best-Buy, where the sequence or the customer contact changed.

**Tests.** The pattern holds in every test in section 9. It weakens to 7 of 11 against 2 of 8 if three uncertain values take their second reading. **Strength: moderate.**

### 6.2 Who is affected: customers or employees? (U1 → C1)

| Primary user | Task | Integration | Process | Network | Offering | not reported |
| --- | --- | --- | --- | --- | --- | --- |
| Customers (5) | 04-Michaels | – | 03-Sams-Club, 04-Best-Buy | – | 04-JD.com | 04-bonprix |
| Front-line staff (7) | 01-REWE, 04-Ocado | 02-ShopRite | 01-Rossmann, 02-ALDI-SÜD, 03-JD.com, 03-REWE | – | – | – |
| Specialists and planners (5) | 01-Otto | 01-Tchibo | 02-GUESS, 02-Kotsovolos, 02-Shoeby | – | – | – |
| Suppliers and partners (2) | – | – | – | 03-Coupang | 01-Kroger | – |
| No direct user (1) | 03-Zalando | – | – | – | – | – |

**The expected split does not appear.** AI for front-line staff and planners reaches the process level in 7 of 12 cases, AI for customers in 2 of 5. Employee-facing AI is thus not limited to single tasks. The result stays the same without 01-REWE and 01-Otto, whose user value is forced (7 of 10), and without low-confidence values (7 of 10 against 2 of 4). **Strength: moderate** for the statement that the split is absent.

The two cases with users in other organizations both lie above the process level. For 03-Coupang this follows from the rules, which assign supplier portals to network redesign; one other case is no pattern.

### 6.3 Technology: does generative AI change organizations differently? (T1, GenAI → C1, C4)

| Generative AI | Task | Integration | Process | Network | Offering | not reported |
| --- | --- | --- | --- | --- | --- | --- |
| yes (5) | 01-Otto, 04-Michaels | 01-Tchibo | 01-Rossmann, 04-Best-Buy | – | – | – |
| no (12) | 01-REWE, 03-Zalando, 04-Ocado | 02-ShopRite | 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 03-JD.com, 03-REWE, 03-Sams-Club | 03-Coupang | – | – |
| not reported (3) | – | – | – | – | 01-Kroger, 04-JD.com | 04-bonprix |

**No clear difference.** Two of five generative cases reach the process level, against seven of twelve without generative AI, and four of those seven are inventory cases. The AI function shows one uniform row: all three cases that recommend and optimize are at the process level, but all three are from area 2 as well.

For the enablers there is one weak hint. Training is reported in two of five generative cases (01-Otto, 01-Tchibo) and in one of the 15 others (02-ShopRite); governance rules appear only in 01-Otto. Both generative cases offer a general tool to staff of many departments, so the breadth of the tool explains the training as well as the technology does. **Strength: tentative.**

### 6.4 Make or buy (T2 → C4, C1)

| Sourcing | Dedicated AI unit reported | No AI unit reported |
| --- | --- | --- |
| In-house (9) | 01-REWE, 04-JD.com, 04-Ocado, 04-bonprix | 01-Otto, 02-ALDI-SÜD, 03-Coupang, 03-Sams-Club, 04-Best-Buy |
| Acquired (1) | 01-Kroger | – |
| Co-development (2) | – | 01-Tchibo, 03-JD.com |
| Vendor product (8) | – | 01-Rossmann, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 02-ShopRite, 03-REWE, 03-Zalando, 04-Michaels |

**In part.** An AI unit is reported in 5 of 10 cases with owned AI (in-house or acquired) and in none of the 10 others. Two things weaken the pattern. In 01-REWE and 04-bonprix the same passage names the builder and the unit; without the cases with shared passages the count is 3 of 8 against 0 of 7. And vendor texts rarely describe the retailer's own organization: 01-Rossmann has a company-wide AI team (Rossmann 2024, p. 1), which is not coded because it is not tied to the case. **Strength: tentative.**

**The other enablers do not differ by sourcing.** Data and system foundation is reported in 6 of 8 vendor cases and 5 of 9 in-house cases, a joint team in 4 of 8 and 4 of 9.

**Buying does not go with shallower change.** Vendor products reach the process level in 5 of 8 cases, all others in 4 of 12; from the process level upward, the figures are 5 of 8 and 7 of 12. Without area 2, where half of the vendor cases sit, they are 2 of 4 and 3 of 11 at the process level. The three cases above that level (01-Kroger, 03-Coupang, 04-JD.com) all use owned AI. For the two offerings the reason is trivial: a company can sell only what it owns. **Strength: moderate** for "not shallower", **tentative** for the upper levels.

### 6.5 Maturity and depth (U3 → C1)

**No pattern.** At least process level is reached in 8 of 12 cases live at scale and in 4 of 7 partial rollouts; the task level occurs in both groups. The three cases above the process level are all live at scale, but pilots are nearly absent when cases are chosen for documented change, and U3 measures the spread of a system, not the time that passed.

### 6.6 Goal and change (U4 → C1)

| Value logic | Task | Integration | Process | Network | Offering | not reported |
| --- | --- | --- | --- | --- | --- | --- |
| Automation named (15) | 2 | 2 | 9 | 1 | 1 | – |
| Automation not named (5) | 01-Otto, 01-REWE, 04-Michaels | – | – | – | 01-Kroger | 04-bonprix |

**Innovation and offering.** Both cases with an innovation goal are the two cases with a new offering (01-Kroger, 04-JD.com). In both, one passage carries goal and change, so nothing remains to test. This is a result of the rules, not a finding.

**Automation and process.** All nine process-level cases name automation or were given it by rule; none of the five other cases is at that level. Without the values flagged "U4 inferred", the count is 5 of 8 against 0 of 4. Without the seven cases with a shared passage, it is 6 of 9 against 0 of 4. This is the relation of 6.1 seen from the side of the goal, because an inferred automation goal is read from what the AI does. It is **not counted as a separate finding**.

### 6.7 Enabler or effect? (C4 → C1)

| Level of change | Data and system foundation reported | not reported |
| --- | --- | --- |
| Process, network or offering (12) | 10 | 03-Sams-Club, 04-JD.com |
| Internal integration (2) | 01-Tchibo, 02-ShopRite | – |
| Task level (5) | 01-Otto, 04-Ocado | 01-REWE, 03-Zalando, 04-Michaels |
| not reported (1) | – | 04-bonprix |

**Data work goes with deeper change, but the contrast is thin.** The count is 10 of 12 against 2 of 5. If the five weakest values, mostly a mere connection to an existing system, do not count (01-Otto, 02-Shoeby, 02-ShopRite, 03-JD.com, 04-Ocado), it is 8 of 12 against 0 of 5. Without low-confidence values only two task-level cases remain, so the comparison breaks down. Thin sources also tend to report neither data work nor depth (03-Zalando, 04-Michaels). **Strength: tentative.**

**What came first?** The sources rarely give dates, but their wording separates two kinds of work.

- *Described as a precondition:* a better data basis for a usable hit rate (01-Rossmann, Bremmer 2026, p. 5), data collected and tagged in the years before (01-Tchibo, Giuri 2025, p. 3), a new database for the project (02-ALDI-SÜD, p. 3), data made ready (02-GUESS, Nextail 2025a, p. 1), records linked (04-Best-Buy, p. 2), a working network connection (03-REWE, p. 5).
- *Described as a consequence or lasting duty:* staff who only maintain content (01-Rossmann), departments that keep documentation current (01-Tchibo), and the lesson that such a tool "forces you to professionalize" the data (02-GUESS, Nextail 2025a, p. 1).

The other enablers show no relation to the level of change. Changed performance criteria appear only in 02-ALDI-SÜD, governance rules only in 01-Otto; whether the other companies did without them cannot be told.

### 6.8 Does change reach customers? (C1 → customer role)

**No pattern that the coding does not produce itself.** Customers take over tasks in 2 of 20 cases (04-Best-Buy, 04-JD.com), both service bots, which the rules name as the example for this value; 15 cases have no customer part or an unchanged one. One case points the other way: in 03-Sams-Club a step falls away for about half of the shoppers (C, 2024), which no value captures.

### 6.9 Before and after (trigger → C1, C4)

**The change mostly answers the earlier problem.** In 11 cases the sources describe how the work was done before (01-Rossmann, 01-Tchibo, all five in area 2, 03-Coupang, 03-REWE, 03-Sams-Club, 04-Ocado). In all 11, the reported change concerns this earlier way of working: spreadsheets, phone calls, manual checks, fixed limits, suppliers' estimates. Case studies are usually told this way. The type of trigger adds nothing beyond the areas: technology limitations go with process-level change in 5 of 7 cases and manual effort with data work in 6 of 6, but four cases in each group are inventory cases.

**A warning for all relations.** In the other nine cases the earlier work is hardly or not described. Four of the five task-level values come from these nine; among the 11 only 04-Ocado is at task level. A low level of change can therefore mean a small change or a thin source. The relation in 6.1 also holds among the 11 well-described cases (7 of 8 against 0 of 3). **Strength: moderate**; the split of the cases rests on reading.

### 6.10 Expected and achieved (intended outcome ↔ reported impact)

| Outcome | Named as goal | of these also reported | Reported without being a goal |
| --- | --- | --- | --- |
| Customer engagement and experience | 14 | 9 | 1 (02-ALDI-SÜD) |
| Cost and efficiency | 10 | 8 | 1 (04-Best-Buy) |
| Employee productivity | 7 | 5 | 6 (02-ALDI-SÜD, 02-Kotsovolos, 02-Shoeby, 03-REWE, 03-Sams-Club, 04-Best-Buy) |
| Availability and forecast quality | 5 | 4 | 2 (02-ALDI-SÜD, 02-Shoeby) |
| Revenue and sales | 4 | 1 (02-Shoeby) | 2 (02-GUESS, 03-REWE) |
| Waste and sustainability | 4 | 3 | 0 |

**Goals are reported as met or not mentioned again.** No source says that a goal was missed. 01-Otto comes closest: the manager says it is too early to show productivity gains or cost reductions (Müller-Wünsch et al. 2025, p. 6). Three gaps are passed over in silence: revenue or growth is coded as a goal in 01-Kroger, 01-Tchibo and 04-Michaels, and no revenue effect is reported. The most frequent unplanned benefit is employee productivity, often one sentence on saved or "freed" time without a figure. The pattern describes how companies and vendors write. **Strength: strong** as a statement about reporting; it says nothing about success.

### 6.11 Benefits and downsides (reported impact ↔ main challenge)

| | A challenge is named | none reported |
| --- | --- | --- |
| At least one independent source (8) | 01-Kroger, 01-Rossmann, 01-Tchibo, 02-GUESS, 02-ShopRite, 03-JD.com, 03-REWE, 04-Ocado | – |
| No independent source (12) | 02-ALDI-SÜD, 03-Coupang, 03-Zalando, 04-JD.com | 01-Otto, 01-REWE, 02-Kotsovolos, 02-Shoeby, 03-Sams-Club, 04-Best-Buy, 04-Michaels, 04-bonprix |

**Successes dominate.** A benefit is reported in 18 of 20 cases, a challenge in 12. All eight cases without a challenge have no independent source. It is not simply that journalists ask harder questions: in 02-GUESS, 02-ShopRite and 03-JD.com the challenge comes from a text by the vendor or by co-developers. The split holds without 01-REWE (8 of 8 against 4 of 11). **Strength: moderate.**

**The challenges are mostly technical.** Accuracy or data quality is named in 9 of the 12 cases. Only 02-GUESS names resistance of employees: regions that were not involved early saw the tool as "imposed on them from the outside" (Nextail 2025a, p. 1). Strain, monitoring of staff, bias and vendor dependence are never coded as a challenge, although 02-ShopRite, 03-REWE and 04-Best-Buy describe systems that record what happens in stores or in service calls.

### 6.12 Trust in results (evidence → outcomes)

**Reported outcomes carry little weight.** In 18 cases an effect is reported. In one of them (02-GUESS) an independent source confirms an effect, in a public abstract without figures. In 01-Rossmann a trade journalist states the time saving without naming a source. All other effects go back to the company, its vendor or co-developers, even when the trade press prints them. The most careful design is the field test of one component in 02-ALDI-SÜD (109 stores and a control region, p. 9), published by the company's own staff. Some figures contradict each other within a case: for the pilot in 03-Zalando, a trade text gives an average of 10,000 picks per day (2025), the company 100,000 (C, 2026). The outcomes therefore show what companies claim and are not compared.

### 6.13 Areas compared

**The areas differ, mostly because of how they are defined.** Process-level change is most frequent in inventory (4 of 5) and operations (3 of 5) and occurs once each in the other two areas. The finding of 6.1 is not only an area effect: it holds without area 2 (5 of 8 against 0 of 6) and without area 1 (8 of 11 against 0 of 3). **Strength: tentative.**

### 6.14 Case by case: roles, jobs and direction of work

Role change (C2), workforce effect and direction of work belong to the case profile, because too many cases report nothing. They are described here and not counted against other dimensions.

**Counts.** Tasks shift within existing roles in 13 of 20 cases, new roles in 2 of them; 7 cases report no role change. The workforce effect is not reported in 18 cases, the direction of work in 14. All six reported directions are "toward judgment, empathy and advice".

| Case | Work that falls away | Work that stays or is added | Direction reported | Said by |
| --- | --- | --- | --- | --- |
| 01-REWE | – | Work with the list, digital feedback to the AI | no | company |
| 01-Rossmann | Taking problem reports by phone | Prepared cases, review of AI-written articles; **new:** knowledge managers | no | IT and HR director |
| 01-Tchibo | Database queries (who wrote them is not said) | Own analyses, documentation, configuration; **new:** AI champions | no | partner, trade press |
| 02-ALDI-SÜD | Stacking, counting, price maintenance | Store presentation, own markdowns on leftovers | yes | company authors |
| 02-GUESS | Manual stock adjustments | "the fashion business", no concrete task | no | company, in vendor text |
| 02-Kotsovolos | Calculation by hand, reacting to store calls | Root cause analysis, work with commercial teams | yes | vendor |
| 02-Shoeby | Adjusting best and worst sellers by hand | Can override, set rules, choose the control mode | no | vendor |
| 02-ShopRite | Walking the aisles to check stock and prices | Work with ranked lists, customer service | yes | retailer, vendor |
| 03-JD.com | Walking to the shelves | Packing at fixed stations | no | co-developers |
| 03-REWE | Choosing the baking program | Loading, correcting rejected trays, following the oven's signal | no | project lead |
| 03-Sams-Club | Checking carts at the door | Helping shoppers | yes | company |
| 04-Best-Buy | Routine service contacts | Complex issues | yes | vendor |
| 04-Ocado | Sorting emails | Solving customers' problems | yes | company |

**Reading.** In 11 of the 13 cases a routine task of the staff falls away; 01-REWE reports only an added task, and 01-Tchibo leaves open whose task was dropped. Where the sources name a direction, it is always the attractive one, and managers or vendors tell it. In these cases automation is coded as a goal, and except in 02-ShopRite the output takes effect by default. Two cases could be read the other way: in 03-REWE staff need less knowledge and the oven can refuse their work, in 03-JD.com packers stay at fixed stations. The sources do not call this narrower work, so it is not coded.

**Cases without a reported role change.** Here the company's own staff are mostly not the users: customers are in 04-JD.com, 04-Michaels and 04-bonprix, suppliers in 01-Kroger and 03-Coupang, nobody in 03-Zalando; 01-Otto is the exception. The texts follow the user. 03-Sams-Club and 04-Best-Buy show that AI for customers can shift staff tasks too.

**Jobs.** Only 02-ALDI-SÜD reports a decrease: over 6.4% fewer working hours per store than in 2020 (C, 2025). The vendor of 04-Best-Buy says that automation "doesn't replace staff" (p. 5). For 02-ShopRite the vendor reports 25 to 40 hours saved per store and week (V, 2025) without saying whether paid hours fell. For 03-JD.com a journalist writes of vanishing warehouse jobs and the company announces moves to other jobs (LeVine 2018); neither is reported as having happened in this application.

**New roles** appear in two cases in which an assistant answers from company knowledge that somebody must keep in order (01-Rossmann, 01-Tchibo). Whether the AI champions in 01-Tchibo hold a job or an extra duty is not clear.

## 7 Patterns beyond the plan

This part comes from reading the 20 cases as wholes. The groups were formed after the reading and rest on the same texts as the codes, so they do not confirm section 6 independently. All patterns here are **tentative**.

### 7.1 Four forms of change

| Form | What happens | Cases | Uncertain members |
| --- | --- | --- | --- |
| A Rule moved | A routine decision made by people on the spot or in planning is computed by a centrally kept model; people handle exceptions | 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 03-Coupang, 03-REWE | 03-Coupang: unclear whether suppliers can deviate |
| B Step taken over | A check, a walk, sorting or the first contact passes to the AI; people do the rest | 01-Rossmann, 02-ShopRite, 03-JD.com, 03-Sams-Club, 03-Zalando, 04-Best-Buy, 04-Ocado | 03-Zalando: work before and after not described |
| C Tool added | Staff get information, texts or analyses beside their existing work | 01-Otto, 01-REWE, 01-Tchibo | 01-Tchibo: also couples systems |
| D Output for outsiders | The result goes to customers or other firms; the inside of the company is hardly described | 01-Kroger, 04-JD.com, 04-Michaels, 04-bonprix | 04-bonprix: no change reported at all |

**Forms A and C point in opposite directions.** In form A, decisions become more uniform and leave the store, the region or the supplier. In 03-REWE a manager says that before "the employee on site" in effect determined the quality (p. 3, translated). In 03-Coupang the retailer, no longer the supplier, estimates how much dock capacity the supplier needs. In 01-Otto and 01-Tchibo, and for outside clients in 01-Kroger, more people get direct access to a general AI tool or to analysis that needed specialists before. C1 does not show this difference, because it measures depth and not direction. 02-ALDI-SÜD combines both: central markdowns, and local decisions on leftovers.

**Against the pattern.** Four of six cases in form A come from inventory management, where decisions are about quantities anyway. In 02-GUESS, 02-Kotsovolos and 02-Shoeby the decision moves from planners to a system, not clearly from one unit to another. 04-Ocado and 03-Sams-Club are borderline, because a human judgment moves into a model there too, but the rule itself stays.

### 7.2 Similar cases that changed differently, different cases that changed alike

| Pair | What they share | How they differ |
| --- | --- | --- |
| 01-REWE and 02-ShopRite | Find missing items for store staff | HOLMES adds a list; the robot replaces the audit walk and feeds the store app |
| 01-Otto and 01-Rossmann | Generative assistant for employees | ogGPT is offered beside existing work; Rossmann's app replaced the phone channel |
| 04-Ocado and 04-Best-Buy | AI at the entrance of customer service | Ocado's AI sorts and people answer; Best Buy's AI answers routine contacts itself |
| 03-Zalando and 03-JD.com | Robots in the warehouse | Robots enter single steps; the picking sequence is reversed |
| 01-REWE and 03-REWE, 03-JD.com and 04-JD.com | Same company group | Staff judge the AI, the oven judges the tray; own warehouse process, product for others |

The first three pairs suggest that the depth of change goes with **what the AI replaces, not with what it detects or generates**. This is consistent with 6.1. In the last row the same company changes in two different ways: change seems to belong to the application more than to the company. With two companies this is only a hint.

Unlike cases also changed in the same way. A store oven and a fashion replenishment tool (03-REWE, 02-Shoeby) both set a default that staff may override. Store staff with a problem and customers with a broken laptop (01-Rossmann, 04-Best-Buy) both meet an AI first and a person for harder cases. A grocer's data unit and a chatbot team (01-Kroger, 04-JD.com) both offer an internal capability to other organizations, and both cases are silent on the retailer's own staff.

### 7.3 The AI needs work from the business

In five cases people outside the AI team regularly supply, check or correct what the AI needs: feedback on detected gaps (01-REWE), knowledge managers and reviewers (01-Rossmann), documentation and configuration by departments (01-Tchibo), data upkeep (02-GUESS), events and assortment rules from the commercial team (02-Kotsovolos). Only 01-Rossmann and 01-Tchibo report new roles for it. The other 15 cases do not mention such regular work; in 02-Shoeby setting rules is only an option. Three of the five belong to area 1. The rules may hide part of the pattern, because work on the AI itself is not coded as work change.

### 7.4 New structures belong to the AI program, not to the case

In three cases the sources describe a formal change of the organization that the coding leaves out, because it concerns the company as a whole. 01-Otto has a central AI hub linked to AI teams in the business units, and created the post of a chief AI officer (Müller-Wünsch et al. 2025, pp. 3, 5). The management of 01-Rossmann set up an AI team from HR, IT and communications (Rossmann 2024, p. 1). In 01-REWE an "Analytics Transformation 2021" is said to have anchored AI in the group's organization (Morgenschweis 2025, p. 1). Of the five cases with an AI unit in the coded application, only 01-Kroger and 04-JD.com say how it came about or grew. That structures hardly seem to change is thus partly a product of the rule that a change must belong to the case. All three cases are from area 1, where tools for the whole company invite such descriptions.

### 7.5 AI makes daily work visible to headquarters

In four cases the system shows managers something they did not know before. 03-REWE learned that trays were loaded wrongly and that stores bake mainly in the morning (pp. 2, 5). 02-ShopRite found inactive reorder tags and stale stock records, "often for the first time" (Simbe 2025). 04-Best-Buy analyzes all logged conversations for the reasons behind calls (pp. 4, 6). 02-Kotsovolos gained one view of shelf availability across the network. The other cases report nothing similar. No dimension records this side effect of recognition and logging. The same function could be used to monitor staff; the sources do not discuss this.

### 7.6 Own development after the market did not fit

Four of the 11 in-house or co-developed cases explain the own build with a gap in the market: contracted external developers did not deliver enough (02-ALDI-SÜD, p. 3), bought software was too slow (03-JD.com, Maiello 2021, p. 2), a ready-made language service did not fit the company's emails (04-Ocado, Donnelly 2016, p. 2), nothing on the market met the requirements (01-Tchibo, Giuri 2025, p. 2). The other seven do not give this reason. Two cases point the opposite way: 01-Rossmann programmed a chatbot itself in 2024 and uses a vendor platform in 2026, and 02-GUESS bought on principle, because "we are not a software company" (Nextail 2025a, p. 1). Make or buy thus appears as a decision that is revised, which the single value in T2 does not show.

### 7.7 Searched without a result

Country shows a split: 3 of 8 German cases reach at least the process level, against 9 of 12 others. Four of the eight belong to area 1, and nothing in the material explains the split, so it is not kept. The number of sources shows no relation to the level of change either.

## 8 Answer to the research question

**What changes.** First, *routine decisions and checks*: how much to order, when to mark down, which program to bake. They pass to a system, often one that is kept centrally, and the rule behind them often changes with the move (form A, six cases). Second, *the sequence of work and contact*: robots bring shelves to people, an app replaces the phone, a bot answers before a person does (form B, seven cases). Third, *the content of jobs*: in 13 of 20 cases tasks shift inside existing roles, usually because a routine part falls away. Beyond the company's own work, two cases describe a new line of business with other organizations (01-Kroger, 04-JD.com), and one takes over an estimate that suppliers used to make (03-Coupang).

**How deep.** Twelve cases reach the process level or beyond; with the second readings of the six most uncertain values it would be ten. In five cases the change stays with single tasks, but the sources of four of these do not describe the earlier work. The depth is thus better secured at the upper than at the lower end.

**Under which conditions.** Redesigned processes appear where the AI's output takes effect by default and replaces something, not where a tool is offered in addition. This relation is partly built into the definitions. Whether the AI was bought or built, whether staff or customers use it, and whether it is generative do not separate deep from shallow change here. Deeper change usually comes with reported work on data and systems, which the sources describe both as a precondition and as a lasting duty.

**What stays unchanged or unreported.** No case reports that people moved to other jobs with retraining. On jobs and hours, one reports a decrease, one says that staff are not replaced, and 18 say nothing. One case names rules for AI use, one changed targets. New AI units and posts are described mainly for the company as a whole. Who approves the output of the AI is often left open (02-GUESS, 02-Kotsovolos, 03-Coupang, 04-Michaels). Managers and vendors speak in the sources; a search of the texts found no quote from an employee without management responsibility. The closest are a store manager quoted by the authors of 02-ALDI-SÜD (p. 10) and a store director quoted by the vendor of 02-ShopRite.

**In one sentence.** In these cases routine decisions, checks and first contacts move into systems, the jobs and structures around them are hardly mentioned, and it stays open what this means for the people who used to do that work.

## 9 Limits and robustness

**Tests of the main relations**

| Finding | All cases | Without 01-REWE | Without low-confidence values | Without shared passages | Further tests | Survives? |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Default effect and process level | 9/12 vs 0/7 | 9/12 vs 0/6 | 6/8 vs 0/4 | 5/6 vs 0/4 | without area 2: 5/8 vs 0/6; without area 1: 8/11 vs 0/3; earlier work described: 7/8 vs 0/3; second readings of U2: 7/11 vs 2/8; second readings of C1: 8/12 vs 0/7 | yes, but close by definition |
| 2 No split by user | 7/12 vs 2/5 | 7/11 vs 2/5 | 7/10 vs 2/4 | 6/10 vs 1/3 | without 01-REWE and 01-Otto: 7/10 vs 2/5 | yes |
| 3 Vendor not shallower | 5/8 vs 4/12 | 5/8 vs 4/11 | 5/5 vs 4/11 | none shared | without area 2: 2/4 vs 3/11 | yes |
| 5 Data work and depth | 10/12 vs 2/5 | 10/12 vs 2/4 | 9/11 vs 1/2 | 9/11 vs 2/5 | strict reading of data work: 8/12 vs 0/5 | no, contrast group too small |
| 6 AI unit only with owned AI | 5/10 vs 0/10 | 4/9 vs 0/10 | 5/10 vs 0/9 | 3/8 vs 0/7 | 04-Best-Buy as co-development: 5/9 vs 0/11 | in number, but sources may be silent |
| 8 Challenge and independent source | 8/8 vs 4/12 | 8/8 vs 4/11 | no confidence coded | – | – | yes |

For finding 4, 11 of 16 cases still show shifting tasks without low-confidence values, and both cases with new roles remain. Finding 7 rests on reading; 02-GUESS, 02-Kotsovolos and 03-Coupang, half of form A, have low-confidence values for the human role. No finding rests on a single case. *Second readings* means the alternative that the coding itself names as close or main competitor. For U2: 01-Rossmann as informing, 02-Kotsovolos as proposing, 03-Coupang as acting without review. For C1: 01-Otto, 03-Zalando, 04-Michaels and 04-JD.com as not reported, 02-ShopRite and 03-REWE as task level.

**Limits**

- *Selection.* Five cases per area, chosen for variety and documented change. Failures are missing, and no statement about frequency in retail is possible.
- *Sources.* Twelve cases have no independent source, and "independent" describes only the author: the articles on 03-REWE and 02-ShopRite repeat managers and vendors. Silence still shapes patterns, because a thin source tends to give a low level and few enablers at the same time.
- *Coding.* One AI model produced both blind codings, and the human check is not finished. U1 of 01-Otto is a forced value and was not interpreted.
- *Scope.* Only change that belongs to the application is coded. Company-wide change appears only in 7.4.
- *Time.* The sources range from 2016 to 2026, mostly show one moment, and tell "before" in hindsight.
- *Cause.* The sources attribute effects to the AI; this analysis cannot test that. New databases, targets and reorganizations often came at the same time.

## 10 Open points for the group

1. **Process level mixes three things:** a new decision logic (02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 03-REWE), a new sequence or channel (01-Rossmann, 03-JD.com) and a new customer interface (03-Sams-Club, 04-Best-Buy). A sub-code, with a note on whether decisions move to the center or outward, would say more than the level alone.
2. **Task level with thin sources.** For 01-Otto, 03-Zalando and 04-Michaels the coding calls "not reported" a close alternative. The picture of shallow change depends on this rule.
3. **Near-twins coded differently.** 01-REWE ("informs") and 02-ShopRite ("proposes") both give staff lists of shelf gaps; only the second list ranks actions. Please confirm.
4. **Dedicated AI unit.** 01-REWE and 04-bonprix count, the company-wide AI structures in 01-Otto and 01-Rossmann do not, because the sources do not tie them to the case. Finding 6 depends on this line.
5. **Data and system foundation.** With every connection counted, 14 of 20 cases have it, with the strict reading 9.
6. **04-JD.com.** Its level rests on the sale of the chatbot to others. If this is a separate application, the level is "not reported" and only 01-Kroger remains as a new offering.
7. **03-Zalando.** The two throughput figures differ by a factor of ten and need another source. "Complementarity" also sits uneasily with "no direct user".
8. **Missing values.** "All employees" for U1 (01-Otto), "a customer step falls away" for the customer role (03-Sams-Club), "new technology becomes available" for the trigger (01-Otto).
9. **Agreement file.** For eight values the "recommended" entry in `Agreement.md` differs from the final coding (for example 04-Best-Buy T2 and 04-bonprix C1), while `Decisions.md` says that all decisions follow the recommendation. The file probably shows an earlier state; please check.
10. **Missing voices.** Interviews with store staff, planners or service agents would address the largest gap: what happens to people whose routine task has moved into a system.
