# Cross-case analysis: how B2C retailers change when they adopt AI

As of 2026-12-29 · Sushanth (first draft by Claude; corrections of 0.2 by Claude, Sushanth still has to confirm them) · Folder `Cross_case`, draft 0.2 · For the course session of 2026-12-22 and the presentation of 2027-01-12

This file reads the counts of the 20 coded cases and turns them into findings for the cross-case comparison (step 5 of the research process). It follows the roles, relations and counting rules of `00_Framework/1_Taxonomy/Analysis_plan.md`. All counts come from `Cross_case/Cross_case_counts.md`, which `Cross_case/cross_case.py` computes from `00_Framework/2_Coding/Coding_results.csv` (state of `main`, 2026-12-16, commit 179f7cf). The section numbers of that file are given in brackets, e.g. (counts §5.9). The points the group has to decide are collected in `Cross_case/Discussion_points.md`.

**Read this first.** All 20 rows have the coding status "draft", and most values are not yet checked by their coder against the PDFs. Every finding below is therefore provisional. The counts describe the 20 shortlist cases, which were selected for variety and for documented change; they do not say how common something is in retail (`3_Cases/Final_shortlist.md`, "Limitations"). The tables show what occurs together, not what causes what.

**Version 0.2** corrects mistakes that the comparison with the second, independent analysis found (`Cross_Case_Analysis_2/6_Comparison/Comparison.md`, section 5). The codes and counts are unchanged. Where the two analyses still disagree, for example on new roles (4.3), on data work with bought AI (4.4) and on customer experience (6), see `Cross_case_joint/3_Contradictions_and_problems.md`.

## 1 State of the material

| Area | Coder | Rows in the CSV | Coding sheets in the case folders | Own check against PDFs | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 Knowledge and insight | Max | 5 of 5 | 5 of 5 | open (sheets say "*(Max)*") | 01-Otto has replaced 01-[Max]; `Final_shortlist.md` still shows the open place |
| 2 Inventory | Vrundavati | 5 of 5 | **0 of 5** | not documented | Values and flags are in the CSV only; evidence passages cannot be traced |
| 3 Operations | Sushanth | 5 of 5 | 5 of 5 (+ 03-Tesco, dropped) | partly (page quotes added 15 Dec) | 03-Zalando replaces 03-Tesco; group confirmation still open |
| 4 Customer engagement | Gauri | 5 of 5 | **0 of 5** | not documented | Folder names differ from the case IDs ("Best Buy", "Bonprix"); no source-link files; README files are empty |

Data checks (counts §1): 20 cases, 5 per area; 8 segment values are not on the workbook list (all in Areas 3 and 4, e.g. "E-commerce", "grocery"). They do not affect the dimensions.

## 2 The 20 cases at a glance

| Case | Application (short) | T1 AI function | T2 Sourcing | U2 Human role | U3 Maturity | C1 Level of change | C2 Roles |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01-REWE | HOLMES: anomalies in till data point staff to gaps on the shelf | Analyze and explain | In-house | AI informs | Live* | Task | Tasks shift |
| 01-Tchibo | ROAST agent platform, Data Analyst Agent | Analyze and explain | Co-development | AI informs | Live* | Task | Tasks shift |
| 01-Rossmann | AI knowledge base and agents for store support | Generate and converse | Vendor product | AI acts without review | Partial rollout | Process | Tasks shift; new roles |
| 01-Kroger | 84.51° data science and retail media | Analyze and explain | Acquired | AI informs | Live at scale | Offering and business model | none reported |
| 01-Otto | ogGPT internal GenAI assistant | Generate and converse | In-house | AI proposes, human decides | Live at scale | Task | none reported |
| 02-ALDI-SÜD | Inventory control for special buys | Recommend and optimize | In-house | AI acts, human overrides | Live at scale | Process | Tasks shift |
| 02-Shoeby | Forecasting and automated replenishment (WAIR) | Predict | Vendor product | AI acts, human overrides | Live* | Process | Tasks shift |
| 02-ShopRite | Shelf-scanning robots (Simbe Tally) | Recognize | Vendor product | AI proposes, human decides | Partial rollout | Task | Tasks shift |
| 02-GUESS | Allocation and replenishment (Nextail) | Recommend and optimize | Vendor product | AI acts without review | Partial rollout | Process | Tasks shift; new roles |
| 02-Kotsovolos | Forecasting and replenishment (ToolsGroup) | Recommend and optimize | Vendor product | AI proposes, human decides | Live* | Process | Tasks shift |
| 03-JD.com | Parts-to-picker robot warehouses | Act physically | Co-development | AI acts, human overrides | Live* | Process | Tasks shift; new roles |
| 03-REWE | AI-controlled bake-off ovens | Act physically | Vendor product | AI acts, human overrides | Partial rollout | Process | Tasks shift |
| 03-Sams-Club | Computer-vision exit check | Recognize | In-house | AI acts, human overrides | Partial rollout | Process | Tasks shift |
| 03-Zalando | Picking robots (Nomagic) | Act physically | Vendor product | AI acts without review | Partial rollout | Task | Tasks shift |
| 03-Coupang | ML prediction of inbound truck slots | Predict | In-house | AI proposes, human decides | Live* | Network redesign | none reported |
| 04-Best-Buy | GenAI customer service and troubleshooting | Generate and converse | In-house | AI acts without review | Live* | Process | Tasks shift |
| 04-Ocado | ML triage of customer emails | Recognize | In-house | AI acts without review | Live* | Task | Tasks shift |
| 04-JD.com | Emotion-aware chatbot JIMI | Generate and converse | In-house | AI acts without review | Live* | Offering and business model | none reported |
| 04-bonprix | Size recommendation "Size Advice" | Predict | In-house | AI acts without review | Partial rollout | not reported | none reported |
| 04-Michaels | GenAI-written personalised marketing | Generate and converse | Vendor product | not reported | Live at scale | Process | none reported |

Live* = in use, scale not stated, counted as live at scale (rule P1). "AI acts, human overrides" = "AI acts, human supervises or overrides"; "AI proposes, human decides" = "AI drafts or proposes, human decides".

## 3 Patterns per area (the comparison grid)

The four areas differ clearly. Each area has its own typical design and its own typical change (counts §3).

| | Area 1 Knowledge | Area 2 Inventory | Area 3 Operations | Area 4 Customer engagement |
| --- | --- | --- | --- | --- |
| Typical AI function (T1) | Analyze and explain 3 of 5 | Recommend and optimize 3 of 5 | Act physically 3 of 5 | Generate and converse 3 of 5 |
| GenAI (profile) | 3 of 5 | 0 of 5 | 0 of 5 | 2 of 5 (3 not reported) |
| Typical sourcing (T2) | mixed (each value 1–2) | Vendor product 4 of 5 | mixed | In-house 4 of 5 |
| Primary user (U1) | staff (4 of 5) | planners and store staff (5 of 5) | no direct user, store staff, customers, suppliers | Customers 3 of 5 |
| Human role (U2) | AI informs 3 of 5 | AI acts or proposes, human in the loop 4 of 5 | AI acts, human overrides 3 of 5 | AI acts without review 4 of 5 |
| Maturity (U3) | Live 4 of 5 | Live 3 of 5 | Partial rollout 3 of 5 | Live 4 of 5 |
| Value logic (U4) | Complementarity 3 of 5 | Automation 5 of 5 | Automation 5 of 5 | Hyper-personalization 3 of 5 |
| Level of change (C1) | Task level 3 of 5 | Process level 4 of 5 | Process level or above 4 of 5 | spread; 1 not reported |
| Roles (C2) | Tasks shift 3 of 5 | Tasks shift 5 of 5 | Tasks shift 4 of 5 | **none reported 3 of 5** |
| Enablers (C4) | Partner team 4 of 5 | Data and system foundation 5 of 5 | Partner team 4 of 5 | Partner team 3 of 5; dedicated AI unit 2 of 5 |

**Area 1 – AI that helps people know more.** The AI analyses or answers; people still decide (AI informs in 3 of 5). Change stays mostly at task level (3 of 5): the shelf work at PENNY or the data questions at Tchibo are done faster, but the process around them stays. For Otto the source says that it is "still too early" to show productivity gains. Two cases break the pattern: Rossmann rebuilt its store-support process and created three knowledge-manager roles, and Kroger turned its data into a product it sells to brands.

**Area 2 – AI that takes over planning routines.** Forecasting and replenishment move from planners' spreadsheets and static rules into a system that orders or allocates by itself, with planners handling exceptions. Every case reports tasks shifting within roles (5 of 5) and a data and system foundation (5 of 5). Four of five are vendor products: buying the AI did not spare the retailers integration work.

**Area 3 – AI that acts in the physical world.** Robots, ovens and cameras take over steps that staff did by hand. Change reaches process level or above in 4 of 5 cases, and automation is the goal in all five. The area is the least mature: 3 of 5 cases are partial rollouts. It also holds the only case where work becomes narrower (03-REWE ovens).

**Area 4 – AI that works directly with the customer.** Chatbots, recommendations and generated messages act without human review (4 of 5), and the customer is the primary user in 3 of 5. The change inside the organization is the least documented: C2 is "none reported" in 3 of 5 cases. Two of the three cases with a dedicated AI unit are here (04-JD.com, 04-bonprix).

**In one sentence:** processes are redesigned mainly where the AI's output takes effect by default, and the sources say least about staff where customers, suppliers or clients use the AI.

## 4 Relations between the dimensions

Each relation of the analysis plan is answered with a finding, the counts behind it and how sure it is. "Supported" means the counts point in the expected direction; "mixed" means they do not; "too thin" means fewer than five cases carry the relation.

### 4.1 Technology and change (T1, GenAI → C1, C2, C4) · partly supported

- **GenAI comes with training and rules.** Training and enablement is reported for 3 of 5 GenAI cases (01-Tchibo, 01-Otto, 04-Best-Buy) but for 1 of 11 non-GenAI cases (02-ShopRite). Governance rules appear with 01-Otto (GenAI) and 03-Coupang (counts §5.6). GenAI is a general tool for many employees, so companies prepare people for it; a forecasting or robot system has few direct users.
- **GenAI does not change organizations more deeply.** GenAI cases reach task level (2) or process level (3), never network or offering; non-GenAI cases reach process level or above in 8 of 11 (counts §5.4).
- **Recommend-and-optimize and act-physically go with process change** (3 of 3 and 2 of 3), analyze-and-explain with task level (2 of 3) (counts §5.1).
- **Roles:** "new roles" appears with recommend (GUESS), generate (Rossmann) and act physically (JD.com); GenAI cases more often report no role change (2 of 5 none reported vs 1 of 11) (counts §5.5). C2 is above the threshold (section 7).

### 4.2 Who is affected (U1 → C1, C2) · not supported as expected

The analysis plan expected customer-facing AI to change processes and employee-facing AI to change task content. The counts do not show this split: front-line staff cases divide 3 task / 3 process, specialists and planners 2 task / 4 process (counts §5.7). Customer-facing cases (4) have the weakest evidence on roles: 2 of 4 none reported (counts §5.8). What the counts do show: **when the AI has no direct user (robots) or serves front-line staff, tasks shift in every case** (8 of 8).

### 4.3 Division of labour and roles (U2 → C2) · supported

- When the AI **acts** (with or without review, 12 cases), tasks shift in 10 and **new roles appear in 3** (01-Rossmann knowledge managers, 02-GUESS team, 03-JD.com robot oversight).
- When the AI **informs or proposes** (7 cases), tasks shift in 4 and **no new role appears** (counts §5.9).
- So "AI proposes" goes with work shifting inside existing jobs; "AI acts" is the only setting with new oversight or knowledge roles. Workforce effects (fewer jobs) are reported only for cases where the AI acts: 02-ALDI-SÜD and 03-JD.com (section 5).

### 4.4 Make or buy (T2 → C4) · partly supported

- Dedicated AI units appear only with in-house builds (2 of 9: 04-JD.com, 04-bonprix; 01-Kroger left out under P7).
- **Buying does not mean less organizational work.** Vendor products come with a partner team (6 of 8) and a data and system foundation (6 of 8) more often than in-house builds (4 of 9 and 3 of 9) (counts §5.10). The vendor delivers the model; the retailer still has to clean data, connect the ERP and set up a joint team.

### 4.5 Maturity and depth (U3 → C1) · weakly supported

Change beyond process level (network, offering) appears only in live cases (3 of 13, none of 7 partial rollouts). But live cases also hold 4 of the 6 task-level cases (counts §5.11), and 9 of the 13 "live" values are Live* (scale not stated). The shortlist has no pilot and no scaled-back case, so the full range of U3 cannot be tested.

### 4.6 Goal and change (U4 → C1) · mixed

- **Complementarity goals go with task-level change** (6 of 8; without the values flagged "U4 inferred": 4 of 4).
- **Automation goals go with process-level change** (8 of 13; without "U4 inferred": 2 of 5, with 3 task level) (counts §5.12, §5.13).
- Caution: without the inferred values only 8 cases remain, and 3 cases leave under P7 (01-Kroger, 04-Best-Buy, 04-JD.com). The two business-model changes both sit among the P7 cases, so the relation "innovation goal → new offering" cannot be counted.

### 4.7 Enabler vs. effect (C4 → C1, C2) · descriptive

- **Data and system foundation goes with process change** (8 of 12 cases with this enabler reach process level).
- **Training goes with task-level change** (3 of 4), which fits the GenAI assistants of Area 1.
- **Dedicated AI units go with new offerings** (2 of 3: Kroger, JD.com JIMI) but never with a reported role change (counts §5.14, §5.15).
- Which enablers were prerequisites and which consequences needs the coding sheets: Rossmann's knowledge-manager roles and Tchibo's AI Champions were created *for* the AI; whether ALDI SÜD's changed performance criteria came before or after the system is for Vrundavati to check. Areas 2 and 4 have no sheets to check this.

### 4.8 Change reaches customers (C1, C2 → customer role) · too thin

Customers take over tasks in only 2 of 20 cases (04-Best-Buy self-service troubleshooting, 04-JD.com chatbot), both conversational AI in Area 4 (counts §5.16). 03-Sams-Club changes the customer's exit but is coded "not reported". This supports the decision not to make customer role a tenth dimension (`Open_decisions.md`, B4).

### 4.9 Before vs. after (trigger → C1) · descriptive

A **technology limitation** (old rules, spreadsheets, systems that could not scale) is the trigger that most often goes with process change (6 of 8). **Volume or capacity pressure** and **manual effort** are the most frequent triggers (9 and 8 cases) and go with task or process change about equally. **Strategic pressure** ("we must do AI") goes with the assistants at Tchibo and Otto, with Kroger, with ALDI SÜD and with the REWE ovens (counts §5.18).

## 5 Workforce effect and direction of work change, case by case

These two profile fields are described, not counted (analysis plan, rule 6). Only 3 of 20 cases report a workforce effect and 10 a direction of work change (counts §6.4).

| Case | What happens to the people | Source basis |
| --- | --- | --- |
| 02-ALDI-SÜD | Fewer working hours in the stores; store staff stack and count less and mark down small leftovers themselves; new loss targets | Academic case study written by ALDI staff (Ac*) |
| 03-JD.com | Fewer jobs (one Shanghai centre with four employees; the source gives no figure for before and does not link the centre to the parts-to-picker system); remaining staff oversee and service robots; toward technical work | Developer-linked research summary and trade press; conflict "fewer jobs / redeployed" settled as fewer jobs |
| 04-Best-Buy | Headcount kept, agents redeployed to complex cases; toward judgment, empathy and advice | Vendor case study (Google Cloud) |
| 03-REWE | Staff no longer need baking knowledge; the oven decides and refuses wrong loading: **narrower, monitored work** | Trade press quoting REWE's project lead |
| 01-Tchibo | Departments configure agents and maintain documentation: toward technical and data work | Trade press reporting Tchibo's own talks; partner page |
| 02-Shoeby, 02-Kotsovolos, 02-ShopRite, 03-Sams-Club, 04-Ocado | Staff handle exceptions, advise customers or answer the emails: toward judgment, empathy and advice | Mostly company or vendor statements; for Shoeby and Kotsovolos inferred by the coder |

**Reading.** The sources tell one dominant story: AI takes the routine, people move to judgment and advice (7 of 10). That story comes almost entirely from company and vendor sources. The only case that describes deskilling is 03-REWE; fewer hours or jobs are reported for ALDI SÜD and JD.com. We should present the upskilling story as what companies *claim*, and the REWE ovens as the counter-case.

## 6 Outcomes and evidence

- **Expected vs. achieved (counts §6.1).** All intended outcome types are reported in 5 cases, some in 13, none in 2 (01-Otto: "still too early"; 04-Ocado). **Cost and efficiency** is the outcome most often delivered as intended (reported in 7 of the 9 cases that aimed at it). **Customer engagement and experience** is intended in 11 cases but reported in only 3 (03-Sams-Club, 04-Best-Buy, 04-Michaels). Retailers promise better customer experience and then report efficiency.
- **Benefits vs. downsides (counts §6.2).** 13 cases report an impact and a challenge, 5 only an impact (02-Shoeby, 02-Kotsovolos, 03-Sams-Club, 04-Best-Buy, 04-Michaels; all rest on company or vendor sources). The challenges named are technical: data quality and integration (7) and accuracy and reliability (7). People-side challenges are almost absent: employee acceptance and skills appears once (02-GUESS).
- **Trust in results (counts §6.3).** By the rule of the coding guide (section 4), 12 of 20 cases have no independent source and 4 have two. (The CSV gives 9 and 5: its values for 04-JD.com, 04-bonprix and 04-Michaels count texts that come from the company or only repeat it.) Figures such as Shoeby's +2.96 % revenue, Coupang's 68 % fewer rescheduled deliveries or Zalando's picks per day (which differ by a factor of ten between releases) are company or vendor claims.

## 7 What the counts mean for the framework

1. **C2 Roles exceeds the threshold:** 6 of 20 "none reported" (01-Kroger, 01-Otto, 03-Coupang, 04-JD.com, 04-bonprix, 04-Michaels). By rule 5 of the analysis plan C2 moves to the case profile, and seven relations (4.1 roles, 4.2, 4.3, 4.7 roles, 4.8, "areas compared" for C2) are then described case by case. If 01-REWE's question 3 is answered "no", the count rises to 7. Decision B1.
2. **Empty characteristics:** no shortlist case for "no direct work change" and "internal integration" (C1), "redeployment and reskilling" (C2), "pilot" and "scaled back" (U3). They come from the longlist and stay (`Taxonomy.md`), but the report must say that the comparison cannot test them.
3. **U3 is the weakest dimension in evidence:** 19 of 20 values carry a P8 date flag, and 9 are Live*.
4. **Provisional rules matter for the results:** "U4 inferred" (10 cases) shrinks relation 4.6 from 17 to 8 cases; P7 removes the two business-model cases from it. The group's decisions on A3 and A4 change these findings directly.

## 8 Proposed answer to the research question (for the presentation)

*How do B2C retailers change due to the adoption of AI?* The 20 cases suggest five patterns. This grouping is an interpretation built on the coded values, not a further dimension; it is a proposal for the storyline of the presentation and for chapter 4 of the report.

| Pattern | Cases | Design | Change |
| --- | --- | --- | --- |
| **A Assist the employee** | 01-REWE, 01-Tchibo, 01-Otto, 02-ShopRite, 04-Ocado | AI informs or pre-sorts; often GenAI or analytics; complementarity goal | Task level; tasks shift inside existing jobs; training and partner teams as enablers |
| **B Automate the planning or service process** | 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 01-Rossmann, 03-Coupang | Forecasting, optimization or agents that act; humans handle exceptions (Coupang and Kotsovolos are coded as proposing); mostly bought | Process level (Coupang: network with vendors); planners move to exceptions; data foundation as enabler; first new roles |
| **C Automate physical work** | 03-JD.com, 03-REWE, 03-Zalando, 03-Sams-Club | Robots, smart ovens, cameras; AI acts, human oversees | Process level, except Zalando (task level); possibly narrower work (REWE); mostly partial rollouts |
| **D Serve the customer directly** | 04-Best-Buy, 04-JD.com, 04-bonprix, 04-Michaels | Conversational or personalising AI acting without review; in-house, except Michaels (bought, human role not reported); AI units in two of four cases | Customer takes over tasks (2 cases); change inside the firm least documented |
| **E Sell the data** | 01-Kroger | Acquired data science unit; analytics sold to brands | Offering and business model; retail media as a new revenue line |

**Five messages for the talk:**

1. Processes are redesigned mainly where the AI's output takes effect by default (8 of 12 cases, against 1 of 7 where it informs or proposes). Ocado and Zalando are counterexamples: the AI acts, but the process stays.
2. Buying AI does not avoid organizational work: vendor solutions came with more data and integration work than in-house builds (4.4).
3. General GenAI assistants (Otto, Tchibo) are rolled out like an office tool, with training, champions and rules (4.1).
4. Companies talk about better customer experience and upskilled staff but report efficiency; evidence on jobs is rare (5, 6).
5. The organization's own change is least visible where the AI faces the customer (Area 4, C2 none reported in 3 of 5).

## 9 Limits of this analysis

- **Draft values.** No row has passed the coder's own check; Areas 2 and 4 have no coding sheets, so their evidence cannot be traced.
- **Single coding.** No case was coded twice (`Open_decisions.md`, A9). Differences between areas may partly be differences between coders, e.g. Area 4's "AI acts without review" in 4 of 5.
- **Secondary sources.** 12 of 20 cases rest on company, vendor or Ac* sources only; workforce effects are reported in 3 cases.
- **Selection on change.** The shortlist excludes pilots and cases without documented change, so the counts overstate how much change AI brings.
- **Small cells.** Most cells hold 1–3 cases; no relation can be tested statistically.

## Versions

| Version | Date | Changes |
| --- | --- | --- |
| 0.1 | 2026-12-21 | First draft from the counts of 2026-12-21 (CSV state of 2026-12-16). Drafted by Claude from `Coding_results.csv`, the coding sheets of Areas 1 and 3 and `Analysis_plan.md`; to be checked by the group. |
| 0.2 | 2026-12-29 | Corrections after the comparison with the second analysis: summary sentence in section 3, relations 4.6, 4.7 and 4.9, workforce table and its reading (section 5), number of cases without an independent source (sections 6, 9), date flags (section 7), patterns B to D and messages 1, 3 and 4 (section 8); causal wording replaced. Codes and counts unchanged. Edited by Claude; to be confirmed by Sushanth. |
